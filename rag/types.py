"""Shared data types for the retrieval pipeline.

Everything a pipeline run produces is JSON-serialisable, because the same
records are (a) the hand-off to B's generator, (b) the input to C's scoring, and
(c) the retrieval log used in the report.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field


@dataclass(frozen=True)
class Passage:
    passage_id: str
    text: str
    source_url: str
    section: str
    corpus_version: str
    section_id: str = ""
    source_id: str = ""
    char_count: int = 0
    text_sha256: str = ""
    heading_topic: str = ""      # section path minus the document title

    @property
    def index_text(self) -> str:
        """What the lexical index sees: the heading path gives the passage
        topic words its own sentence may not repeat.

        The document title is *excluded* (``heading_topic``): it is identical for
        every passage, so indexing it injects "final / project / guide" into all
        367 documents.  Those terms then look like universal matches, inflate
        every document's length, and let an unrelated passage that happens to
        share one query verb outrank the passage that actually answers.
        """
        heading = self.heading_topic or self.section
        return f"{heading} {self.text}" if heading else self.text

    def to_evidence(self, score: float, **extra) -> "Evidence":
        return Evidence(
            passage_id=self.passage_id,
            text=self.text,
            source_url=self.source_url,
            section=self.section,
            corpus_version=self.corpus_version,
            score=round(score, 6),
            **extra,
        )


@dataclass
class Evidence:
    """One retrieved passage, in the shape B needs (project plan section 3)."""

    passage_id: str
    text: str
    source_url: str
    section: str
    corpus_version: str
    score: float = 0.0
    ranks: dict = field(default_factory=dict)      # {"bm25": 1, "char3": 3}
    from_subquery: str = ""                        # which sub-query found it

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Hit:
    """Raw retriever output before fusion."""

    passage: Passage
    score: float
    rank: int = 0
    retriever: str = ""

    @property
    def passage_id(self) -> str:
        return self.passage.passage_id


@dataclass
class SubQuery:
    """One retrieval query produced by the planner."""

    subquery_id: str
    text: str
    intent: str = "general"
    weight: float = 1.0

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class StageLog:
    stage: str
    started: float
    duration_ms: float
    detail: dict = field(default_factory=dict)


@dataclass
class PipelineResult:
    question: str
    config: str
    evidence: list[Evidence]
    subqueries: list[SubQuery] = field(default_factory=list)
    stages: list[StageLog] = field(default_factory=list)
    latency_ms: float = 0.0
    retrieval_calls: int = 0
    docs_scored: int = 0
    corpus_version: str = ""
    trace_id: str = ""
    notes: list[str] = field(default_factory=list)

    @property
    def passage_ids(self) -> list[str]:
        return [e.passage_id for e in self.evidence]

    def evidence_for_handoff(self) -> list[dict]:
        """Exactly the fields the project plan promises to B."""
        return [
            {
                "passage_id": e.passage_id,
                "text": e.text,
                "source_url": e.source_url,
                "corpus_version": e.corpus_version,
                "section": e.section,
                "score": e.score,
            }
            for e in self.evidence
        ]

    def to_dict(self) -> dict:
        return {
            "trace_id": self.trace_id,
            "question": self.question,
            "config": self.config,
            "corpus_version": self.corpus_version,
            "subqueries": [s.to_dict() for s in self.subqueries],
            "evidence": [e.to_dict() for e in self.evidence],
            "latency_ms": round(self.latency_ms, 3),
            "retrieval_calls": self.retrieval_calls,
            "docs_scored": self.docs_scored,
            "stages": [
                {"stage": s.stage, "duration_ms": round(s.duration_ms, 3), **s.detail}
                for s in self.stages
            ],
            "notes": self.notes,
        }

    def to_json(self, indent: int | None = 2) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=indent)


@dataclass(frozen=True)
class PipelineConfig:
    """A named ablation arm.  One flag per module, so arms differ one at a time."""

    name: str
    label: str
    use_planner: bool = False
    use_ensemble: bool = False
    retrievers: tuple[str, ...] = ("bm25",)
    top_k: int = 5
    per_query_k: int = 5
    fusion: str = "rrf"
    merge: str = "coverage"              # how sub-query result lists are merged
    reserve_per_group: int = 1           # slots a sub-query may claim in coverage merge
    retriever_weights: tuple[float, ...] = ()   # per retriever, default 1.0
    rrf_k: int = 60
    keep_global_query: bool = True
    global_query_weight: float = 0.5

    def __post_init__(self):
        if self.top_k < 1 or self.per_query_k < 1:
            raise ValueError("top_k and per_query_k must be positive")

    def describe(self) -> dict:
        return {
            "name": self.name,
            "label": self.label,
            "use_planner": self.use_planner,
            "use_ensemble": self.use_ensemble,
            "retrievers": list(self.retrievers),
            "top_k": self.top_k,
            "per_query_k": self.per_query_k,
            "fusion": self.fusion,
            "merge": self.merge,
            "reserve_per_group": self.reserve_per_group,
            "retriever_weights": list(self.retriever_weights),
            "keep_global_query": self.keep_global_query,
        }
