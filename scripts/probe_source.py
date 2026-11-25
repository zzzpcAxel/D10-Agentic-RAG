#!/usr/bin/env python3
"""Stage 2 -- screen a candidate document domain before the group commits to it.

Picking a corpus is a decision the whole team lives with for four weeks, so it
should be made on measurements, not on how promising a web page looks.  This
script runs the same five checks on every candidate and writes one table:

1. **Can it be fetched and pinned?**  snapshot -> sha256, content type, page
   revision / "last updated" string when the page carries one.
2. **Does it cut into usable passages?**  the real pipeline parameters
   (``max_chars=700`` / ``min_chars=140``) are applied unchanged.
3. **Can a passage be traced back?**  every passage must occur contiguously in
   the extracted snapshot text, and its section anchor must exist.
4. **Is it fact-dense enough to ask graded questions?**  share of passages that
   carry a date, a number, a duration or a percentage -- questions like "when
   is X due" and "how many points" need those to have a right answer.
5. **Is it structured?**  distinct section anchors.  A format with no headings
   (e.g. a PDF) still works for retrieval but costs manual segmentation, and
   that cost is exactly what the team needs to see before choosing.

Formats: HTML is parsed with the production parser (``rag.ingest``).  PDF is
read with a stdlib-only, best-effort extractor -- good enough to *size* the
job, not good enough to ship: it keeps no headings and no paragraph breaks, so
its passage quality is reported as a lower bound.

Output::

    corpus/probe/<slug>/raw.<ext>     the frozen snapshot used for the numbers
    corpus/probe/report.json          every metric, per candidate
    corpus/probe/report.md            the comparison table

Usage::

    python -B -m scripts.probe_source --url <url> [--url <url> ...]
    python -B -m scripts.probe_source --preset        # the four candidates in §2 of the hand-off
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.request
import zlib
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


from rag.ingest import (  # noqa: E402
    Block,
    blocks_to_passages,
    node_text,
    parse_dom,
    parse_html,
    split_sentences,
)

OUT_DIR = ROOT / "corpus" / "probe"
MAX_CHARS = 700
MIN_CHARS = 140
UA = "Mozilla/5.0 (compatible; D10-corpus-probe/1.0)"

# The four registers the group is choosing between.  Keep the list short: a
# corpus shortlist that is itself a research project helps nobody.
PRESETS = [
    ("course-guide",
     "https://nlp-course-cuhksz.github.io/final-project.html"),
    ("lecture-slides",
     "https://nlp-course-cuhksz.github.io/materials/2026_fall_slides/"
     "Lecture08_Final_Projects_and_Research_Sharing.pdf"),
    ("python-docs",
     "https://docs.python.org/3.12/library/json.html"),
    ("rfc-9110",
     "https://www.rfc-editor.org/rfc/rfc9110.html"),
]

DATE_RE = re.compile(
    r"\b(19|20)\d{2}\b"                                    # year
    r"|\b\d{1,2}:\d{2}\b"                                  # clock time
    r"|\b(January|February|March|April|May|June|July|August|September|"
    r"October|November|December|Jan\.|Feb\.|Mar\.|Apr\.|Jun\.|Jul\.|Aug\.|"
    r"Sep\.|Oct\.|Nov\.|Dec\.)\b"
    r"|\b\d+(\.\d+)?\s?(%|points?|pages?|minutes?|hours?|days?|weeks?)\b"
    r"|\bRFC\s?\d{3,4}\b",
    re.IGNORECASE,
)


# --------------------------------------------------------------------------- #
# fetch
# --------------------------------------------------------------------------- #

def slugify(name: str, url: str) -> str:
    if name:
        return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return re.sub(r"[^a-z0-9]+", "-", url.lower()).strip("-")[-40:]


def _ssl_context() -> ssl.SSLContext:
    """macOS ships Python without the system CA bundle wired in; find one.

    Order: certifi (if the user has it), the macOS/OpenSSL bundle, then the
    interpreter default.  Verification is never disabled -- a corpus snapshot
    whose provenance you cannot trust is worse than no snapshot.
    """
    for cafile in ("/etc/ssl/cert.pem", "/usr/local/etc/openssl/cert.pem"):
        if Path(cafile).exists():
            return ssl.create_default_context(cafile=cafile)
    try:
        import certifi  # noqa: PLC0415
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


def fetch(url: str, proxy: str | None, timeout: int = 60) -> tuple[bytes, dict]:
    handlers = [urllib.request.HTTPSHandler(context=_ssl_context())]
    if proxy:
        handlers.append(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
    opener = urllib.request.build_opener(*handlers)
    request = urllib.request.Request(url, headers={"User-Agent": UA})
    started = time.perf_counter()
    with opener.open(request, timeout=timeout) as response:
        body = response.read()
        meta = {
            "status": response.status,
            "content_type": response.headers.get("Content-Type", ""),
            "last_modified": response.headers.get("Last-Modified"),
            "etag": response.headers.get("ETag"),
            "fetch_ms": round((time.perf_counter() - started) * 1000.0),
        }
    return body, meta


# --------------------------------------------------------------------------- #
# PDF (best effort, stdlib only)
# --------------------------------------------------------------------------- #

_PDF_STRING = re.compile(r"\((?:[^()\\]|\\.)*\)")
_PDF_TJ = re.compile(r"\[(.*?)\]\s*TJ", re.S)
_PDF_TJ_STRINGS = re.compile(r"\((?:[^()\\]|\\.)*\)")


def _unescape_pdf(fragment: str) -> str:
    def fix(match: re.Match) -> str:
        token = match.group(1)
        mapping = {"n": "\n", "r": "\n", "t": "\t", "b": "", "f": "",
                   "(": "(", ")": ")", "\\": "\\"}
        return mapping.get(token, token)

    return re.sub(r"\\(.)", fix, fragment)


def _pdf_text(raw: bytes) -> list[str]:
    """Return one string per decoded content stream (≈ one per page)."""
    pages: list[str] = []
    for stream in re.findall(rb"stream\r?\n(.*?)endstream", raw, re.S):
        try:
            decoded = zlib.decompress(stream)
        except zlib.error:
            continue
        parts: list[str] = []
        # TJ arrays hold the visible text; the numbers between strings are kerning
        # adjustments, so they are dropped rather than spaced.
        for array in _PDF_TJ.findall(decoded.decode("latin-1", "ignore")):
            for fragment in _PDF_TJ_STRINGS.findall(array):
                parts.append(_unescape_pdf(fragment[1:-1]))
        for fragment in _PDF_STRING.findall(decoded.decode("latin-1", "ignore")):
            parts.append(_unescape_pdf(fragment[1:-1]))
        text = "".join(parts).strip()
        if text:
            pages.append(text)
    return pages


def pdf_blocks(raw: bytes) -> list[Block]:
    """Reuse the production block contract: one block per page, page = section."""
    blocks: list[Block] = []
    for page_no, text in enumerate(_pdf_text(raw), start=1):
        section = f"page-{page_no}"
        for sentence in split_sentences(text):
            blocks.append(Block("para", sentence, section, f"page {page_no}"))
    return blocks


# --------------------------------------------------------------------------- #
# metrics
# --------------------------------------------------------------------------- #

def flatten_blocks(blocks: list[Block]) -> str:
    return " ".join(b.text for b in blocks)


def trace_rate(passages: list[dict], flat: str) -> tuple[float, list[str]]:
    ok, missing = 0, []
    for passage in passages:
        text = passage["text"]
        if flat.find(text) >= 0 or flat.find(text.replace(" | ", " ")) >= 0:
            ok += 1
        else:
            missing.append(passage["passage_id"])
    return (ok / len(passages) if passages else 0.0), missing


def prose_ok(text: str) -> bool:
    """A passage is usable prose when it is mostly printable letters, not bytes.

    The PDF extractor can pick up an image stream and emit 19k characters of
    compressed noise; API reference pages emit code instead of sentences.  Both
    look like "passages" in a raw count, so the count alone would flatter a bad
    source.
    """
    if not text:
        return False
    printable = sum(1 for ch in text if ch.isprintable())
    alpha = sum(1 for ch in text if ch.isalpha() or ch.isspace())
    return printable / len(text) >= 0.98 and alpha / len(text) >= 0.55


def prose_rate(passages: list[dict]) -> tuple[float, list[str]]:
    if not passages:
        return 0.0, []
    bad = [p["passage_id"] for p in passages if not prose_ok(p["text"])]
    return 1 - len(bad) / len(passages), bad[:5]


def fact_density(passages: list[dict]) -> float:
    if not passages:
        return 0.0
    hits = sum(1 for p in passages if DATE_RE.search(p["text"]))
    return hits / len(passages)


def analyse(name: str, url: str, body: bytes, meta: dict, slug: str) -> dict:
    content_type = meta.get("content_type", "")
    is_pdf = body[:4] == b"%PDF" or "pdf" in content_type.lower()

    if is_pdf:
        fmt = "pdf"
        blocks = pdf_blocks(body)
        sections = {b.section_id for b in blocks}
        flat = flatten_blocks(blocks)
    else:
        fmt = "html"
        blocks = parse_html(body.decode("utf-8", "ignore"))
        sections = {b.section_id for b in blocks if b.section_id}
        html = body.decode("utf-8", "ignore")
        flat = node_text(parse_dom(html))

    anchored = [b for b in blocks if b.section_id]
    keep = anchored if len(anchored) > 0.5 * max(1, len(blocks)) else blocks
    passages = blocks_to_passages(
        keep,
        source_id=slug,
        source_url=url,
        corpus_version=f"probe-{slug}",
        max_chars=MAX_CHARS,
        min_chars=MIN_CHARS,
    )

    rate, missing = trace_rate(passages, flat)
    readable, junk = prose_rate(passages)
    revision = ""
    if fmt == "html":
        stripped = re.sub(r"<[^>]+>", " ", html)
        match = re.search(r"(?i)updated?\s+(?:on\s+)?([A-Z][a-z]+\.?\s+\d{1,2}"
                          r"(?:st|nd|rd|th)?,\s*\d{4})", stripped)
        if match:
            revision = "updated " + match.group(1)

    return {
        "name": name,
        "slug": slug,
        "url": url,
        "format": fmt,
        "http_status": meta.get("status"),
        "content_type": content_type,
        "bytes": len(body),
        "sha256": hashlib.sha256(body).hexdigest(),
        "fetched_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "last_modified_header": meta.get("last_modified"),
        "etag": meta.get("etag"),
        "revision_string": revision,
        "blocks": len(blocks),
        "sections": len(sections),
        "passages": len(passages),
        "extracted_chars": len(flat),
        "mean_chars": round(sum(p["char_count"] for p in passages) / max(1, len(passages)), 1),
        "min_chars": min((p["char_count"] for p in passages), default=0),
        "max_chars": max((p["char_count"] for p in passages), default=0),
        "trace_rate": round(rate, 4),
        "prose_rate": round(readable, 4),
        "junk_examples": junk,
        "trace_missing": missing[:5],
        "fact_density": round(fact_density(passages), 4),
        "needs_tooling": fmt == "pdf",
        "structure_note": ("section anchors" if fmt == "html" else
                           "page-level only: no headings, no paragraph breaks"),
    }


# --------------------------------------------------------------------------- #
# report
# --------------------------------------------------------------------------- #

def verdict(row: dict, ref: dict) -> str:
    """A short, honest label -- the numbers stay in the table, this is a reading.

    Judgements are *relative to the best candidate in the same run*: a corpus the
    team already accepts (the course guide) is the calibration point, so an
    absolute cut-off would mark the baseline itself as broken.
    """
    if not row.get("bytes"):
        return "不可达"
    problems = []
    if row["trace_rate"] < 0.95:
        problems.append("回查不足")
    if row["needs_tooling"]:
        problems.append("需额外抽取工具")
    if row["mean_chars"] > 2000:
        problems.append("段落无法切分")
    if row["sections"] <= 1:
        problems.append("无章节结构")
    if row["passages"] < ref["min_passages"]:
        problems.append("规模偏小（单页样本）")
    if row.get("prose_rate", row["trace_rate"]) < 0.9:
        problems.append("近半段落不是散文")
    if row["fact_density"] < 0.8 * ref["max_fact_density"]:
        problems.append("事实密度低于最佳")
    return "；".join(problems) if problems else "可用"


def reference(rows: list[dict]) -> dict:
    return {"max_fact_density": max((r["fact_density"] for r in rows), default=0.0),
            "min_passages": 60}


def to_markdown(rows: list[dict]) -> str:
    ref = reference(rows)
    lines = ["# 候选语料探针结果\n"]
    lines.append("同一套切段参数（`max_chars=700` / `min_chars=140`）与同一套检查，"
                 "对四个候选源各跑一次。每个候选按**最小可交付单位**取样，规模不可直接横比。\n")
    lines.append("| 候选 | 格式 | 字节 | 段数 | 均长 | 章节数 | 可回查率 | 可读散文 | 事实密度 | 版本锚点 | 判断 |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for row in rows:
        anchor = row["revision_string"] or (row["last_modified_header"] or "")[:25] or \
                 (row["etag"] or "")[:25] or "—"
        lines.append(
            f"| `{row['slug']}` | {row['format'].upper()} | {row['bytes']:,} | "
            f"{row['passages']} | {row['mean_chars']} | {row['sections']} | "
            f"{row['trace_rate']:.3f} | {row['prose_rate']:.3f} | "
            f"{row['fact_density']:.3f} | {anchor} | "
            f"{verdict(row, ref)} |")
    lines.append("\n## 逐项说明\n")
    for row in rows:
        lines.append(f"### `{row['slug']}` · {row['url']}\n")
        lines.append(f"- 快照 sha256：`{row['sha256'][:32]}…`（{row['bytes']:,} 字节，"
                     f"抓取于 {row['fetched_at']}）")
        lines.append(f"- 抽取字符：{row['extracted_chars']:,}；块 {row['blocks']} 个；"
                     f"段落 {row['passages']} 段（{row['min_chars']}–{row['max_chars']} 字符）")
        lines.append(f"- 可回查率 {row['trace_rate']:.3f}"
                     + (f"，未定位：{row['trace_missing']}" if row["trace_missing"] else ""))
        lines.append(f"- 可读散文占比 {row['prose_rate']:.3f}"
                     + (f"，垃圾段示例：{row['junk_examples']}" if row["junk_examples"] else ""))
        lines.append(f"- 结构：{row['structure_note']}")
        if row["mean_chars"] > 2000:
            lines.append("- 成本提示：抽出的文本没有句末标点，按句切分失效，"
                         "单段上千字符——正式建库需要重写分段或改抽取工具")
        if row["needs_tooling"]:
            lines.append("- 成本提示：PDF 抽取只到「能估规模」的程度，无标题层级、"
                         "无自然段落，正式建库需要额外抽取工具或手工分段")
        lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", action="append", default=[], help="candidate URL (repeatable)")
    ap.add_argument("--preset", action="store_true", help="use the shortlist in PRESETS")
    ap.add_argument("--name", action="append", default=[], help="slug per --url, in order")
    ap.add_argument("--proxy", default=None, help="http proxy, e.g. http://127.0.0.1:7892")
    ap.add_argument("--use-cache", action="store_true",
                    help="reuse corpus/probe/<slug>/meta.json instead of refetching")
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = ap.parse_args(argv)

    targets = list(PRESETS) if args.preset or not args.url else []
    if args.url:
        targets = list(zip(args.name or [""] * len(args.url), args.url))
    if not targets:
        ap.error("give --url or --preset")

    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    for name, url in targets:
        slug = slugify(name, url)
        directory = out_dir / slug
        cached = directory / "meta.json"
        if args.use_cache and cached.exists():
            row = json.loads(cached.read_text(encoding="utf-8"))
            print(f"[cache] {slug}", file=sys.stderr)
            rows.append(row)
            continue
        try:
            body, meta = fetch(url, args.proxy)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as exc:
            print(f"[skip] {slug}: {exc}", file=sys.stderr)
            rows.append({"name": name, "slug": slug, "url": url, "format": "-",
                         "http_status": 0, "bytes": 0, "sha256": "", "passages": 0,
                         "mean_chars": 0, "min_chars": 0, "max_chars": 0, "sections": 0,
                         "blocks": 0, "extracted_chars": 0, "trace_rate": 0.0,
                         "trace_missing": [], "fact_density": 0.0, "needs_tooling": False,
                         "prose_rate": 0.0, "junk_examples": [],
                         "structure_note": "unreachable", "revision_string": "",
                         "last_modified_header": None, "etag": None,
                         "fetched_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
                         "content_type": ""})
            continue

        row = analyse(name or slug, url, body, meta, slug)
        rows.append(row)

        directory.mkdir(parents=True, exist_ok=True)
        suffix = "pdf" if row["format"] == "pdf" else "html"
        (directory / f"raw.{suffix}").write_bytes(body)
        (directory / "meta.json").write_text(
            json.dumps(row, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        print(f"{slug:<15} {row['format']:<4} {row['bytes']:>9,}B  "
              f"passages={row['passages']:>4}  mean={row['mean_chars']:>5}  "
              f"sections={row['sections']:>4}  trace={row['trace_rate']:.3f}  "
              f"facts={row['fact_density']:.3f}")

    ref = reference(rows)
    print()
    for row in rows:
        print(f"  {row['slug']:<15} {verdict(row, ref)}")

    payload = {"generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
               "params": {"max_chars": MAX_CHARS, "min_chars": MIN_CHARS},
               "candidates": rows}
    (out_dir / "report.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out_dir / "report.md").write_text(to_markdown(rows) + "\n", encoding="utf-8")
    print(f"\n-> {_display(out_dir)}/report.json")
    print(f"-> {_display(out_dir)}/report.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
