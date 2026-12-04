"""Score saved RAG predictions against one frozen question set and corpus."""

import argparse
import json
import math
import re
import unicodedata
from pathlib import Path
from statistics import median


def index_rows(rows, field):
    result = {}
    for row in rows:
        key = row[field]
        if not isinstance(key, str) or not key or key in result:
            raise ValueError(f"Invalid or duplicate {field}: {key!r}")
        result[key] = row
    return result


def normalize(value):
    value = unicodedata.normalize("NFKC", value).casefold()
    # Normalize the two date/time forms used by the corpus and model outputs.
    value = re.sub(r"(\d)(?:,\s*|\s+at\s+)(?=\d{1,2}:\d{2})", r"\1 ", value)
    return "".join(value.split())


def contains(text, fragment):
    normalized = normalize(fragment)
    if not normalized:
        return False
    left = r"(?<!\d)" if normalized[0].isdigit() else ""
    right = r"(?!\d)" if normalized[-1].isdigit() else ""
    return bool(re.search(left + re.escape(normalized) + right, normalize(text)))


def score_question(gold, prediction, corpus):
    result = {
        "question_id": gold["question_id"],
        "status": prediction["status"] if prediction is not None else "missing",
        "passed": False,
        "checks": [],
        "citation_checks": [],
        "grounded_points": 0,
        "answered_points": 0,
        "latency_ms": None,
        "prediction": prediction,
    }
    if prediction is None:
        result["reason"] = "缺少预测"
        return result

    latency = prediction.get("latency_ms")
    if type(latency) in (int, float) and math.isfinite(latency) and latency >= 0:
        result["latency_ms"] = latency
    if prediction["status"] != "ok":
        result["reason"] = "运行失败"
        return result

    retrieved = set(prediction["retrieved_ids"])
    answer = prediction["answer"]
    citations = prediction["citations"]
    abstained = prediction["abstained"]
    if type(abstained) is not bool:
        raise ValueError(f"{gold['question_id']}: abstained must be a boolean")

    for point in gold["expected_points"]:
        fragment = point["answer_fragment"]
        answers_point = not abstained and contains(answer, fragment)
        required_ids = set(point["passage_ids"])
        supporting_ids = required_ids & retrieved
        joint = point.get("require_all_passages", False)
        has_evidence = required_ids <= retrieved if joint else bool(supporting_ids)
        matched = [c for c in citations if contains(c["claim"], fragment)]
        result["answered_points"] += int(answers_point)
        result["grounded_points"] += int(answers_point and has_evidence)
        if abstained:
            reason = "错误拒答"
        elif not answers_point:
            reason = "缺少答案要点" if has_evidence else "未检索到支持段落"
        elif not matched:
            reason = "答案要点缺少引用"
        elif not all(c["passage_id"] in supporting_ids for c in matched):
            reason = "答案正确，引用错段"
        elif joint and not required_ids <= {c["passage_id"] for c in matched}:
            reason = "答案要点缺少联合证据引用"
        else:
            reason = "答案和引用正确"
        result["checks"].append({
            "point": point["label"],
            "passed": reason == "答案和引用正确",
            "reason": reason,
        })

    for citation in citations:
        pid = citation["passage_id"]
        matched_points = [
            p for p in gold["expected_points"]
            if contains(citation["claim"], p["answer_fragment"])
        ]
        correct = not abstained and bool(matched_points) and all(
            contains(answer, p["answer_fragment"])
            and pid in retrieved
            and pid in p["passage_ids"]
            for p in matched_points
        )
        result["citation_checks"].append({**citation, "correct": correct})

    if not gold["answerable"]:
        passed = abstained and not citations
        result["checks"].append({
            "point": "拒答",
            "passed": passed,
            "reason": "正确拒答" if passed else "不可答题未正确拒答",
        })

    result["passed"] = all(c["passed"] for c in result["checks"]) and all(
        c["correct"] for c in result["citation_checks"]
    )
    result["reason"] = (
        next((c["reason"] for c in result["checks"] if not c["passed"]), None)
        or ("通过" if result["passed"] else "包含无法核验的引用")
    )
    return result


def ratio(count, total):
    return count / total if total else None


def score_batch(gold_rows, prediction_rows, corpus_rows):
    gold = index_rows(gold_rows, "question_id")
    predictions = index_rows(prediction_rows, "question_id")
    corpus = index_rows(corpus_rows, "passage_id")
    versions = {p["corpus_version"] for p in corpus.values()}
    if len(versions) != 1 or not gold:
        raise ValueError("Provide a nonempty question set and exactly one corpus version.")
    unknown = predictions.keys() - gold.keys()
    if unknown:
        raise ValueError(f"Unknown prediction IDs: {', '.join(sorted(unknown))}")
    for row in gold.values():
        points = row["expected_points"]
        if type(row["answerable"]) is not bool or row["answerable"] != bool(points):
            raise ValueError(f"{row['question_id']}: answerability and expected_points disagree")
        for point in points:
            ids = point["passage_ids"]
            if not ids or any(pid not in corpus for pid in ids):
                raise ValueError(f"{row['question_id']}: missing or unknown gold passage IDs")
            matches = [contains(corpus[pid]["text"], point["answer_fragment"]) for pid in ids]
            has_anchor = any(matches) if point.get("require_all_passages", False) else all(matches)
            if not has_anchor:
                raise ValueError(f"{row['question_id']}: gold answer fragment missing from evidence")

    rows = [score_question(row, predictions.get(qid), corpus) for qid, row in gold.items()]
    citations = [c for row in rows for c in row["citation_checks"]]
    latencies = sorted(
        row["latency_ms"] for row in rows if row["status"] == "ok" and row["latency_ms"] is not None
    )
    passed = sum(row["passed"] for row in rows)
    grounded = sum(row["grounded_points"] for row in rows)
    answered = sum(row["answered_points"] for row in rows)
    correct = sum(c["correct"] for c in citations)
    return {
        "corpus_version": next(iter(versions)),
        "summary": {
            "question_count": len(rows),
            "passed_count": passed,
            "regression_pass_rate": ratio(passed, len(rows)),
            "grounded_points": grounded,
            "answered_points": answered,
            "groundedness_proxy": ratio(grounded, answered),
            "correct_citations": correct,
            "citation_count": len(citations),
            "citation_correctness_proxy": ratio(correct, len(citations)),
            "latency_count": len(latencies),
            "latency_median_ms": median(latencies) if latencies else None,
            "latency_p95_ms": latencies[math.ceil(0.95 * len(latencies)) - 1] if latencies else None,
        },
        "questions": rows,
    }


def read_rows(path):
    rows = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        raise ValueError(f"{path}: expected a JSON array")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", required=True, help="JSON array of annotated questions")
    parser.add_argument("--corpus", required=True, help="JSON array of passages from one corpus version")
    parser.add_argument("--run", nargs=2, metavar=("NAME", "PREDICTIONS"), action="append", required=True)
    parser.add_argument("--jsonl", action="store_true", help="Read each run as B's JSONL and score by config.")
    args = parser.parse_args()
    try:
        gold, corpus = read_rows(args.gold), read_rows(args.corpus)
        runs = {}
        for name, path in args.run:
            if not name or name in runs:
                raise ValueError(f"Invalid or duplicate run name: {name!r}")
            if args.jsonl:
                by_config = {}
                versions = {row["corpus_version"] for row in corpus}
                for line in Path(path).read_text(encoding="utf-8").splitlines():
                    if not line.strip():
                        continue
                    row = json.loads(line)
                    if row["corpus_version"] not in versions:
                        raise ValueError(f"{path}: prediction corpus version does not match")
                    by_config.setdefault(row["config"], []).append(row)
                if not by_config:
                    raise ValueError(f"{path}: no predictions")
                runs[name] = {
                    config: score_batch(gold, rows, corpus)
                    for config, rows in by_config.items()
                }
            else:
                runs[name] = score_batch(gold, read_rows(path), corpus)
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as exc:
        parser.error(str(exc))
    print(json.dumps(runs, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
