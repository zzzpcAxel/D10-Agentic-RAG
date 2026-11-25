"""Command line for the retrieval side of the pipeline.

    python -B -m rag.cli --question "When is the poster due?" --config v0
    python -B -m rag.cli --question "..." --config v2 --json --log logs/run.jsonl
    python -B -m rag.cli --question "..." --config v1 --explain
    python -B -m rag.cli --demo
    python -B -m rag.cli --corpus-info

``--json`` prints the full record (sub-queries, evidence with ranks, stage
timings) which is the object B consumes and C scores.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from rag.corpus import load_corpus
from rag.obs import Tracer
from rag.pipeline import PRESETS, Pipeline, get_config
from rag.text import truncate

DEMO_QUESTIONS = [
    "When is the poster due?",
    "When is the poster submission deadline and how long is each team's pitch?",
    "How many pages may the final report have, and which statements must it include?",
    "What are the deliverables for the D10 brief and what should it compare?",
]


def build_config(args, name: str | None = None):
    overrides = {}
    if args.top_k is not None:
        overrides["top_k"] = args.top_k
    if args.per_query_k is not None:
        overrides["per_query_k"] = args.per_query_k
    return get_config(name or args.config, **overrides)


def render(result, *, explain: bool = False) -> str:
    lines = []
    config = result.config.upper()
    lines.append(f"[{config}] {result.question}")
    if result.subqueries and (len(result.subqueries) > 1 or explain):
        lines.append("  sub-queries:")
        for sq in result.subqueries:
            lines.append(f"    {sq.subquery_id} ({sq.intent}, w={sq.weight}): {sq.text}")
    lines.append("  evidence:")
    for idx, item in enumerate(result.evidence, start=1):
        ranks = ", ".join(f"{k}#{v}" for k, v in sorted(item.ranks.items()))
        lines.append(f"    {idx}. {item.passage_id} score={item.score:.4f} [{ranks}] "
                     f"{truncate(item.text, 110)}")
    lines.append(f"  latency={result.latency_ms:.2f} ms  calls={result.retrieval_calls}  "
                 f"corpus={result.corpus_version}")
    if explain:
        for stage in result.stages:
            detail = " ".join(f"{k}={v}" for k, v in stage.detail.items())
            lines.append(f"    stage {stage.stage:<9} {stage.duration_ms:7.2f} ms  {detail}")
        for note in result.notes:
            lines.append(f"    note: {note}")
    return "\n".join(lines)


def cmd_question(args) -> int:
    corpus = load_corpus(args.corpus)
    tracer = Tracer(args.log) if args.log else None
    pipeline = Pipeline(corpus, build_config(args), planner=args.planner, tracer=tracer)
    result = pipeline.run(args.question)
    if args.json:
        print(result.to_json())
    else:
        print(render(result, explain=args.explain))
    return 0


def cmd_demo(args) -> int:
    corpus = load_corpus(args.corpus)
    tracer = Tracer(args.log) if args.log else None
    for question in DEMO_QUESTIONS:
        print("=" * 78)
        for name in ("v0", "v1", "v2"):
            pipeline = Pipeline(corpus, build_config(args, name), tracer=tracer)
            print(render(pipeline.run(question)))
            print("-" * 78)
        print()
    return 0


def cmd_corpus_info(args) -> int:
    corpus = load_corpus(args.corpus)
    print(json.dumps(corpus.describe(), ensure_ascii=False, indent=2))
    sections: dict[str, int] = {}
    for passage in corpus.passages:
        sections[passage.section_id or "(front matter)"] = sections.get(
            passage.section_id or "(front matter)", 0) + 1
    print("passages per section:")
    for name, count in sorted(sections.items(), key=lambda kv: -kv[1]):
        print(f"  {name:<12} {count}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--question", help="question text")
    ap.add_argument("--config", default="v0", choices=sorted(PRESETS))
    ap.add_argument("--top-k", type=int, default=None, help="final evidence count")
    ap.add_argument("--per-query-k", type=int, default=None, help="docs per retrieval call")
    ap.add_argument("--planner", default="rule", choices=["rule", "none", "llm"])
    ap.add_argument("--corpus", default=None, help="corpus version (default: corpus/CURRENT)")
    ap.add_argument("--json", action="store_true", help="print the full JSON record")
    ap.add_argument("--explain", action="store_true", help="print per-stage timings and notes")
    ap.add_argument("--log", default=None, help="append a JSONL trace to this path")
    ap.add_argument("--demo", action="store_true", help="run four questions across V0/V1/V2")
    ap.add_argument("--corpus-info", action="store_true", help="print corpus statistics")
    args = ap.parse_args(argv)

    if args.corpus_info:
        return cmd_corpus_info(args)
    if args.demo:
        return cmd_demo(args)
    if not args.question:
        ap.error("--question is required (or use --demo / --corpus-info)")
    return cmd_question(args)


if __name__ == "__main__":
    sys.exit(main())
