#!/usr/bin/env python3
"""Stage 6 -- cut a small, re-checkable batch of passages for B and C.

The batch is *not* a copy of the corpus.  It is a short list of passage IDs with
everything a teammate needs to use them without opening ``passages.jsonl``:
the text, the source, the corpus version, the hash, the offset into the frozen
snapshot, and which dev questions rely on it.

Output::

    handoff/batch-a.jsonl      one JSON object per passage
    handoff/batch-a.md         the same, readable

Usage::

    python -B -m scripts.export_batch                     # default batch
    python -B -m scripts.export_batch --ids P022 P025 P210
"""

from __future__ import annotations

import argparse
import json
import sys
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

OUT_DIR = ROOT / "handoff"
QUESTIONS = ROOT / "eval" / "dev_questions.json"
TRACE = OUT_DIR / "passage_trace.json"

# The batch B needs for its first real generation and C needs for its first
# scoring: the schedule/grading block, the report rules, and the D10 brief.
DEFAULT_IDS = ["P022", "P023", "P025", "P026", "P027", "P208", "P209", "P210",
               "P345", "P354", "P360"]


def load_trace() -> dict[str, dict]:
    if not TRACE.exists():
        return {}
    data = json.loads(TRACE.read_text(encoding="utf-8"))
    return {rec["passage_id"]: rec for rec in data["passages"]}


def users_of(pid: str) -> list[str]:
    if not QUESTIONS.exists():
        return []
    data = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    used = []
    for item in data["questions"]:
        if pid in (item.get("support_ids") or []):
            used.append(item["question_id"])
    return used


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", nargs="*", default=DEFAULT_IDS)
    ap.add_argument("--corpus", default=None)
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = ap.parse_args(argv)

    corpus = load_corpus(args.corpus)
    trace = load_trace()
    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    for pid in args.ids:
        passage = corpus.get(pid)
        rec = trace.get(pid, {})
        rows.append({
            "passage_id": passage.passage_id,
            "text": passage.text,
            "source_url": passage.source_url,
            "corpus_version": passage.corpus_version,
            "section": passage.section,
            "section_id": passage.section_id,
            "char_count": passage.char_count,
            "text_sha256": passage.text_sha256,
            "raw_file": rec.get("raw_file"),
            "raw_snapshot_sha256": rec.get("raw_snapshot_sha256"),
            "offset_in_snapshot_text": rec.get("offset_in_snapshot_text"),
            "used_by_questions": users_of(pid),
        })

    with (out_dir / "batch-a.jsonl").open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    lines = [f"# 交接批次 · `{corpus.version}`\n"]
    lines.append(f"{len(rows)} 段，均为冻结快照中的原文，可按 `offset_in_snapshot_text` 回查。\n")
    lines.append("| passage_id | 章节 | 字符 | 用于开发题 | 原文（截断） |\n"
                 "| --- | --- | --- | --- | --- |")
    for row in rows:
        snippet = row["text"].replace("|", "\\|")[:90]
        lines.append(f"| `{row['passage_id']}` | {row['section_id']} | {row['char_count']} | "
                     f"{', '.join(row['used_by_questions']) or '—'} | {snippet}… |")
    (out_dir / "batch-a.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"batch: {len(rows)} passages from {corpus.version}")
    for row in rows:
        print(f"  {row['passage_id']:<5} {row['section_id']:<8} "
              f"{row['char_count']:>4} chars  used by: {', '.join(row['used_by_questions']) or '—'}")
    print(f"\n-> {_display(out_dir)}/batch-a.jsonl")
    print(f"-> {_display(out_dir)}/batch-a.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
