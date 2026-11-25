"""Stage 7 -- one interface, three configurations, switchable modules.

    V0  Classic RAG          question -> 1 retriever -> evidence
    V1  + Query Planner      question -> sub-queries -> 1 retriever -> fuse -> evidence
    V2  + Retriever Ensemble question -> sub-queries -> N retrievers -> fuse -> evidence

The three arms differ by exactly one flag each, so the difference between
adjacent arms is attributable to the module that was added.  Switching is done by
name (``--config v1``) or by overriding a field (``--retrievers bm25,char3``),
which is what the ablation runner uses.

Timing note: every stage is measured separately (``stages``) because the project
must report *end-to-end* latency and also show where it went.  Retrieval here is
sub-millisecond, so the reported latency is dominated by whatever generator B
attaches; the per-stage log is what makes that visible instead of rhetorical.
"""

from __future__ import annotations

import time
from dataclasses import replace

from rag.corpus import Corpus, load_corpus
from rag.fusion import Run, merge_evidence
from rag.obs import Timings, Tracer, new_trace_id
from rag.planner import PlannerConfig, get_planner
from rag.retrievers import RetrieverSet
from rag.types import Evidence, PipelineConfig, PipelineResult, SubQuery

PRESETS: dict[str, PipelineConfig] = {
    "v0": PipelineConfig(
        name="v0",
        label="V0 Classic RAG",
        use_planner=False,
        use_ensemble=False,
        retrievers=("bm25",),
        top_k=5,
        per_query_k=5,
        merge="rrf",
    ),
    "v1": PipelineConfig(
        name="v1",
        label="V1 +Query Planner",
        use_planner=True,
        use_ensemble=False,
        retrievers=("bm25",),
        top_k=5,
        per_query_k=5,
    ),
    "v2": PipelineConfig(
        name="v2",
        label="V2 +Retriever Ensemble",
        use_planner=True,
        use_ensemble=True,
        retrievers=("bm25", "char3"),
        retriever_weights=(1.0, 0.6),
        top_k=5,
        per_query_k=5,
    ),
}


def get_config(name: str, **overrides) -> PipelineConfig:
    """Look up a preset and apply explicit overrides (e.g. top_k=3)."""
    try:
        base = PRESETS[name]
    except KeyError:
        raise KeyError(f"unknown config {name!r}; available: {sorted(PRESETS)}") from None
    if "retrievers" in overrides and isinstance(overrides["retrievers"], str):
        overrides["retrievers"] = tuple(
            r.strip() for r in overrides["retrievers"].split(",") if r.strip()
        )
    return replace(base, **overrides) if overrides else base


class Pipeline:
    def __init__(
        self,
        corpus: Corpus | None = None,
        config: PipelineConfig | str = "v0",
        *,
        planner: str = "rule",
        planner_config: PlannerConfig | None = None,
        tracer: Tracer | None = None,
    ):
        self.corpus = corpus or load_corpus()
        self.config = get_config(config) if isinstance(config, str) else config
        self.retrievers = RetrieverSet(self.corpus)
        self.planner_name = planner if self.config.use_planner else "none"
        self.planner = get_planner(self.planner_name, planner_config)
        self.tracer = tracer

    # ------------------------------------------------------------------ #
    def plan(self, question: str) -> list[SubQuery]:
        if not self.config.use_planner:
            return [SubQuery("q0", question.strip(), "general", 1.0)]
        return self.planner.plan(question)

    def _ensure_retriever(self, name: str, timings: Timings | None = None):
        built_before = name in self.retrievers._cache
        retriever = self.retrievers.get(name)
        if not built_before and timings is not None:
            timings.add("index_build", retriever.build_ms, retriever=name)
        return retriever

    def warmup(self) -> list[dict]:
        """Build every index the config needs; returns the build log."""
        for name in self._retriever_names():
            self.retrievers.get(name)
        return list(self.retrievers.build_log)

    def _retriever_names(self) -> tuple[str, ...]:
        if self.config.use_ensemble:
            return self.config.retrievers
        return (self.config.retrievers[0],)

    def _retriever_weights(self) -> tuple[float, ...]:
        names = self._retriever_names()
        configured = self.config.retriever_weights
        if not configured:
            return tuple(1.0 for _ in names)
        if len(configured) != len(self.config.retrievers):
            raise ValueError(
                f"{self.config.name}: retriever_weights has {len(configured)} entries "
                f"for {len(self.config.retrievers)} retrievers"
            )
        if self.config.use_ensemble:
            return tuple(configured)
        return (configured[0],)

    def run(self, question: str, *, log: bool = True) -> PipelineResult:
        trace_id = new_trace_id()
        timings = Timings()
        started = time.perf_counter()

        with timings.measure("plan", planner=self.planner_name):
            subqueries = self.plan(question)

        runs: list[Run] = []
        calls = 0
        docs_scored = 0
        weights = self._retriever_weights()
        for subquery in subqueries:
            for retriever_name, retriever_weight in zip(self._retriever_names(), weights):
                # Build (once) outside the timed region: index construction is a
                # corpus cost, not a per-question cost, and mixing the two would
                # make the first question of every run look slow.
                retriever = self._ensure_retriever(retriever_name, timings)
                with timings.measure("retrieve", subquery=subquery.subquery_id,
                                      retriever=retriever_name):
                    hits = retriever.search(subquery.text, k=self.config.per_query_k)
                    docs_scored += len(self.corpus.passages)
                calls += 1
                runs.append(Run(label=f"{subquery.subquery_id}:{retriever_name}",
                                hits=hits,
                                weight=subquery.weight * retriever_weight,
                                # The global fallback query is a safety net: it
                                # may contribute evidence but never reserves a
                                # planner slot.
                                reserve=subquery.intent != "global"))

        with timings.measure("fuse", fusion=self.config.fusion, runs=len(runs),
                             merge=self.config.merge):
            if len(runs) == 1:
                # A single ranked list needs no fusion: keep the retriever's own
                # score so V0 stays interpretable (BM25 score, not 1/(k+rank)).
                single = runs[0]
                evidence = [
                    Evidence(
                        passage_id=hit.passage_id,
                        text=hit.passage.text,
                        source_url=hit.passage.source_url,
                        section=hit.passage.section,
                        corpus_version=hit.passage.corpus_version,
                        score=round(hit.score, 6),
                        ranks={single.label: hit.rank},
                        from_subquery=single.label.split(":")[0],
                    )
                    for hit in single.hits[: self.config.top_k]
                ]
            else:
                fused = merge_evidence(runs, k=self.config.rrf_k, top_k=self.config.top_k,
                                       strategy=self.config.merge,
                                       per_group=self.config.reserve_per_group)
                evidence = [
                    Evidence(
                        passage_id=item.passage_id,
                        text=item.passage.text,
                        source_url=item.passage.source_url,
                        section=item.passage.section,
                        corpus_version=item.passage.corpus_version,
                        score=round(item.score, 6),
                        ranks=dict(item.ranks),
                        from_subquery=sorted(item.sources)[0].split(":")[0],
                    )
                    for item in fused
                ]

        latency_ms = (time.perf_counter() - started) * 1000.0
        result = PipelineResult(
            question=question,
            config=self.config.name,
            evidence=evidence,
            subqueries=subqueries,
            stages=timings.stages,
            latency_ms=latency_ms,
            retrieval_calls=calls,
            docs_scored=docs_scored,
            corpus_version=self.corpus.version,
            trace_id=trace_id,
        )
        if len(subqueries) > 1:
            result.notes.append(
                f"planner split into {len(subqueries)} sub-queries "
                f"({sum(1 for s in subqueries if s.intent == 'global')} global fallback)"
            )
        if self.config.use_ensemble and len(runs) > len(subqueries):
            result.notes.append(
                f"ensemble fused {len(runs)} ranked lists from "
                f"{len(self._retriever_names())} retrievers"
            )
        if log and self.tracer:
            self.tracer.log(self.log_record(result))
        return result

    # ------------------------------------------------------------------ #
    def log_record(self, result: PipelineResult) -> dict:
        return {
            "trace_id": result.trace_id,
            "config": self.config.name,
            "config_detail": self.config.describe(),
            "corpus_version": result.corpus_version,
            "question": result.question,
            "subqueries": [s.to_dict() for s in result.subqueries],
            "evidence_ids": result.passage_ids,
            "evidence_detail": [
                {"passage_id": e.passage_id, "score": e.score, "ranks": e.ranks}
                for e in result.evidence
            ],
            "retrieval_calls": result.retrieval_calls,
            "docs_scored": result.docs_scored,
            "latency_ms": round(result.latency_ms, 3),
            "stages_ms": {s.stage: round(s.duration_ms, 3) for s in result.stages},
            "notes": result.notes,
        }

    def describe(self) -> dict:
        return {
            "config": self.config.describe(),
            "planner": self.planner_name,
            "corpus": self.corpus.describe(),
            "retrievers": list(self._retriever_names()),
        }
