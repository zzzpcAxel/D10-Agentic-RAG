#!/usr/bin/env python3
"""Stage 3 -- turn the frozen snapshots in ``corpus/raw/`` into a versioned corpus.

Output (one directory per corpus version, never edited in place)::

    corpus/v1/passages.jsonl    one JSON object per passage (the retrieval unit)
    corpus/v1/manifest.json     provenance + per-passage sha256 + build params
    corpus/CURRENT              the version the code reads by default

The build is a pure function of ``corpus/raw/*`` plus the parameters recorded in
the manifest, so ``--verify`` can re-run it and prove the corpus still matches
its manifest (this is what "版本固定" means operationally).

Usage::

    python -B -m scripts.build_corpus                 # build/lock corpus v1
    python -B -m scripts.build_corpus --verify        # rebuild & diff hashes
    python -B -m scripts.build_corpus --out-dir corpus/v2 --version csc5051-guide-v2

Stdlib only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from rag.corpus import sha256_text  # noqa: E402
from rag.ingest import blocks_to_passages, parse_html  # noqa: E402

DEFAULT_VERSION = "csc5051-guide-v1"
DEFAULT_OUT = ROOT / "corpus" / "v1"
SCHEMA_VERSION = 1
BUILD_PARAMS = {"max_chars": 700, "min_chars": 140, "require_section": True}


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_registry() -> dict:
    path = ROOT / "corpus" / "sources.json"
    if not path.exists():
        raise SystemExit("corpus/sources.json missing -- run scripts.fetch_corpus first")
    return json.loads(path.read_text(encoding="utf-8"))


def build(corpus_version: str) -> tuple[list[dict], dict]:
    reg = load_registry()
    passages: list[dict] = []
    used_sources = []
    for entry in reg["corpus_sources"]:
        raw_path = ROOT / entry["raw_file"]
        if not raw_path.exists():
            raise SystemExit(f"snapshot missing: {entry['raw_file']}")
        html = raw_path.read_text(encoding="utf-8")
        actual = sha256_bytes(html.encode("utf-8"))
        if actual != entry["sha256"]:
            raise SystemExit(
                f"snapshot hash mismatch for {entry['source_id']}\n"
                f"  manifest {entry['sha256'][:16]}  file {actual[:16]}\n"
                "  corpus/raw changed after sources.json was written; re-run "
                "scripts.fetch_corpus --force and cut a new corpus version."
            )
        blocks = parse_html(html)
        if BUILD_PARAMS.get("require_section"):
            # Drop the hero/badge/footer block that sits outside every
            # <section>: it repeats the schedule table and carries emoji chips,
            # so it only competes with the real passages.
            blocks = [b for b in blocks if b.section_id]
        chunk_params = {k: v for k, v in BUILD_PARAMS.items()
                        if k in {"max_chars", "min_chars"}}
        part = blocks_to_passages(
            blocks,
            source_id=entry["source_id"],
            source_url=entry["url"],
            corpus_version=corpus_version,
            **chunk_params,
        )
        passages.extend(part)
        used_sources.append({
            "source_id": entry["source_id"],
            "url": entry["url"],
            "title": entry["title"],
            "raw_file": entry["raw_file"],
            "sha256": entry["sha256"],
            "fetched_at": entry["fetched_at"],
            "published_revision": entry.get("published_revision", ""),
            "extracted_blocks": len(blocks),
            "passages": len(part),
        })

    manifest = {
        "corpus_version": corpus_version,
        "schema_version": SCHEMA_VERSION,
        "created_at": utc_now(),
        "build": {
            "command": "python -B -m scripts.build_corpus",
            "params": BUILD_PARAMS,
            "python": platform.python_version(),
        },
        "sources": used_sources,
        "stats": {
            "n_passages": len(passages),
            "total_chars": sum(p["char_count"] for p in passages),
            "mean_chars": round(
                sum(p["char_count"] for p in passages) / max(1, len(passages)), 1
            ),
            "min_chars": min((p["char_count"] for p in passages), default=0),
            "max_chars": max((p["char_count"] for p in passages), default=0),
        },
        "passage_hashes": {p["passage_id"]: p["text_sha256"] for p in passages},
    }
    return passages, manifest


def write_corpus(out_dir: Path, passages: list[dict], manifest: dict) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    with (out_dir / "passages.jsonl").open("w", encoding="utf-8") as fh:
        for p in passages:
            fh.write(json.dumps(p, ensure_ascii=False) + "\n")
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (ROOT / "corpus" / "CURRENT").write_text(manifest["corpus_version"] + "\n",
                                             encoding="utf-8")


def verify(out_dir: Path) -> int:
    manifest_path = out_dir / "manifest.json"
    if not manifest_path.exists():
        print(f"[fail] no manifest at {manifest_path}", file=sys.stderr)
        return 1
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    passages, rebuilt = build(manifest["corpus_version"])
    problems = []

    disk: dict[str, str] = {}
    invalid_hashes = []
    duplicate_ids = []
    for line in (out_dir / "passages.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            passage_id = rec["passage_id"]
            if passage_id in disk:
                duplicate_ids.append(passage_id)
            actual_hash = sha256_text(rec["text"])
            if actual_hash != rec["text_sha256"]:
                invalid_hashes.append(passage_id)
            disk[passage_id] = actual_hash

    expected_hashes = rebuilt["passage_hashes"]
    if invalid_hashes:
        problems.append(f"stored hashes do not match passage text: {invalid_hashes[:5]}")
    if duplicate_ids:
        problems.append(f"duplicate passage IDs on disk: {duplicate_ids[:5]}")
    if manifest.get("passage_hashes") != expected_hashes:
        problems.append("manifest passage hashes differ from the rebuilt corpus")
    if disk != expected_hashes:
        only_disk = sorted(disk.keys() - expected_hashes.keys())
        only_new = sorted(expected_hashes.keys() - disk.keys())
        changed = sorted(k for k in disk.keys() & expected_hashes.keys()
                         if disk[k] != expected_hashes[k])
        problems.append(f"passage hashes differ (only on disk: {only_disk[:5]}, "
                        f"only on rebuild: {only_new[:5]}, changed: {changed[:5]})")

    if manifest["build"]["params"] != BUILD_PARAMS:
        problems.append(f"build params changed: {manifest['build']['params']} != {BUILD_PARAMS}")

    if problems:
        for p in problems:
            print(f"[drift] {p}", file=sys.stderr)
        return 1
    print(f"[ok] {manifest['corpus_version']}: {len(passages)} passages match manifest "
          f"({manifest['stats']['total_chars']} chars)")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out-dir", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--version", default=DEFAULT_VERSION)
    ap.add_argument("--verify", action="store_true",
                    help="rebuild in memory and compare with the existing manifest")
    args = ap.parse_args(argv)

    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    if args.verify:
        return verify(out_dir)

    passages, manifest = build(args.version)
    write_corpus(out_dir, passages, manifest)
    st = manifest["stats"]
    print(f"[ok] {args.version}: {st['n_passages']} passages, {st['total_chars']} chars, "
          f"mean {st['mean_chars']}, range {st['min_chars']}-{st['max_chars']}")
    print(f"     -> {out_dir.relative_to(ROOT)}/passages.jsonl")
    print(f"     -> {out_dir.relative_to(ROOT)}/manifest.json")
    print(f"     CURRENT = {args.version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
