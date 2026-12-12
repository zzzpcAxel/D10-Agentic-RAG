"""Re-score archived stages and reconcile the 18 blinded judgments offline."""

import json
import random
from pathlib import Path

from evaluation.formal import (
    ARCHIVE_HASH, DEFAULT_CORPUS, DEFAULT_GOLD, load_jsonl, prepare, score_formal,
)
from evaluation.run import score_batch
from rag.experiment import digest

RESULTS = Path(__file__).resolve().parents[1] / "eval" / "c-results"


def compare(before, after):
    left = {row["question_id"]: row["passed"] for row in before["questions"]}
    right = {row["question_id"]: row["passed"] for row in after["questions"]}
    return {
        "before": before["summary"]["passed_count"],
        "after": after["summary"]["passed_count"],
        "gained": [qid for qid in left if right[qid] and not left[qid]],
        "lost": [qid for qid in left if left[qid] and not right[qid]],
        "citation_counts": [
            [result["summary"]["correct_citations"], result["summary"]["citation_count"]]
            for result in (before, after)
        ],
    }


def paired_scores(gold, corpus, rows, runs):
    results = {"v0_to_v2": compare(runs["v0"], runs["v2"])}
    for name in ("v3", "v4"):
        group = [row for row in rows if row["config"] == name]
        if any(row["status"] != "ok" for row in group):
            raise ValueError("Paired analysis requires completed stage traces.")
        drafts = [{**row, **row["draft"]} for row in group]
        reviewed = [{**row, **(row["review"]["revision"] or row["draft"])} for row in group]
        before = score_batch(gold, drafts, corpus)
        after = score_batch(gold, reviewed, corpus)
        results[name + "_review"] = {
            **compare(before, after),
            "revisions": sum(row["review"]["revision"] is not None for row in group),
        }
        if name == "v4":
            results["v4_repair"] = {
                **compare(after, runs[name]),
                "changed_lists": sum(row["repair"]["original_citations"] != row["citations"] for row in group),
            }
    return results


def blind_audit(rows, runs):
    # Review IDs depend on the original line order and seed.
    if digest(rows) != ARCHIVE_HASH:
        raise ValueError("The archived judgments only apply to the original predictions.")
    shuffled = list(rows)
    random.Random(5051).shuffle(shuffled)
    key = {f"review-{n:03}": row for n, row in enumerate(shuffled, 1)}
    judgments = json.loads((RESULTS / "formal-v2-blind-confirmed.json").read_bytes())["judgments"]
    automatic = {(config, q["question_id"]): q for config, run in runs.items() for q in run["questions"]}
    disagreements = []
    accepted = 0
    for review_id, judgment in judgments.items():
        row = key[review_id]
        result = automatic[row["config"], row["question_id"]]
        accepted += result["passed"]
        if result["passed"] != judgment["passed"]:
            disagreements.append({
                "review_id": review_id, "question_id": row["question_id"], "config": row["config"],
                "automatic": result["passed"], "reviewed": judgment["passed"],
                "automatic_reason": result["reason"], "review_reason": judgment["reason"],
            })
    return {
        "sample": len(judgments), "automatic_passes": accepted,
        "review_passes": sum(item["passed"] for item in judgments.values()),
        "agreements": len(judgments) - len(disagreements), "disagreements": disagreements,
    }


def main():
    dataset, gold, corpus = prepare(DEFAULT_GOLD, DEFAULT_CORPUS)
    rows = load_jsonl(RESULTS / "formal-v2-siliconflow.jsonl.gz")
    runs = score_formal(dataset, gold, corpus, rows)["runs"]
    analysis = paired_scores(gold, corpus, rows, runs)
    analysis["blind_audit"] = blind_audit(rows, runs)
    print(json.dumps(analysis, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
