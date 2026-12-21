"""Re-score archived stages offline."""

import json
from pathlib import Path

from evaluation.formal import (
    DEFAULT_CORPUS, DEFAULT_GOLD, load_jsonl, prepare, score_formal,
)
from evaluation.run import score_batch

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


def main():
    dataset, gold, corpus = prepare(DEFAULT_GOLD, DEFAULT_CORPUS)
    rows = load_jsonl(RESULTS / "formal-v2-deepseek.jsonl.gz")
    runs = score_formal(dataset, gold, corpus, rows)["runs"]
    print(json.dumps(paired_scores(gold, corpus, rows, runs), indent=2))


if __name__ == "__main__":
    main()
