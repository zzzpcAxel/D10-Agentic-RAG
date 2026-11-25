"""Load a *pinned* corpus version and refuse to run on a drifted one.

``corpus/v1/manifest.json`` records a sha256 for every passage.  Loading verifies
those hashes, so a run can never silently use passages that differ from the ones
the gold answers were written against -- the "版本固定" requirement made
mechanical instead of a promise.

Stdlib only.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, replace
from pathlib import Path

from rag.types import Passage

ROOT = Path(__file__).resolve().parent.parent
CORPUS_ROOT = ROOT / "corpus"
DEFAULT_VERSION_FILE = CORPUS_ROOT / "CURRENT"


class CorpusError(RuntimeError):
    pass


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass
class Corpus:
    version: str
    passages: list[Passage]
    manifest: dict
    by_id: dict[str, Passage]
    root_title: str = ""       # document title shared by every section path

    def __len__(self) -> int:
        return len(self.passages)

    def get(self, passage_id: str) -> Passage:
        try:
            return self.by_id[passage_id]
        except KeyError:
            raise KeyError(f"{passage_id} is not in corpus {self.version}") from None

    def source_url_of(self, passage_id: str) -> str:
        return self.get(passage_id).source_url

    def describe(self) -> dict:
        stats = self.manifest.get("stats", {})
        return {
            "corpus_version": self.version,
            "n_passages": len(self.passages),
            "total_chars": stats.get("total_chars"),
            "sources": [s["url"] for s in self.manifest.get("sources", [])],
            "root_title": self.root_title,
        }


def current_version() -> str:
    if not DEFAULT_VERSION_FILE.exists():
        raise CorpusError(
            f"{DEFAULT_VERSION_FILE} missing -- run `python -B -m scripts.build_corpus`"
        )
    return DEFAULT_VERSION_FILE.read_text(encoding="utf-8").strip()


def version_dir(version: str) -> Path:
    """Map a corpus version to its directory (``csc5051-guide-v1`` -> corpus/v1)."""
    candidate = CORPUS_ROOT / version
    if candidate.is_dir():
        return candidate
    if version.isdigit():
        candidate = CORPUS_ROOT / f"v{version}"
        if candidate.is_dir():
            return candidate
    for path in sorted(CORPUS_ROOT.glob("*/manifest.json")):
        manifest = json.loads(path.read_text(encoding="utf-8"))
        if manifest.get("corpus_version") == version:
            return path.parent
    raise CorpusError(f"no corpus directory for version {version!r} under {CORPUS_ROOT}")


def load_corpus(version: str | None = None, *, verify: bool = True) -> Corpus:
    version = version or current_version()
    directory = version_dir(version)
    manifest_path = directory / "manifest.json"
    passages_path = directory / "passages.jsonl"
    if not manifest_path.exists() or not passages_path.exists():
        raise CorpusError(f"{directory} is not a corpus version (manifest/passages missing)")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("corpus_version") != version:
        raise CorpusError(
            f"directory {directory.name} holds {manifest.get('corpus_version')!r}, "
            f"not {version!r}"
        )

    passages: list[Passage] = []
    hashes: dict[str, str] = {}
    for line in passages_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        raw = json.loads(line)
        if raw.get("corpus_version") != version:
            raise CorpusError(
                f"{raw.get('passage_id')} says corpus_version {raw.get('corpus_version')!r}"
            )
        passage = Passage(
            passage_id=raw["passage_id"],
            text=raw["text"],
            source_url=raw["source_url"],
            section=raw.get("section", ""),
            corpus_version=raw["corpus_version"],
            section_id=raw.get("section_id", ""),
            source_id=raw.get("source_id", ""),
            char_count=raw.get("char_count", len(raw["text"])),
            text_sha256=raw.get("text_sha256", ""),
        )
        if verify:
            if sha256_text(passage.text) != passage.text_sha256:
                raise CorpusError(f"{passage.passage_id}: text does not match its own hash")
            hashes[passage.passage_id] = passage.text_sha256
        passages.append(passage)

    if verify:
        expected = manifest.get("passage_hashes", {})
        if expected and expected != hashes:
            changed = sorted(k for k in set(expected) & set(hashes) if expected[k] != hashes[k])
            raise CorpusError(
                "corpus drifted from manifest "
                f"(changed: {changed[:5]}, added: {sorted(set(hashes) - set(expected))[:5]})"
            )

    by_id = {p.passage_id: p for p in passages}
    if len(by_id) != len(passages):
        raise CorpusError("duplicate passage_id in corpus")

    root = common_root_title(passages)
    if root:
        # Only strip a title that *every* passage shares -- otherwise the first
        # path segment is a real topic and must stay in the index.
        passages = [replace(p, heading_topic=strip_root(p.section, root)) for p in passages]
        by_id = {p.passage_id: p for p in passages}
    return Corpus(version=version, passages=passages, manifest=manifest, by_id=by_id,
                  root_title=root)


def common_root_title(passages: list[Passage]) -> str:
    """The first path segment shared by all passages, or ``""`` if there is none."""
    roots = {p.section.split(" > ", 1)[0] for p in passages if p.section}
    return roots.pop() if len(roots) == 1 else ""


def strip_root(section: str, root: str) -> str:
    prefix = f"{root} > "
    return section[len(prefix):] if section.startswith(prefix) else section
