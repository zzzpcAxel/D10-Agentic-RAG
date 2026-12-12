"""Provenance and stage checks shared by batch generation and offline scoring."""

import hashlib
import json
import math
from dataclasses import asdict

from rag.generation import REPAIR_PROMPT, REVIEW_PROMPT, SYSTEM_PROMPT, answer_fields, validate_answer
from rag.pipeline import PRESETS
from rag.planner import PlannerConfig, RuleBasedPlanner

RETRIEVAL_CONFIGS = {name: name for name in PRESETS} | {"v3": "v2", "v4": "v2"}


def digest(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def model_stages(config):
    stages = ["draft"]
    if config in ("v3", "v4"):
        stages.append("review")
    if config == "v4":
        stages.append("citation_repair")
    return stages


def provenance(version, question, config, provider, model, settings):
    prompts = {"draft": SYSTEM_PROMPT, "review": REVIEW_PROMPT, "citation_repair": REPAIR_PROMPT}
    spec = {
        "config": config,
        "retrieval": asdict(PRESETS[RETRIEVAL_CONFIGS[config]]),
        "planner": asdict(PlannerConfig()) if config != "v0" else None,
        "prompts": [prompts[name] for name in model_stages(config)],
        "provider": provider, "model": model, "settings": settings,
    }
    return {
        "question_set_version": version,
        "question_hash": digest(question),
        "config_hash": digest(spec),
    }


def valid_time(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


def validate_record(row, passage_ids, question):
    """Check the trace before treating a record as completed or reusable."""
    label = f"{row['question_id']}/{row['config']}"
    ids = row["retrieved_ids"]
    if not isinstance(ids, list) or len(set(ids)) != len(ids) or not set(ids) <= passage_ids:
        raise ValueError(f"{label}: duplicate or unknown retrieved IDs")
    preset = PRESETS[RETRIEVAL_CONFIGS[row["config"]]]
    query_count = len(RuleBasedPlanner().plan(question)) if preset.use_planner else 1
    expected_calls = query_count * len(preset.retrievers)
    if len(ids) > preset.top_k or row["retrieval_calls"] != expected_calls:
        raise ValueError(f"{label}: inconsistent evidence budget or retrieval count")
    if not valid_time(row["latency_ms"]):
        raise ValueError(f"{label}: invalid latency")
    stages = row["stages"]
    expected = ["retrieval", *model_stages(row["config"])]
    if row["status"] == "error":
        expected = expected[:len(stages)]
        if len(stages) < 2 or row["error"]["stage"] != expected[-1]:
            raise ValueError(f"{label}: inconsistent failed stage")
    elif row["status"] != "ok":
        raise ValueError(f"{label}: invalid status")
    if [s["stage"] for s in stages] != expected or row["model_calls"] != len(expected) - 1:
        raise ValueError(f"{label}: stage sequence or call count differs from config")
    for index, stage in enumerate(stages):
        status = row["status"] if index == len(stages) - 1 else "ok"
        if stage["status"] != status or not valid_time(stage["duration_ms"]):
            raise ValueError(f"{label}: invalid stage status or time")
        if index and status == "ok" and stage["model"] != row["model"]:
            raise ValueError(f"{label}: model differs between stages")
    if row["status"] == "error":
        return
    if not isinstance(row["model"], str) or not row["model"].strip():
        raise ValueError(f"{label}: missing model")
    has_review = row["review"] is not None
    has_repair = row["repair"] is not None
    if has_review != ("review" in expected) or has_repair != ("citation_repair" in expected):
        raise ValueError(f"{label}: unexpected review or repair trace")
    prediction = validate_answer(row["draft"])
    if has_review and row["review"]["revision"] is not None:
        prediction = validate_answer(row["review"]["revision"])
    if has_repair:
        if row["repair"]["original_citations"] != prediction["citations"]:
            raise ValueError(f"{label}: inconsistent pre-repair citations")
        prediction = {**prediction, "citations": row["repair"]["citations"]}
    if validate_answer(row) != prediction or answer_fields(row) != prediction:
        raise ValueError(f"{label}: final answer differs from stage outputs")
