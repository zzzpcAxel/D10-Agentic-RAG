#!/usr/bin/env python3
"""Stage 5 -- package one question's retrieval for B and C.

A's hand-off contract (计划书 §3) is ``passage_id``, ``text``, ``source_url``,
``corpus_version``.  This script runs a real question through a real config and
writes those four fields for every returned passage, together with the trace
offset from ``scripts/verify_passages.py`` so a reader can jump back to the
snapshot, and the gold points from the question set so C can score the answer B
writes on top of it.

Output::

    handoff/<question_id>-<config>.json    machine-readable packet (B/C import this)
    handoff/<question_id>-<config>.md      the same packet for reading

Usage::

    python -B -m scripts.export_handoff --question-id dev-03
    python -B -m scripts.export_handoff --question-id dev-01 --config v1
    python -B -m scripts.export_handoff --question "When is the poster due?" --config v0
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _display(path: Path) -> str:
    """Path for user-facing messages: relative inside the repo, absolute outside."""
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


from rag.corpus import load_corpus  # noqa: E402
from rag.obs import Tracer  # noqa: E402
from rag.pipeline import Pipeline, get_config  # noqa: E402

OUT_DIR = ROOT / "handoff"
QUESTIONS = ROOT / "eval" / "dev_questions.json"
TRACE = OUT_DIR / "passage_trace.json"


def load_trace() -> dict[str, dict]:
    if not TRACE.exists():
        print("[warn] handoff/passage_trace.json missing -- run "
              "`python -B -m scripts.verify_passages` for offsets", file=sys.stderr)
        return {}
    data = json.loads(TRACE.read_text(encoding="utf-8"))
    return {rec["passage_id"]: rec for rec in data["passages"]}


def find_question(question_id: str) -> dict:
    data = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    for item in data["questions"]:
        if item["question_id"] == question_id:
            return item
    raise SystemExit(f"{question_id} not in {QUESTIONS.name}; "
                     f"available: {[q['question_id'] for q in data['questions']]}")


def build_packet(question_id: str, question: str, config_name: str, top_k: int | None,
                 corpus, gold: dict | None = None) -> dict:
    config = get_config(config_name, **({"top_k": top_k} if top_k is not None else {}))
    pipeline = Pipeline(corpus, config)
    pipeline.warmup()
    result = pipeline.run(question)
    trace = load_trace()

    evidence = []
    for rank, item in enumerate(result.evidence, start=1):
        rec = trace.get(item.passage_id, {})
        evidence.append({
            "rank": rank,
            "passage_id": item.passage_id,
            "text": item.text,
            "source_url": item.source_url,
            "corpus_version": item.corpus_version,
            "section": item.section,
            "score": item.score,
            "retriever_ranks": item.ranks,
            "text_sha256": corpus.get(item.passage_id).text_sha256,
            "raw_file": rec.get("raw_file"),
            "raw_snapshot_sha256": rec.get("raw_snapshot_sha256"),
            "offset_in_snapshot_text": rec.get("offset_in_snapshot_text"),
        })

    return {
        "handoff": "A -> B/C",
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "question_id": question_id,
        "question": question,
        "corpus_version": corpus.version,
        "config": config.describe(),
        "top_k": config.top_k,
        "per_query_k": config.per_query_k,
        "retrieved_ids": result.passage_ids,
        "evidence": evidence,
        "subqueries": [s.to_dict() for s in result.subqueries],
        "latency_ms": round(result.latency_ms, 3),
        "retrieval_calls": result.retrieval_calls,
        "docs_scored": result.docs_scored,
        "trace_id": result.trace_id,
        "reproduce": (f'python -B -m rag.cli --question "{question}" '
                      f"--config {config.name} --json"),
        # Scoring reference for C.  Absent for ad-hoc questions, which have no gold.
        "gold": {
            "answerable": gold.get("answerable", True),
            "kind": gold.get("kind", ""),
            "support_ids": gold.get("support_ids", []),
            "points": gold.get("points", []),
        } if gold else None,
    }


def to_markdown(packet: dict, gold: dict | None) -> str:
    lines = [f"# 交接包 · {packet['question_id']} · {packet['config']['name'].upper()}\n"]
    lines.append(f"- 问题：**{packet['question']}**")
    lines.append(f"- 语料版本：`{packet['corpus_version']}`")
    lines.append(f"- 配置：{packet['config']['label']}（top_k={packet['top_k']}，"
                 f"retrievers={packet['config']['retrievers']}，merge={packet['config']['merge']}）")
    lines.append(f"- 检索调用：{packet['retrieval_calls']} 次；检索耗时：{packet['latency_ms']} ms；"
                 f"trace_id：`{packet['trace_id']}`")
    lines.append(f"- 复现：`{packet['reproduce']}`\n")

    lines.append("## 返回的段落（按排名）\n")
    for ev in packet["evidence"]:
        lines.append(f"### {ev['rank']}. `{ev['passage_id']}`  score={ev['score']}\n")
        lines.append(f"- 来源：{ev['source_url']}")
        lines.append(f"- 章节：{ev['section']}")
        lines.append(f"- 版本：`{ev['corpus_version']}`　段落哈希：`{ev['text_sha256'][:16]}…`")
        lines.append(f"- 快照回查：`{ev['raw_file']}` 偏移 {ev['offset_in_snapshot_text']}"
                     f"（快照 sha256 `{str(ev['raw_snapshot_sha256'])[:16]}…`）")
        lines.append(f"- 各检索器排名：{ev['retriever_ranks']}\n")
        lines.append("> " + ev["text"].replace("\n", " ") + "\n")

    if gold:
        lines.append("## 评分参考（C 使用）\n")
        lines.append(f"- 可答：{gold.get('answerable')}　题型：{gold.get('kind')}　"
                     f"语言：{gold.get('lang')}")
        lines.append(f"- 必需段落：{', '.join(gold.get('support_ids') or []) or '—'}\n")
        lines.append("| 要点 | 期望内容 | 支撑段落 | 期望包含的词 |\n| --- | --- | --- | --- |")
        for point in gold.get("points", []):
            lines.append(f"| {point['point_id']} | {point['text']} | "
                         f"{', '.join(point['support_ids'])} | "
                         f"{', '.join(point.get('expect_contains') or [])} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--question-id", default=None, help="id from eval/dev_questions.json")
    ap.add_argument("--question", default=None, help="free-form question instead")
    ap.add_argument("--config", default="v0", choices=["v0", "v1", "v2"])
    ap.add_argument("--top-k", type=int, default=None)
    ap.add_argument("--corpus", default=None)
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = ap.parse_args(argv)
    if args.top_k is not None and args.top_k < 1:
        ap.error("--top-k must be positive")

    if not args.question_id and not args.question:
        ap.error("give --question-id or --question")

    corpus = load_corpus(args.corpus)
    gold = None
    if args.question_id:
        gold = find_question(args.question_id)
        question_id = args.question_id
        question = gold["question"]
    else:
        question_id = "adhoc"
        question = args.question

    packet = build_packet(question_id, question, args.config, args.top_k, corpus, gold)
    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = f"{question_id}-{args.config}"
    (out_dir / f"{stem}.json").write_text(
        json.dumps(packet, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out_dir / f"{stem}.md").write_text(to_markdown(packet, gold), encoding="utf-8")

    print(f"[{packet['config']['name']}] {question}")
    print(f"  retrieved: {', '.join(packet['retrieved_ids'])}")
    print(f"  calls={packet['retrieval_calls']}  latency={packet['latency_ms']} ms  "
          f"corpus={packet['corpus_version']}")
    if gold:
        support = set(gold.get("support_ids") or [])
        hits = [pid for pid in packet["retrieved_ids"] if pid in support]
        print(f"  support={sorted(support)}  found={hits}"
              f"  {'complete' if support and support <= set(packet['retrieved_ids']) else 'INCOMPLETE'}")
    print(f"\n-> {_display(out_dir)}/{stem}.json")
    print(f"-> {_display(out_dir)}/{stem}.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
