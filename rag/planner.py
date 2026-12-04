"""Stage 5 -- the Query Planner.

What it does
------------
A complex question asks for several things at once ("when is the poster due and
how long is the pitch?").  Retrieving with the whole question dilutes the query:
the passage that answers the deadline competes with the passage that answers the
length, and a single top-k cut can drop one of them.  The planner splits such a
question into one sub-query per ask, retrieves for each, and merges the evidence.

Why rule-based
--------------
The comparison must isolate *decomposition* from model quality.  A deterministic
splitter (punctuation + conjunctions + intent lexicon) keeps V1 reproducible with
no API key and no prompt drift.  ``LLMPlanner`` is provided as an optional
adapter for the same interface, and is off by default.

The important property for the ablation: **a single-intent question produces
exactly one sub-query**, so V1 and V0 retrieve identically on it.  The planner
can only change an answer when the question really is multi-part.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from rag.text import GLOSSARY, normalize, tokenize
from rag.types import SubQuery

# Question types the splitter can recognise, with the markers that signal them.
INTENT_MARKERS: dict[str, tuple[str, ...]] = {
    "time": ("什么时候", "几点", "什么时间", "截止", "日期", "何时", "deadline",
             "due", "when", "date"),
    "duration": ("几分钟", "多久", "多长时间", "时长", "minutes", "how long", "duration"),
    "count": ("多少", "几个", "几人", "人数", "how many", "how much", "number of", "size"),
    "requirement": ("需要", "要求", "必须", "有哪些", "什么要求", "should", "must",
                    "need", "required", "requirement", "include"),
    "list": ("哪些", "列出", "清单", "list", "which", "what are"),
    "comparison": ("对比", "比较", "区别", "差异", "compare", "difference", "versus", "vs"),
}

CONNECTIVES = ("以及", "并且", "另外", "同时", "还有", "而", "而且",
               " and also ", " as well as ", ", and ", " and ")

MIN_SUBQUERY_CHARS = 4
MAX_SUBQUERIES = 5


@dataclass
class PlannerConfig:
    max_subqueries: int = MAX_SUBQUERIES
    min_chars: int = MIN_SUBQUERY_CHARS
    keep_global_query: bool = True
    global_query_weight: float = 0.5
    split_on_commas: bool = True


def detect_intent(text: str) -> str:
    lowered = normalize(text)
    for intent, markers in INTENT_MARKERS.items():
        if any(marker in lowered for marker in markers):
            return intent
    return "general"


def _has_glossary_term(text: str) -> bool:
    return any(zh in text for zh in GLOSSARY)


def _meaningful_clause(clause: str, intent: str) -> bool:
    """Keep a fragment when it asks something, not just a connective."""
    if len(clause) < MIN_SUBQUERY_CHARS:
        return False
    if intent != "general":
        return True
    # No marker: keep it if it carries content words (a topic, not a hinge).
    return _has_glossary_term(clause) or len(tokenize(clause)) >= 2


def split_clauses(question: str, config: PlannerConfig | None = None) -> list[str]:
    """Split a question into self-contained asks, preserving order."""
    config = config or PlannerConfig()
    text = normalize(question)
    # Sentence punctuation always ends an ask.
    sentences = [s for s in re.split(r"[?？!！]+", text) if s.strip()]
    clauses: list[str] = []
    for sentence in sentences:
        working = sentence
        for connective in CONNECTIVES:
            working = working.replace(connective, "|")
        parts = working.split("|")
        for part in parts:
            if config.split_on_commas:
                for piece in re.split(r"[;；,，]", part):
                    if piece.strip():
                        clauses.append(piece.strip(" .。:："))
            elif part.strip():
                clauses.append(part.strip(" .。:："))

    kept = [(c, detect_intent(c)) for c in clauses]
    kept = [(c, i) for c, i in kept if _meaningful_clause(c, i)]
    # Drop near-duplicates (the same ask with different punctuation).
    unique: list[tuple[str, str]] = []
    for clause, intent in kept:
        tokens = set(tokenize(clause))
        if any(tokens and tokens == set(tokenize(other)) for other, _ in unique):
            continue
        unique.append((clause, intent))
    return [c for c, _ in unique]


class RuleBasedPlanner:
    """Deterministic decomposition.  ``plan`` is the only public method."""

    name = "rule"

    def __init__(self, config: PlannerConfig | None = None):
        self.config = config or PlannerConfig()

    def plan(self, question: str) -> list[SubQuery]:
        clauses = split_clauses(question, self.config)
        if len(clauses) <= 1:
            # Single intent: the planner deliberately returns the question
            # unchanged so V0 and V1 are comparable on simple questions.
            return [SubQuery("q0", question.strip(), detect_intent(question), 1.0)]

        clauses = clauses[: self.config.max_subqueries]
        subqueries = [
            SubQuery(f"s{idx + 1}", clause, detect_intent(clause), 1.0)
            for idx, clause in enumerate(clauses)
        ]
        if self.config.keep_global_query:
            subqueries.append(SubQuery("q_all", question.strip(), "global",
                                       self.config.global_query_weight))
        return subqueries


class NoPlanner:
    """Explicit off-switch: one query, the question as typed."""

    name = "none"

    def plan(self, question: str) -> list[SubQuery]:
        return [SubQuery("q0", question.strip(), detect_intent(question), 1.0)]


class LLMPlanner:
    """Optional adapter: same interface, an LLM does the splitting.

    ``call_llm`` receives a prompt and returns text; it is expected to answer with
    a JSON list of strings.  Kept small on purpose -- the deterministic planner is
    what the ablation uses, this is for the "does a model plan better?" side
    experiment.
    """

    name = "llm"
    PROMPT = (
        "Split the user's question into the smallest independent search queries "
        "needed to answer it. Return a JSON array of strings and nothing else.\n"
        "Question: {question}"
    )

    def __init__(self, call_llm, fallback: RuleBasedPlanner | None = None,
                 max_subqueries: int = 4):
        self.call_llm = call_llm
        self.fallback = fallback or RuleBasedPlanner()
        self.max_subqueries = max_subqueries

    def plan(self, question: str) -> list[SubQuery]:
        import json

        try:
            raw = self.call_llm(self.PROMPT.format(question=question))
            parsed = json.loads(raw)
            queries = [str(q).strip() for q in parsed if str(q).strip()]
        except Exception:  # noqa: BLE001 - a bad plan must not kill the run
            return self.fallback.plan(question)
        if not queries:
            return self.fallback.plan(question)
        queries = queries[: self.max_subqueries]
        if len(queries) == 1:
            return [SubQuery("q0", queries[0], detect_intent(queries[0]), 1.0)]
        return [SubQuery(f"s{i + 1}", q, detect_intent(q), 1.0)
                for i, q in enumerate(queries)]


PLANNERS = {"none": NoPlanner, "rule": RuleBasedPlanner, "llm": LLMPlanner}


def get_planner(name: str = "rule", config: PlannerConfig | None = None, **kwargs):
    if name not in PLANNERS:
        raise KeyError(f"unknown planner {name!r}; available: {sorted(PLANNERS)}")
    if name == "llm":
        return LLMPlanner(**kwargs)
    if name == "none":
        return NoPlanner()
    return RuleBasedPlanner(config)
