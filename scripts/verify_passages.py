#!/usr/bin/env python3
"""Stage 4 -- prove every passage can be traced back to the frozen snapshot.

"返回的 ID 能查回原文" is a claim until it is checked.  This script checks it:

1. the passage text still hashes to the value recorded in ``manifest.json``;
2. the passage text occurs *contiguously* in the text extracted from
   ``corpus/raw/`` -- i.e. it is real source text, not a paraphrase;
3. its ``source_url`` anchor (``#section``) exists as an ``id=`` in that snapshot;
4. it records a character offset into the extracted snapshot text so a reader can
   jump straight to the passage.

The extracted text is a pure function of the snapshot (``rag.ingest.node_text``),
so offsets are regenerable: run this script again and the numbers must match.

Output::

    handoff/passage_trace.json     per-passage offset, anchor check, hash
    handoff/passage_trace.md       human-readable summary

Usage::

    python -B -m scripts.verify_passages
    python -B -m scripts.verify_passages --corpus csc5051-guide-v1 --show P022 P025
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


from rag.corpus import load_corpus, sha256_text  # noqa: E402
from rag.ingest import node_text, parse_dom  # noqa: E402

OUT_DIR = ROOT / "handoff"


def flatten(html: str) -> str:
    """The snapshot as one normalised string -- the coordinate system for offsets."""
    return node_text(parse_dom(html))


def locate(flat: str, passage_text: str) -> tuple[int, str]:
    """Find a passage in the flattened snapshot.

    Table rows carry ``" | "`` cell separators that the flattening turns into a
    single space, so the naive search is retried with the separators collapsed.
    Returns ``(offset, form)`` with ``form`` naming the variant that matched and
    ``offset == -1`` when the passage is not found.
    """
    for form, needle in (("exact", passage_text),
                         ("cells_as_space", passage_text.replace(" | ", " "))):
        at = flat.find(needle)
        if at >= 0:
            return at, form
    return -1, "missing"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpus", default=None, help="corpus version (default: corpus/CURRENT)")
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    ap.add_argument("--show", nargs="*", default=[], help="print these passages' traces")
    args = ap.parse_args(argv)

    corpus = load_corpus(args.corpus)
    sources = {s["source_id"]: s for s in corpus.manifest["sources"]}

    flats: dict[str, str] = {}
    for source_id, entry in sources.items():
        raw = ROOT / entry["raw_file"]
        flats[source_id] = flatten(raw.read_text(encoding="utf-8"))

    records = []
    missing = []
    anchors_bad = []
    for passage in corpus.passages:
        flat = flats[passage.source_id]
        offset, form = locate(flat, passage.text)
        anchor = passage.source_url.partition("#")[2]
        raw_html = (ROOT / sources[passage.source_id]["raw_file"]).read_text(encoding="utf-8")
        anchor_ok = bool(anchor) and f'id="{anchor}"' in raw_html
        hash_ok = sha256_text(passage.text) == passage.text_sha256
        record = {
            "passage_id": passage.passage_id,
            "section_id": passage.section_id,
            "source_id": passage.source_id,
            "source_url": passage.source_url,
            "corpus_version": passage.corpus_version,
            "raw_file": sources[passage.source_id]["raw_file"],
            "raw_snapshot_sha256": sources[passage.source_id]["sha256"],
            "char_count": passage.char_count,
            "text_sha256": passage.text_sha256,
            "offset_in_snapshot_text": offset,
            "match_form": form,
            "anchor_found_in_snapshot": anchor_ok,
            "hash_ok": hash_ok,
        }
        records.append(record)
        if offset < 0:
            missing.append(passage.passage_id)
        if not anchor_ok:
            anchors_bad.append(passage.passage_id)

    total = len(records)
    traced = sum(1 for r in records if r["offset_in_snapshot_text"] >= 0)
    payload = {
        "corpus_version": corpus.version,
        "checked": total,
        "traced": traced,
        "missing": missing,
        "anchor_missing": anchors_bad,
        "sources": {sid: {"raw_file": e["raw_file"], "sha256": e["sha256"],
                          "url": e["url"]} for sid, e in sources.items()},
        "passages": records,
    }

    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "passage_trace.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"corpus={corpus.version}  passages={total}  traced={traced}")
    if missing:
        print(f"[fail] not found in snapshot: {missing}")
    if anchors_bad:
        print(f"[warn] anchor id missing in snapshot: {anchors_bad[:10]}")
    for pid in args.show:
        rec = next((r for r in records if r["passage_id"] == pid), None)
        if rec is None:
            print(f"{pid}: not in corpus {corpus.version}")
            continue
        print(f"\n{rec['passage_id']}  offset={rec['offset_in_snapshot_text']}  "
              f"form={rec['match_form']}  anchor_ok={rec['anchor_found_in_snapshot']}")
        print(f"  {rec['source_url']}")
        print("  " + corpus.get(pid).text[:160].replace("\n", " ") + " …")

    (out_dir / "passage_trace.md").write_text(
        _report(payload, sources), encoding="utf-8")
    print(f"\n-> {_display(out_dir)}/passage_trace.json")
    print(f"-> {_display(out_dir)}/passage_trace.md")
    return 0 if not missing else 1


def _report(payload: dict, sources: dict) -> str:
    lines = [f"# 段落可回查性核验 · `{payload['corpus_version']}`\n"]
    lines.append(f"- 段落总数：{payload['checked']}，在冻结快照中定位成功：{payload['traced']}")
    lines.append(f"- 定位失败：{payload['missing'] or '无'}")
    lines.append(f"- 锚点缺失：{payload['anchor_missing'] or '无'}")
    lines.append("- 偏移量坐标系：`rag.ingest.node_text(parse_dom(raw_html))`，可由 "
                 "`python -B -m scripts.verify_passages` 复算\n")
    lines.append("## 快照\n")
    lines.append("| source_id | 文件 | sha256 | URL |\n| --- | --- | --- | --- |")
    for sid, meta in payload["sources"].items():
        lines.append(f"| {sid} | `{meta['raw_file']}` | `{meta['sha256'][:16]}…` | "
                     f"{meta['url']} |")
    lines.append("\n## 核验记录（前 20 段）\n")
    lines.append("| passage_id | 章节 | 偏移 | 匹配方式 | 锚点 | 哈希 |\n"
                 "| --- | --- | --- | --- | --- | --- |")
    for rec in payload["passages"][:20]:
        lines.append(f"| {rec['passage_id']} | {rec['section_id']} | "
                     f"{rec['offset_in_snapshot_text']} | {rec['match_form']} | "
                     f"{'✅' if rec['anchor_found_in_snapshot'] else '❌'} | "
                     f"{'✅' if rec['hash_ok'] else '❌'} |")
    lines.append(f"\n完整记录见 `handoff/passage_trace.json`（{payload['checked']} 段）。\n")
    return "\n".join(lines)


if __name__ == "__main__":
    raise SystemExit(main())
