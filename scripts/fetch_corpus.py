#!/usr/bin/env python3
"""Stage 3a -- snapshot every corpus source into ``corpus/raw/``.

The snapshot step is deliberately separate from the build step
(``scripts/build_corpus.py``): the build is a pure function of the files in
``corpus/raw/``, so a rebuild months later reproduces byte-identical passages
even if the live web page has changed.  Only this script touches the network.

Usage::

    python -B -m scripts.fetch_corpus            # fetch what is missing
    python -B -m scripts.fetch_corpus --force    # re-fetch everything
    python -B -m scripts.fetch_corpus --check    # diff live page vs snapshot

Stdlib only, no third-party packages (see docs/A-worklog.md).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import ssl
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "corpus" / "raw"
SOURCES_FILE = ROOT / "corpus" / "sources.json"

USER_AGENT = "D10-RAG-corpus-pipeline/1.0 (course project; snapshot for reproducibility)"
TIMEOUT = 30

# Source registry.  ``id`` is stable and appears in every passage record.
SOURCES = [
    {
        "source_id": "course-guide",
        "title": "CSC5051/CSC6052/MDS5110 NLP Fall 2026 - Final Project Guide & Challenge Tracks",
        "url": "https://nlp-course-cuhksz.github.io/final-project.html",
        "raw_file": "final-project.html",
        # The page prints its own revision date; we record it next to the bytes
        # we snapshot, so a stale snapshot is visible without re-fetching.
        "published_revision": "updated Nov. 13th, 2026",
    },
]


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _candidate_ca_bundles() -> list[str]:
    """Common CA bundles, so a stock python.org / Homebrew interpreter works.

    macOS ships ``/etc/ssl/cert.pem``; Debian/Ubuntu ships
    ``/etc/ssl/certs/ca-certificates.crt``; ``certifi`` (when installed) is the
    most portable answer.  We only fall back to these when the interpreter's own
    default store is unusable.
    """
    paths = [
        os.environ.get("SSL_CERT_FILE", ""),
        "/etc/ssl/cert.pem",
        "/etc/ssl/certs/ca-certificates.crt",
        "/usr/local/etc/openssl/cert.pem",
        "/opt/homebrew/etc/ca-certificates/cert.pem",
    ]
    try:  # optional, never required
        import certifi  # type: ignore

        paths.append(certifi.where())
    except Exception:  # noqa: BLE001 - certifi is optional
        pass
    return [p for p in paths if p and Path(p).is_file()]


def make_ssl_context() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    if ctx.cert_store_stats().get("x509_ca", 0) > 0:
        return ctx
    for bundle in _candidate_ca_bundles():
        try:
            return ssl.create_default_context(cafile=bundle)
        except (ssl.SSLError, OSError):
            continue
    return ctx  # let the caller surface the original handshake error


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    ctx = make_ssl_context()
    with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as resp:  # noqa: S310
        return resp.read()


def load_registry() -> dict:
    if SOURCES_FILE.exists():
        return json.loads(SOURCES_FILE.read_text(encoding="utf-8"))
    return {"corpus_sources": [], "updated_at": None}


def save_registry(reg: dict) -> None:
    SOURCES_FILE.parent.mkdir(parents=True, exist_ok=True)
    SOURCES_FILE.write_text(
        json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def registry_entry(reg: dict, source_id: str) -> dict | None:
    for entry in reg["corpus_sources"]:
        if entry["source_id"] == source_id:
            return entry
    return None


def cmd_fetch(force: bool) -> int:
    reg = load_registry()
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    rc = 0
    for src in SOURCES:
        path = RAW_DIR / src["raw_file"]
        if path.exists() and not force:
            data = path.read_bytes()
            print(f"[skip] {src['source_id']}: snapshot exists "
                  f"({len(data)} B, sha256 {sha256_bytes(data)[:12]}...)")
            continue
        try:
            data = fetch(src["url"])
        except (urllib.error.URLError, OSError) as exc:  # pragma: no cover - network
            print(f"[fail] {src['source_id']}: {exc}", file=sys.stderr)
            rc = 1
            continue
        path.write_bytes(data)
        entry = {
            "source_id": src["source_id"],
            "title": src["title"],
            "url": src["url"],
            "raw_file": f"corpus/raw/{src['raw_file']}",
            "bytes": len(data),
            "sha256": sha256_bytes(data),
            "fetched_at": utc_now(),
            "published_revision": src["published_revision"],
        }
        reg["corpus_sources"] = [
            e for e in reg["corpus_sources"] if e["source_id"] != src["source_id"]
        ] + [entry]
        print(f"[ok]   {src['source_id']}: {len(data)} B -> {path.relative_to(ROOT)}")
    reg["updated_at"] = utc_now()
    save_registry(reg)
    return rc


def cmd_check() -> int:
    """Confirm the live page still matches the frozen snapshot."""
    reg = load_registry()
    rc = 0
    for src in SOURCES:
        path = RAW_DIR / src["raw_file"]
        if not path.exists():
            print(f"[missing] {src['source_id']}: no snapshot", file=sys.stderr)
            rc = 1
            continue
        frozen = sha256_bytes(path.read_bytes())
        try:
            live = sha256_bytes(fetch(src["url"]))
        except (urllib.error.URLError, OSError) as exc:  # pragma: no cover - network
            print(f"[error] {src['source_id']}: {exc}", file=sys.stderr)
            rc = 1
            continue
        entry = registry_entry(reg, src["source_id"])
        state = "same" if live == frozen else "CHANGED (live page differs from snapshot)"
        print(f"[{state}] {src['source_id']}")
        print(f"         frozen={frozen[:16]}... live={live[:16]}...")
        if entry:
            print(f"         fetched_at={entry['fetched_at']} "
                  f"revision={entry['published_revision']}")
        if live != frozen:
            # Not an error: the corpus is *pinned* on purpose.  A change means
            # "decide whether to cut corpus v2", not "rebuild silently".
            rc = 2
    return rc


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--force", action="store_true", help="re-fetch even if a snapshot exists")
    ap.add_argument("--check", action="store_true", help="compare live page to the frozen snapshot")
    args = ap.parse_args(argv)
    if args.check:
        return cmd_check()
    return cmd_fetch(force=args.force)


if __name__ == "__main__":
    raise SystemExit(main())
