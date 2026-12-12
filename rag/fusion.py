"""Fusion: turn several ranked lists into one evidence list.

Reciprocal rank fusion (RRF) is used because it needs no score calibration: BM25
scores and cosine similarities live on different scales, and normalising them
would need per-corpus statistics we do not want to tune per experiment.

    fused(d) = sum over lists L of  w_L / (k + rank_L(d))

``k`` (default 60) flattens the curve so the top few positions do not dominate;
``w_L`` lets the planner down-weight a fallback query without special-casing it.

The same function serves both ensembles in the project:

* stage 5 (planner)   -- fuse the *sub-query* result lists;
* stage 6 (ensemble)  -- fuse the *retriever* result lists, per sub-query and
  then across sub-queries.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from rag.types import Hit, Passage

DEFAULT_RRF_K = 60


@dataclass
class FusedItem:
    passage: Passage
    score: float = 0.0
    ranks: dict[str, int] = field(default_factory=dict)   # source label -> 1-based rank
    sources: list[str] = field(default_factory=list)      # labels that returned it

    @property
    def passage_id(self) -> str:
        return self.passage.passage_id

    @property
    def hit_count(self) -> int:
        """How many ranked lists independently put this passage in the top-k."""
        return len(self.sources)


@dataclass
class Run:
    """One ranked list entering the fusion, with a label and a weight."""

    label: str
    hits: list[Hit]
    weight: float = 1.0
    reserve: bool = True      # may claim a guaranteed slot (see coverage_fuse)


def rrf_fuse(runs: list[Run], *, k: int = DEFAULT_RRF_K, top_k: int | None = None) -> list[FusedItem]:
    if k < 1:
        raise ValueError("rrf k must be >= 1")
    fused: dict[str, FusedItem] = {}
    for run in runs:
        if run.weight <= 0:
            continue
        for position, hit in enumerate(run.hits, start=1):
            item = fused.get(hit.passage_id)
            if item is None:
                item = FusedItem(passage=hit.passage)
                fused[hit.passage_id] = item
            item.score += run.weight / (k + position)
            # Keep the best (lowest) rank if a label repeats (e.g. same retriever
            # called twice with different text).
            previous = item.ranks.get(run.label)
            item.ranks[run.label] = position if previous is None else min(previous, position)
            if run.label not in item.sources:
                item.sources.append(run.label)

    items = sorted(fused.values(), key=lambda it: (-it.score, it.passage_id))
    return items[:top_k] if top_k is not None else items


def coverage_fuse(
    runs: list[Run],
    *,
    k: int = DEFAULT_RRF_K,
    top_k: int | None = None,
    per_group: int = 1,
) -> list[FusedItem]:
    """RRF, but every sub-query keeps one guaranteed slot.

    Pure RRF rewards consensus, which is the right thing for the *ensemble*
    (two retrievers agreeing) and the wrong thing for the *planner*: a passage
    that is the single best answer to "when is the report due" appears in one
    list only, so consensus can push it out of the top-k behind passages that
    every sub-query half-matches.  The planner's contract is coverage, so one
    result per sub-query group is reserved; the rest is filled by fused score.

    A ``run.reserve=False`` group (the global fallback query) cannot reserve a
    slot -- it is a safety net, not an ask.

    ``per_group`` decides how many slots a sub-query may claim.  One is enough
    when each sub-query has one answer; a multi-aspect question ("what must the
    report contain *and* where does the code go") needs the second-best passage
    of its first half, which the fused score alone will not surface.
    """
    fused = rrf_fuse(runs, k=k)
    by_id = {item.passage_id: item for item in fused}

    groups: dict[str, list[Run]] = {}
    for run in runs:
        if run.weight <= 0 or not run.reserve:
            continue
        groups.setdefault(run.label.split(":")[0], []).append(run)

    reserved: list[FusedItem] = []
    seen: set[str] = set()
    for group_runs in groups.values():
        best = rrf_fuse(group_runs, k=k)
        claimed = 0
        for candidate in best:
            if claimed >= per_group:
                break
            if candidate.passage_id in seen:
                continue
            seen.add(candidate.passage_id)
            reserved.append(candidate)
            claimed += 1

    # Order reserved slots by their global fused score: a sub-query's best
    # passage that also matches the other sub-queries should come first.
    reserved.sort(key=lambda item: (-item.score, item.passage_id))
    rest = [item for item in fused if item.passage_id not in seen]
    merged = reserved + rest
    return merged[:top_k] if top_k is not None else merged


def merge_evidence(
    runs: list[Run],
    *,
    top_k: int,
    k: int = DEFAULT_RRF_K,
    strategy: str = "coverage",
    min_hits: int = 1,
    per_group: int = 1,
) -> list[FusedItem]:
    if strategy == "rrf":
        return rrf_fuse(runs, k=k, top_k=top_k)
    if strategy == "coverage":
        return coverage_fuse(runs, k=k, top_k=top_k, per_group=per_group)
    raise ValueError(f"unknown merge strategy {strategy!r}; use 'rrf' or 'coverage'")
