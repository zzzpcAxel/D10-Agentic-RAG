"""Export a blinded review packet and a separate configuration key."""

import argparse
import random
from pathlib import Path

from evaluation.formal import DEFAULT_CORPUS, DEFAULT_GOLD, load_jsonl, prepare, score_formal, write_json
from rag.generation import GenerationError


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", default=DEFAULT_GOLD, type=Path)
    parser.add_argument("--corpus", default=DEFAULT_CORPUS, type=Path)
    parser.add_argument("--predictions", required=True, type=Path)
    parser.add_argument("--packet", required=True, type=Path)
    parser.add_argument("--key", required=True, type=Path)
    args = parser.parse_args()
    if args.packet.resolve() == args.key.resolve() or args.packet.exists() or args.key.exists():
        parser.error("Packet and key need distinct, unused paths.")
    try:
        dataset, gold, corpus = prepare(args.gold, args.corpus)
        records = load_jsonl(args.predictions)
        score_formal(dataset, gold, corpus, records)
    except (ValueError, TypeError, KeyError, OSError, GenerationError) as error:
        parser.error(str(error))
    passages = {row["passage_id"]: row for row in corpus}
    questions = {row["question_id"]: row for row in dataset["questions"]}
    rows = [r for r in records if r["status"] == "ok"]
    random.Random(5051).shuffle(rows)
    packet, key = [], {}
    for i, row in enumerate(rows, 1):
        review_id = f"review-{i:03}"
        qid = row["question_id"]
        question = questions[qid]
        retrieved = [
            {"passage_id": pid, "text": passages[pid]["text"], "source_url": passages[pid]["source_url"]}
            for pid in row["retrieved_ids"] if pid in passages
        ]
        packet.append({
            "review_id": review_id,
            "question": question["question"],
            "answerable": question["answerable"],
            "gold_points": question["points"],
            "answer": row["answer"],
            "citations": row["citations"],
            "abstained": row["abstained"],
            "retrieved_evidence": retrieved,
            "judgment": {
                "answered_factual_claims": None,
                "claims_supported_by_retrieved_evidence": None,
                "citations_supporting_claim": None,
                "passed": None,
                "reason": None,
            },
        })
        key[review_id] = {"question_id": qid, "config": row["config"]}
    write_json(args.packet, packet)
    write_json(args.key, key)


if __name__ == "__main__":
    main()
