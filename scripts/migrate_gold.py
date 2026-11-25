#!/usr/bin/env python3
"""Remap passage IDs in a gold/question file when the corpus is re-cut.

Passage IDs are positional (``P001`` ...), so adding or dropping one passage
renumbers everything after it.  Rather than hand-editing the question set, map
old -> new by *text hash*: the same text keeps its identity even when its number
changes.

Usage::

    python -B -m scripts.migrate_gold --old corpus/v1-old --new corpus/v1 \
        --gold eval/dev_questions.json --in-place

Without ``--in-place`` it prints the remapped JSON and a summary.  A passage
whose text disappeared from the new corpus is reported as a hard error: the
question should be re-annotated, not silently lose its evidence.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

ID_FIELDS = ("support_ids", "alt_ids", "retrieved_ids")


def load_hashes(directory: Path) -> dict[str, str]:
    """passage_id -> text_sha256 for one corpus version."""
    out: dict[str, str] = {}
    path = directory / "passages.jsonl"
    if not path.exists():
        raise SystemExit(f"no passages.jsonl in {directory}")
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            out[rec["passage_id"]] = rec["text_sha256"]
    return out


def migrate(node, mapping: dict[str, str], missing: list[str]):
    if isinstance(node, dict):
        for key, value in list(node.items()):
            if key in ID_FIELDS and isinstance(value, list):
                new_ids = []
                for pid in value:
                    if pid in mapping:
                        new_ids.append(mapping[pid])
                    else:
                        missing.append(pid)
                        new_ids.append(pid)
                node[key] = new_ids
            else:
                node[key] = migrate(value, mapping, missing)
        return node
    if isinstance(node, list):
        return [migrate(item, mapping, missing) for item in node]
    return node


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--old", type=Path, required=True, help="old corpus version directory")
    ap.add_argument("--new", type=Path, required=True, help="new corpus version directory")
    ap.add_argument("--gold", type=Path, required=True, help="question/gold JSON to remap")
    ap.add_argument("--in-place", action="store_true")
    args = ap.parse_args(argv)

    old = load_hashes(ROOT / args.old if not args.old.is_absolute() else args.old)
    new = load_hashes(ROOT / args.new if not args.new.is_absolute() else args.new)
    new_by_hash = {}
    for pid, digest in new.items():
        new_by_hash.setdefault(digest, pid)

    mapping: dict[str, str] = {}
    lost: list[str] = []
    for pid, digest in old.items():
        if digest in new_by_hash:
            mapping[pid] = new_by_hash[digest]
        else:
            lost.append(pid)

    gold_path = ROOT / args.gold if not args.gold.is_absolute() else args.gold
    data = json.loads(gold_path.read_text(encoding="utf-8"))
    missing: list[str] = []
    data = migrate(data, mapping, missing)

    changed = {k: v for k, v in mapping.items() if k != v}
    print(f"mapped {len(mapping)} passages, {len(changed)} renumbered", file=sys.stderr)
    if lost:
        print(f"[warn] {len(lost)} old passages no longer exist: {lost[:8]}", file=sys.stderr)
    if missing:
        print(f"[error] references with no match in the new corpus: {sorted(set(missing))}",
              file=sys.stderr)
        return 2

    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if args.in_place:
        gold_path.write_text(text, encoding="utf-8")
        print(f"updated {gold_path}", file=sys.stderr)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
