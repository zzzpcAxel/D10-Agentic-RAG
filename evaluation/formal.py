"""Validate the held-out handoff and evaluate a complete five-config B run."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from pathlib import Path
from statistics import mean

from evaluation.run import index_rows, score_batch
from rag.experiment import digest, provenance, validate_record
from rag.generation import GenerationError


CONFIGS = ("v0", "v1", "v2", "v3", "v4")
DEFAULT_ROOT = Path(__file__).resolve().parent
DEFAULT_GOLD = DEFAULT_ROOT / "holdout-v2.gold.json"
DEFAULT_CORPUS = DEFAULT_ROOT.parent / "corpus/v1/passages.jsonl"


def load_jsonl(path):
    opener = gzip.open if path.suffix.lower() == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as source:
        return [json.loads(line) for line in source if line.strip()]


def prepare(gold_path, corpus_path):
    dataset = json.loads(gold_path.read_text(encoding="utf-8"))
    version = dataset["corpus_version"]
    corpus = load_jsonl(corpus_path)
    if {p["corpus_version"] for p in corpus} != {version}:
        raise ValueError("Gold and corpus versions do not match.")
    manifest = json.loads(corpus_path.with_name("manifest.json").read_text(encoding="utf-8"))
    hashes = {p["passage_id"]: hashlib.sha256(p["text"].encode()).hexdigest() for p in corpus}
    if manifest["corpus_version"] != version or hashes != manifest["passage_hashes"]:
        raise ValueError("Corpus does not match its frozen passage manifest.")
    questions = index_rows(dataset["questions"], "question_id")
    if len(questions) != 40:
        raise ValueError("The held-out set must contain 40 unique question IDs.")
    gold = []
    for q in questions.values():
        points = []
        for point in q["points"]:
            anchors = point["expect_contains"]
            if len(anchors) != 1:
                raise ValueError(f"{q['question_id']}: expected one lexical anchor per point")
            points.append({
                "label": point["point_id"],
                "answer_fragment": anchors[0],
                "passage_ids": point["support_ids"],
                "require_all_passages": point.get("require_all_passages", False),
            })
        gold.append({
            "question_id": q["question_id"], "question": q["question"],
            "answerable": q["answerable"], "expected_points": points,
        })
    score_batch(gold, [], corpus)  # Validate all gold support IDs and their lexical anchors.
    return dataset, gold, corpus


# The published run predates per-row fingerprints. Bind it to its exact inputs.
ARCHIVE_HASH = "92987b87f612a696729b77e6b0c5f9461e714a21b910c3bdc061a6dda49b24db"
GOLD_HASH = "5b63c09b75314cfcc8432338f24ea6d3e1f52f9f308d26f43da9196b46b0e80d"


def validate_predictions(dataset, corpus, predictions):
    questions = {q["question_id"]: q["question"] for q in dataset["questions"]}
    ids = {p["passage_id"] for p in corpus}
    archived = digest(predictions) == ARCHIVE_HASH
    if archived and digest(dataset) != GOLD_HASH:
        raise ValueError("Archived predictions require the frozen holdout-v2 gold file.")
    providers = set()
    for row in predictions:
        qid, config = row["question_id"], row["config"]
        if qid not in questions or config not in CONFIGS or row["corpus_version"] != dataset["corpus_version"]:
            raise ValueError(f"{qid}/{config}: unknown question, config or corpus")
        if "question" in row and row["question"] != questions[qid]:
            raise ValueError(f"{qid}: question text differs")
        if not archived:
            fields = provenance(dataset["version"], questions[qid], config,
                                row["api_provider"], row["requested_model"], row["model_settings"])
            if any(row.get(key) != value for key, value in fields.items()):
                raise ValueError(f"{qid}/{config}: missing or inconsistent question/config fingerprint")
        providers.add((row["api_provider"], row["requested_model"], digest(row["model_settings"])))
        validate_record(row, ids, questions[qid])
    if len(providers) != 1:
        raise ValueError("Expected one provider, requested model and settings.")


def score_formal(dataset, gold, corpus, predictions):
    validate_predictions(dataset, corpus, predictions)
    expected_ids = {q["question_id"] for q in gold}
    version = dataset["corpus_version"]
    runs = {name: [] for name in CONFIGS}
    models = set()
    settings = None
    for row in predictions:
        if row["status"] == "ok":
            models.add(row["model"])
            settings = row["model_settings"]
        runs[row["config"]].append(row)
    if len(models) > 1:
        raise ValueError("Successful predictions must share one model and model settings.")
    reports = {}
    for name, rows in runs.items():
        ids = index_rows(rows, "question_id").keys()
        if ids != expected_ids:
            raise ValueError(f"{name}: missing {sorted(expected_ids - ids)}, unexpected {sorted(ids - expected_ids)}")
        report = score_batch(gold, rows, corpus)
        tokens = [row["usage"]["total_tokens"] for row in rows if row.get("usage", {}).get("total_tokens") is not None]
        report["summary"].update({
            "successful_runs": sum(row["status"] == "ok" for row in rows),
            "mean_model_calls": mean(row["model_calls"] for row in rows),
            "mean_retrieval_calls": mean(row["retrieval_calls"] for row in rows),
            "known_total_tokens": sum(tokens) if tokens else None,
            "token_usage_count": len(tokens),
        })
        reports[name] = report
    return {
        "question_set_version": dataset["version"],
        "corpus_version": version,
        "model": next(iter(models), None),
        "model_settings": settings,
        "scoring": "provisional lexical scoring; manually review semantic correctness",
        "runs": reports,
    }


def write_json(path, data):
    with path.open("x", encoding="utf-8") as output:
        json.dump(data, output, ensure_ascii=False, indent=2, allow_nan=False)
        output.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", default=DEFAULT_GOLD, type=Path)
    parser.add_argument("--corpus", default=DEFAULT_CORPUS, type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--export-questions", type=Path, metavar="OUT")
    mode.add_argument("--predictions", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    try:
        dataset, gold, corpus = prepare(args.gold, args.corpus)
        if args.export_questions:
            write_json(args.export_questions, {
                "version": dataset["version"],
                "corpus_version": dataset["corpus_version"],
                "questions": [
                    {"question_id": q["question_id"], "question": q["question"]} for q in gold
                ],
            })
            print(f"Exported {len(gold)} questions bound to {dataset['corpus_version']}.")
        else:
            if args.report is None:
                parser.error("--predictions requires --report")
            report = score_formal(dataset, gold, corpus, load_jsonl(args.predictions))
            write_json(args.report, report)
    except (ValueError, TypeError, KeyError, OSError, GenerationError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
