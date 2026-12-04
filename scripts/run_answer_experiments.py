"""Run V0–V4 over a versioned question set and save one JSON record per run."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from rag.answering import RETRIEVAL_CONFIGS, answer_question
from rag.corpus import load_corpus
from rag.generation import GenerationError, load_api_key
from rag.pipeline import Pipeline
from scripts.run_experiments import DEFAULT_QUESTIONS, load_questions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--configs", nargs="+", choices=RETRIEVAL_CONFIGS, default=list(RETRIEVAL_CONFIGS))
    parser.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)
    parser.add_argument("--question-id", action="append", help="run only this question ID, repeat for more")
    parser.add_argument("--corpus", help="corpus version (default: corpus/CURRENT)")
    parser.add_argument("--out", type=Path, required=True, help="new JSONL output file")
    args = parser.parse_args(argv)

    if len(set(args.configs)) != len(args.configs):
        parser.error("config names must be unique")
    corpus = load_corpus(args.corpus)
    try:
        questions = load_questions(args.questions, corpus_version=corpus.version)["questions"]
        if not isinstance(questions, list) or not all(
            isinstance(item, dict)
            and isinstance(item.get("question_id"), str) and item["question_id"].strip()
            and isinstance(item.get("question"), str) and item["question"].strip()
            for item in questions
        ):
            raise ValueError("questions must contain nonempty question_id and question fields")
    except (OSError, TypeError, ValueError, KeyError) as error:
        parser.error(str(error))

    available = {item["question_id"] for item in questions}
    if len(available) != len(questions):
        parser.error("question IDs must be unique")
    selected = set(args.question_id or available)
    if missing := selected - available:
        parser.error("unknown question IDs: " + ", ".join(sorted(missing)))
    if not selected:
        parser.error("no questions selected")
    try:
        api_key = load_api_key()
    except GenerationError as error:
        parser.error(str(error))

    presets = dict.fromkeys(RETRIEVAL_CONFIGS[config] for config in args.configs)
    pipelines = {preset: Pipeline(corpus, preset) for preset in presets}
    for pipeline in pipelines.values():
        pipeline.warmup()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    try:
        output = args.out.open("x", encoding="utf-8")
    except OSError as error:
        parser.error(str(error))
    with output:
        for item in questions:
            if item["question_id"] not in selected:
                continue
            for config in args.configs:
                record = answer_question(
                    pipelines[RETRIEVAL_CONFIGS[config]], item["question"],
                    question_id=item["question_id"], config=config, api_key=api_key,
                )
                output.write(json.dumps(record, ensure_ascii=False, allow_nan=False) + "\n")
                output.flush()
                print(f"{record['question_id']} {config.upper()} {record['status']} "
                      f"{record['latency_ms']:.1f} ms {record['model_calls']} calls", flush=True)
                if record["status"] == "error":
                    print(f"{record['error']['stage']}: {record['error']['message']}", file=sys.stderr)
                    return 1
    print(f"Results: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
