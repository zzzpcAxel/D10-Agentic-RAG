"""Stage 3b -- HTML -> cleaned blocks -> numbered passages.

Why a tiny DOM instead of a streaming ``HTMLParser``: the guide page mixes
block-level prose (``<p>``, ``<li>``, ``<td>``) with prose held in untagged
``<div>`` wrappers (the "Compare / Measure / Deliver" cells of every brief, the
"Start from:" link rows).  A streaming parser cannot tell "this div is a real
container, keep walking" from "this div is a leaf that holds a sentence, emit
it", so text silently disappears.  Building a small tree in memory lets both
rules be explicit and testable.

Cleaning rules (structural, not regex over the whole page):

* skip ``script``/``style``/``nav``/``button``/... and elements whose class marks
  page chrome (``topbar``, ``cd`` countdown, ``crumb`` ...);
* a ``section`` sets the anchor used for ``source_url``;
* headings maintain the section path, stored in every passage as ``section`` and
  indexed together with the text;
* one passage is a contiguous span of one section and never splits a sentence
  (unless a single source paragraph exceeds ``max_chars``).

Stdlib only.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass, field
from html.parser import HTMLParser

# --------------------------------------------------------------------------- #
# text cleaning
# --------------------------------------------------------------------------- #

_ZERO_WIDTH = dict.fromkeys(map(ord, "\u200b\u200c\u200d\ufeff\u00ad"), None)


def clean_text(text: str) -> str:
    """Collapse whitespace and drop invisible junk, keeping readable prose."""
    text = unicodedata.normalize("NFKC", text)
    text = text.translate(_ZERO_WIDTH)
    text = text.replace("\u00a0", " ")
    text = re.sub(r"\s+", " ", text)
    # A space before punctuation is an artefact of inline-tag stripping.
    text = re.sub(r"\s+([,.;:!?%)\]])", r"\1", text)
    text = re.sub(r"([(\[])\s+", r"\1", text)
    # "1The question" / "D10An agentic": section number and title are separate
    # inline spans in the source, so no whitespace survives between them.
    text = re.sub(r"^(D?\d+)(?=[A-Za-z\u4e00-\u9fff])", r"\1 ", text)
    return text.strip()


def text_sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------- #
# DOM
# --------------------------------------------------------------------------- #

SKIP_TAGS = {
    "script", "style", "noscript", "svg", "nav", "button", "form", "select",
    "input", "textarea", "iframe", "head", "template", "title",
}
VOID_TAGS = {
    "br", "img", "input", "hr", "meta", "link", "source", "track", "wbr",
    "area", "base", "col", "embed", "param",
}
SKIP_CLASS_TOKENS = {"topbar", "searchbtn", "langbtn", "foldbtn", "cd", "toc", "crumb",
                     "tag", "meta", "btn", "badge-row"}
HEADING_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
LEAF_TAGS = {"p", "li", "dd", "dt", "blockquote", "pre", "summary", "figcaption"}



@dataclass
class Node:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)
    parent: "Node | None" = None

    @property
    def classes(self) -> set[str]:
        return set((self.attrs.get("class") or "").split())

    def elements(self) -> list["Node"]:
        return [c for c in self.children if isinstance(c, Node)]

    def has_block_descendant(self) -> bool:
        for child in self.elements():
            if child.tag in LEAF_TAGS or child.tag in HEADING_TAGS or child.tag in {"tr", "table"}:
                return True
            if child.has_block_descendant():
                return True
        return False


class _TreeBuilder(HTMLParser):
    """Minimal, forgiving DOM builder (the source HTML is well nested)."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Node("#root")
        self._stack: list[Node] = [self.root]

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        node = Node(tag, {k.lower(): (v or "") for k, v in attrs}, parent=self._stack[-1])
        self._stack[-1].children.append(node)
        if tag not in VOID_TAGS:
            self._stack.append(node)

    def handle_startendtag(self, tag, attrs):
        tag = tag.lower()
        self._stack[-1].children.append(
            Node(tag, {k.lower(): (v or "") for k, v in attrs}, parent=self._stack[-1])
        )

    def handle_endtag(self, tag):
        tag = tag.lower()
        for idx in range(len(self._stack) - 1, 0, -1):
            if self._stack[idx].tag == tag:
                del self._stack[idx:]
                return

    def handle_data(self, data):
        if data:
            self._stack[-1].children.append(data)


def parse_dom(html: str) -> Node:
    builder = _TreeBuilder()
    builder.feed(html)
    builder.close()
    return builder.root


# --------------------------------------------------------------------------- #
# DOM -> blocks
# --------------------------------------------------------------------------- #

@dataclass
class Block:
    kind: str            # para | item | row | quote | code
    text: str
    section_id: str = ""
    section_title: str = ""

    def as_dict(self) -> dict:
        return {"kind": self.kind, "text": self.text,
                "section_id": self.section_id, "section_title": self.section_title}


def node_text(node: Node) -> str:
    """Flatten an element's inline content into one cleaned string."""
    parts: list[str] = []
    for child in node.children:
        if isinstance(child, str):
            parts.append(child)
            continue
        if child.tag in SKIP_TAGS or (child.classes & SKIP_CLASS_TOKENS):
            continue
        if child.tag == "br":
            parts.append(" ")
            continue
        if child.tag == "code":
            parts.append(f"`{node_text(child)}`")
            continue
        parts.append(node_text(child))
    # Inline fragments come from different elements; a space between them is
    # right for "D10" + "An agentic ..." and is cleaned up again by
    # ``clean_text`` where prose does not want one ("word </b>," -> "word,").
    return clean_text(" ".join(x for x in (clean_text(p) for p in parts) if x))


class _Walker:
    def __init__(self) -> None:
        self.blocks: list[Block] = []
        self._headings: list[tuple[int, str]] = []
        self._section_id = ""

    def _path(self) -> str:
        return " > ".join(t for _, t in self._headings)

    def _emit(self, kind: str, text: str) -> None:
        text = clean_text(text)
        if text:
            self.blocks.append(Block(kind, text, self._section_id, self._path()))

    def walk(self, node: Node) -> None:
        tag = node.tag
        if tag in SKIP_TAGS or (node.classes & SKIP_CLASS_TOKENS):
            return
        if tag == "section":
            prev = self._section_id
            self._section_id = node.attrs.get("id", "")
            self._children(node)
            self._section_id = prev
            return
        if tag in HEADING_TAGS:
            level = int(tag[1])
            text = node_text(node)
            if text:
                self._headings = [h for h in self._headings if h[0] < level]
                self._headings.append((level, text))
            return
        if tag == "tr":
            cells = [node_text(c) for c in node.elements() if c.tag in {"td", "th"}]
            cells = [c for c in cells if c]
            if cells:
                self._emit("row", " | ".join(cells))
            return
        if tag == "hr":
            return
        if tag in LEAF_TAGS:
            self._emit("item" if tag == "li" else "para", node_text(node))
            return
        if node.has_block_descendant():
            # A real container (html, body, div, table, details, ul, ...): keep
            # walking so each block below keeps its own heading context.
            self._children(node)
            return
        # A leaf wrapper holding a sentence: "Compare ...", "Start from: ...",
        # the date strip, a badge row, an inline <a>/<b>/<span>.
        self._emit("para", node_text(node))

    def _children(self, node: Node) -> None:
        for child in node.elements():
            self.walk(child)


def parse_html(html: str) -> list[Block]:
    walker = _Walker()
    walker.walk(parse_dom(html))
    return walker.blocks


# --------------------------------------------------------------------------- #
# blocks -> passages
# --------------------------------------------------------------------------- #

_CJK_SENT_SPLIT = re.compile(r"(?<=[。！？；])")
_SENT_SPLIT = re.compile(r"(?<=[.!?;])\s+(?=[A-Z(\"'])")


def split_sentences(text: str) -> list[str]:
    parts: list[str] = []
    for chunk in _CJK_SENT_SPLIT.split(text):
        parts.extend(p.strip() for p in _SENT_SPLIT.split(chunk) if p and p.strip())
    return parts or [text]


def _hard_split(text: str, max_chars: int) -> list[str]:
    """Split an over-long block on sentence boundaries (never mid-sentence)."""
    out: list[str] = []
    cur = ""
    for sent in split_sentences(text):
        if cur and len(cur) + 1 + len(sent) > max_chars:
            out.append(cur)
            cur = sent
        else:
            cur = f"{cur} {sent}".strip()
    if cur:
        out.append(cur)
    return out


def _pack(blocks: list[Block], max_chars: int, min_chars: int) -> list[list[Block]]:
    """Greedy pack into groups of <= max_chars; absorb short tails backwards."""
    pieces: list[list[Block]] = []
    buf: list[Block] = []
    size = 0
    for b in blocks:
        if len(b.text) > max_chars:
            if buf:
                pieces.append(buf)
                buf, size = [], 0
            for chunk in _hard_split(b.text, max_chars):
                pieces.append([Block(b.kind, chunk, b.section_id, b.section_title)])
            continue
        if buf and size + len(b.text) > max_chars:
            pieces.append(buf)
            buf, size = [], 0
        buf.append(b)
        size += len(b.text)
    if buf:
        pieces.append(buf)

    merged: list[list[Block]] = []
    for piece in pieces:
        if merged and sum(len(x.text) for x in piece) < min_chars:
            prev = merged[-1]
            if sum(len(x.text) for x in prev + piece) <= int(max_chars * 1.4):
                merged[-1] = prev + piece
                continue
        merged.append(piece)
    return merged


def blocks_to_passages(
    blocks: list[Block],
    *,
    source_id: str,
    source_url: str,
    corpus_version: str,
    max_chars: int = 700,
    min_chars: int = 140,
) -> list[dict]:
    """Group consecutive blocks of one section into passages of ~max_chars."""
    by_section: list[tuple[tuple[str, str], list[Block]]] = []
    for block in blocks:
        key = (block.section_id, block.section_title)
        if by_section and by_section[-1][0] == key:
            by_section[-1][1].append(block)
        else:
            by_section.append((key, [block]))

    passages: list[dict] = []
    index = 0
    for (section_id, section_title), group in by_section:
        for piece in _pack(group, max_chars, min_chars):
            text = " ".join(b.text for b in piece).strip()
            if not text:
                continue
            index += 1
            passages.append({
                "passage_id": f"P{index:03d}",
                "text": text,
                "source_id": source_id,
                "source_url": f"{source_url}#{section_id}" if section_id else source_url,
                "section": section_title,
                "section_id": section_id,
                "corpus_version": corpus_version,
                "char_count": len(text),
                "n_blocks": len(piece),
                "text_sha256": text_sha256(text),
            })
    return passages
