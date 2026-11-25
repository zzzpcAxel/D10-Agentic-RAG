"""Stage 7 -- observability: per-run retrieval logs and stage timings.

Two requirements from the brief ("支持组件开关、统一接口、检索日志、耗时记录") are
cheap to get right and expensive to retrofit, so they live here:

* every run is one JSON line in a log file (``logs/retrieval-*.jsonl``), with the
  config, the sub-queries, the per-stage milliseconds and the evidence IDs --
  enough to explain a number in the report without re-running anything;
* ``Timings`` is a tiny context-manager accumulator, so adding a stage does not
  mean threading timestamps through function signatures.

Stdlib only.
"""

from __future__ import annotations

import json
import time
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

from rag.types import StageLog


def new_trace_id() -> str:
    return uuid.uuid4().hex[:12]


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


class Timings:
    """Accumulate per-stage durations for one run."""

    def __init__(self) -> None:
        self.stages: list[StageLog] = []

    @contextmanager
    def measure(self, stage: str, **detail):
        started = time.perf_counter()
        record = StageLog(stage=stage, started=started, duration_ms=0.0, detail=dict(detail))
        try:
            yield record
        finally:
            record.duration_ms = (time.perf_counter() - started) * 1000.0
            self.stages.append(record)

    def add(self, stage: str, duration_ms: float, **detail) -> None:
        self.stages.append(StageLog(stage=stage, started=time.perf_counter(),
                                    duration_ms=duration_ms, detail=dict(detail)))

    def total_ms(self) -> float:
        return sum(s.duration_ms for s in self.stages)

    def summary(self) -> dict[str, float]:
        out: dict[str, float] = {}
        for stage in self.stages:
            out[stage.stage] = round(out.get(stage.stage, 0.0) + stage.duration_ms, 3)
        return out


class Tracer:
    """Append JSONL records.  ``path=None`` makes it a no-op."""

    def __init__(self, path: Path | str | None = None, *, echo: bool = False):
        self.path = Path(path) if path else None
        self.echo = echo
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)

    def log(self, record: dict) -> None:
        line = json.dumps({"logged_at": utc_now(), **record}, ensure_ascii=False)
        if self.path:
            with self.path.open("a", encoding="utf-8") as fh:
                fh.write(line + "\n")
        if self.echo:
            print(line)

    @staticmethod
    def default_path(prefix: str = "retrieval") -> Path:
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        return Path(__file__).resolve().parent.parent / "logs" / f"{prefix}-{stamp}.jsonl"


def summarize_config(config) -> dict:
    describe = getattr(config, "describe", None)
    return describe() if callable(describe) else {}
