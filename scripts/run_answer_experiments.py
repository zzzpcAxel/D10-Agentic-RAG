"""Run V0–V4 over a versioned question set and save one JSON record per run."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from rag.answering import RETRIEVAL_CONFIGS, answer_question
from rag.corpus import load_corpus
from rag.experiment import provenance, validate_record
from rag.generation import API_PROVIDER, MODEL, MODEL_SETTINGS, GenerationError, load_api_key
from rag.pipeline import Pipeline
from scripts.run_experiments import DEFAULT_QUESTIONS, load_questions


def resume_records(path, jobs, corpus, version):
    """Accept a flushed prefix from the same batch. A failed last row is retried."""
    completed = {}
    reported_models = set()
    with path.open("rb") as source:
        for index, line in enumerate(source):
            try:
                row = json.loads(line)
            except (ValueError, UnicodeError):
                if not line.endswith(b"\n"):
                    break  # interruption in the middle of the last write
                raise
            if index >= len(jobs):
                raise ValueError("Resume file is longer than the selected batch")
            item, config = jobs[index]
            key = (item["question_id"], config)
            if (row["question_id"], row["config"]) != key or row["corpus_version"] != corpus.version:
                raise ValueError(f"Resume order, selection or corpus mismatch at {key}")
            expected = provenance(version, item["question"], config, API_PROVIDER, MODEL, MODEL_SETTINGS)
            if any(row.get(field) != value for field, value in expected.items()):
                raise ValueError(f"Resume fingerprint mismatch at {key}")
            if (row["api_provider"], row["requested_model"], row["model_settings"]) != (API_PROVIDER, MODEL, MODEL_SETTINGS):
                raise ValueError(f"Resume model mismatch at {key}")
            validate_record(row, corpus.by_id.keys(), item["question"])
            if row["status"] == "error":
                if source.read().strip():
                    raise ValueError("Expected a failed record only at the end of the batch")
                break
            reported_models.add(row["model"])
            if len(reported_models) > 1:
                raise ValueError("Resume file mixes different reported models")
            completed[key] = row
    return completed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--configs", nargs="+", choices=RETRIEVAL_CONFIGS, default=list(RETRIEVAL_CONFIGS))
    parser.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)
    parser.add_argument("--question-id", action="append", help="run only this question ID, repeat for more")
    parser.add_argument("--corpus", help="corpus version (default: corpus/CURRENT)")
    parser.add_argument("--out", type=Path, required=True, help="new JSONL output file")
    parser.add_argument("--resume-from", type=Path, help="reuse completed rows from a previous JSONL into a new --out")
    args = parser.parse_args(argv)

    if len(set(args.configs)) != len(args.configs):
        parser.error("config names must be unique")
    corpus = load_corpus(args.corpus)
    try:
        dataset = load_questions(args.questions, corpus_version=corpus.version)
        version = dataset["version"]
        if not isinstance(version, str) or not version.strip():
            raise ValueError("questions require a nonempty version")
        questions = dataset["questions"]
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
    jobs = [(item, config) for item in questions if item["question_id"] in selected for config in args.configs]
    try:
        completed = resume_records(args.resume_from, jobs, corpus, version) if args.resume_from else {}
        api_key = load_api_key() if len(completed) < len(jobs) else None
    except (GenerationError, OSError, KeyError, ValueError, TypeError) as error:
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
        for item, config in jobs:
            key = (item["question_id"], config)
            record = completed.get(key)
            if record is None:
                record = answer_question(
                    pipelines[RETRIEVAL_CONFIGS[config]], item["question"],
                    question_id=item["question_id"], config=config, api_key=api_key,
                )
                record.update(provenance(version, item["question"], config, API_PROVIDER, MODEL, MODEL_SETTINGS))
            output.write(json.dumps(record, ensure_ascii=False, allow_nan=False) + "\n")
            output.flush()
            action = "reused" if key in completed else record["status"]
            print(f"{record['question_id']} {config.upper()} {action} "
                  f"{record['latency_ms']:.1f} ms {record['model_calls']} calls", flush=True)
            if record["status"] == "error":
                print(f"{record['error']['stage']}: {record['error']['message']}", file=sys.stderr)
                return 1
    print(f"Results: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
