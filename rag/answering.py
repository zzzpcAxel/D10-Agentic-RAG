"""Run the configured retrieval and generation stages for one question."""

from __future__ import annotations

from time import perf_counter

from rag.generation import (
    API_PROVIDER, MODEL, MODEL_SETTINGS, TOKEN_FIELDS, GenerationError, generate_answer, repair_citations, review_draft,
)
from rag.obs import Timings
from rag.pipeline import PRESETS, Pipeline

RETRIEVAL_CONFIGS = {name: name for name in PRESETS} | {"v3": "v2", "v4": "v2"}


def answer_question(pipeline: Pipeline, question: str, *, question_id: str,
                    config: str, api_key: str) -> dict:
    if pipeline.config.name != RETRIEVAL_CONFIGS[config]:
        raise ValueError(f"{config} needs retrieval preset {RETRIEVAL_CONFIGS[config]}")

    timings = Timings()
    started = perf_counter()
    with timings.measure("retrieval"):
        result = pipeline.run(question)

    draft = review = repair = error = None
    prediction = {"answer": "", "citations": [], "abstained": False}
    stage_name = "draft"
    draft_model = MODEL
    try:
        with timings.measure(stage_name, model=MODEL, usage=None) as stage:
            draft, metadata = generate_answer(question, result.evidence, api_key=api_key)
            stage.detail.update(metadata)
            draft_model = metadata["model"]
        prediction = draft
        if config in ("v3", "v4"):
            stage_name = "review"
            with timings.measure(stage_name, model=MODEL, usage=None) as stage:
                review, metadata = review_draft(question, result.evidence, draft, api_key=api_key)
                stage.detail.update(metadata)
            prediction = review["revision"] or draft
        if config == "v4":
            stage_name = "citation_repair"
            with timings.measure(stage_name, model=MODEL, usage=None) as stage:
                repaired, metadata = repair_citations(question, result.evidence, prediction, api_key=api_key)
                stage.detail.update(metadata)
            repair = {"original_citations": prediction["citations"], **repaired}
            prediction = {**prediction, "citations": repaired["citations"]}
    except GenerationError as failure:
        error = {"stage": stage_name, "message": str(failure)}
        prediction = {"answer": "", "citations": [], "abstained": False}

    model_stages = timings.stages[1:]
    per_call_usage = [stage.detail["usage"] or {} for stage in model_stages]
    usage = {
        key: sum(call[key] for call in per_call_usage) if all(key in call for call in per_call_usage) else None
        for key in TOKEN_FIELDS
    }
    retrieved_ids = result.passage_ids
    return {
        "question_id": question_id,
        "corpus_version": result.corpus_version,
        "config": config,
        **prediction,
        "invalid_citation_ids": sorted(
            {item["passage_id"] for item in prediction["citations"]} - set(retrieved_ids)
        ),
        "api_provider": API_PROVIDER,
        "requested_model": MODEL,
        "model": draft_model,
        "model_settings": MODEL_SETTINGS,
        "trace_id": result.trace_id,
        "retrieved_ids": retrieved_ids,
        "retrieval_calls": result.retrieval_calls,
        "latency_ms": round((perf_counter() - started) * 1000, 3),
        "status": "error" if error else "ok",
        "error": error,
        "model_calls": len(model_stages),
        "usage": usage,
        "stages": [
            {"stage": s.stage, "duration_ms": round(s.duration_ms, 3),
             "status": "error" if error and s.stage == error["stage"] else "ok", **s.detail}
            for s in timings.stages
        ],
        "draft": draft,
        "review": review,
        "repair": repair,
    }
