#!/usr/bin/env python3
"""Stage 8 -- run the retrieval ablation and write the numbers down.

For every configuration (V0 / V1 / V2) and every dev question it records the
retrieved evidence, the rank of each gold passage, latency, and how many
retrieval calls it took; then it aggregates:

* **recall@k**  -- share of the question's required passages found in the top-k
* **hit@k**     -- the question's evidence was *complete* (all required passages)
* **MRR@k**     -- 1 / rank of the first required passage (0 if none)
* **nDCG@k**    -- binary-gain ranking quality, so position inside top-k counts
* **latency**   -- mean / p50 / p95 of the measured end-to-end retrieval time
* **calls**     -- retrieval calls per question (the latency *budget* proxy)

Outputs (both are meant to be pasted into the report):
``eval/results/<stamp>.json``  every per-question record
``eval/results/<stamp>.md``    the tables

Usage::

    python -B -m scripts.run_experiments
    python -B -m scripts.run_experiments --configs v0,v1,v2 --top-k 5
    python -B -m scripts.run_experiments --questions eval/dev_questions.json --repeat 3
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from datetime import datetime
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


from rag.corpus import load_corpus  # noqa: E402
from rag.obs import Tracer  # noqa: E402
from rag.pipeline import Pipeline, get_config  # noqa: E402

DEFAULT_QUESTIONS = ROOT / "eval" / "dev_questions.json"
RESULTS_DIR = ROOT / "eval" / "results"


# --------------------------------------------------------------------------- #
# metrics
# --------------------------------------------------------------------------- #

def recall_at_k(ranked: list[str], relevant: list[str], k: int) -> float:
    if not relevant:
        return float("nan")
    found = sum(1 for pid in relevant if pid in ranked[:k])
    return found / len(relevant)


def hit_at_k(ranked: list[str], relevant: list[str], k: int) -> float:
    if not relevant:
        return float("nan")
    return 1.0 if all(pid in ranked[:k] for pid in relevant) else 0.0


def mrr_at_k(ranked: list[str], relevant: list[str], k: int) -> float:
    if not relevant:
        return float("nan")
    for position, pid in enumerate(ranked[:k], start=1):
        if pid in relevant:
            return 1.0 / position
    return 0.0


def ndcg_at_k(ranked: list[str], relevant: list[str], k: int) -> float:
    if not relevant:
        return float("nan")
    dcg = sum(1.0 / math.log2(position + 1)
              for position, pid in enumerate(ranked[:k], start=1) if pid in relevant)
    ideal = sum(1.0 / math.log2(position + 1)
                for position in range(1, min(len(relevant), k) + 1))
    return dcg / ideal if ideal else 0.0


def nanmean(values: list[float]) -> float:
    clean = [v for v in values if v == v]  # drop NaN
    return statistics.fmean(clean) if clean else float("nan")


def percentile(values: list[float], q: float) -> float:
    if not values:
        return float("nan")
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    pos = (len(ordered) - 1) * q
    low = math.floor(pos)
    high = math.ceil(pos)
    if low == high:
        return ordered[int(pos)]
    return ordered[low] * (high - pos) + ordered[high] * (pos - low)


# --------------------------------------------------------------------------- #
# experiment
# --------------------------------------------------------------------------- #

def load_questions(path: Path, *, corpus_version: str) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    question_version = data.get("corpus_version")
    if question_version != corpus_version:
        raise ValueError(
            f"{_display(path)} must declare corpus_version {corpus_version!r}; "
            f"found {question_version!r}"
        )
    return data


def run_config(config_name: str, questions: list[dict], corpus, *, top_k: int,
               repeat: int, tracer: Tracer) -> dict:
    config = get_config(config_name, top_k=top_k, per_query_k=top_k)
    pipeline = Pipeline(corpus, config, tracer=tracer)
    return evaluate_pipeline(pipeline, questions, repeat=repeat)


def evaluate_pipeline(pipeline: Pipeline, questions: list[dict], *, repeat: int) -> dict:
    """Measure an existing retrieval pipeline, including experimental configurations."""
    config = pipeline.config
    top_k = config.top_k
    pipeline.warmup()  # index build is a corpus cost, not a per-question cost

    records = []
    for item in questions:
        latencies = []
        result = None
        for _ in range(repeat):
            result = pipeline.run(item["question"])
            latencies.append(result.latency_ms)
        ranked = result.passage_ids
        relevant = item.get("support_ids", [])
        records.append({
            "question_id": item["question_id"],
            "question": item["question"],
            "lang": item.get("lang", "en"),
            "kind": item.get("kind", "single"),
            "answerable": item.get("answerable", True),
            "relevant": relevant,
            "retrieved": ranked,
            "subqueries": [{"id": s.subquery_id, "text": s.text, "intent": s.intent,
                            "weight": s.weight} for s in result.subqueries],
            "recall": recall_at_k(ranked, relevant, top_k),
            "hit": hit_at_k(ranked, relevant, top_k),
            "mrr": mrr_at_k(ranked, relevant, top_k),
            "ndcg": ndcg_at_k(ranked, relevant, top_k),
            "latency_ms": statistics.fmean(latencies),
            "latency_p95_ms": percentile(latencies, 0.95),
            "calls": result.retrieval_calls,
            "docs_scored": result.docs_scored,
        })

    answerable = [r for r in records if r["answerable"]]
    latencies = [r["latency_ms"] for r in records]
    return {
        "config": config.name,
        "label": config.label,
        "config_detail": config.describe(),
        "n_questions": len(records),
        "n_answerable": len(answerable),
        "recall@k": nanmean([r["recall"] for r in answerable]),
        "hit@k": nanmean([r["hit"] for r in answerable]),
        "mrr@k": nanmean([r["mrr"] for r in answerable]),
        "ndcg@k": nanmean([r["ndcg"] for r in answerable]),
        "latency_mean_ms": statistics.fmean(latencies) if latencies else float("nan"),
        "latency_p50_ms": percentile(latencies, 0.5),
        "latency_p95_ms": percentile(latencies, 0.95),
        "calls_mean": statistics.fmean([r["calls"] for r in records]),
        "records": records,
    }


# --------------------------------------------------------------------------- #
# reporting
# --------------------------------------------------------------------------- #

def fmt(value: float, digits: int = 3) -> str:
    if value != value:  # NaN
        return "—"
    return f"{value:.{digits}f}"


def json_compatible(value: object) -> object:
    """Represent undefined metrics as JSON null without changing internal arithmetic."""
    if isinstance(value, float) and math.isnan(value):
        return None
    if isinstance(value, dict):
        return {key: json_compatible(item) for key, item in value.items()}
    if isinstance(value, list):
        return [json_compatible(item) for item in value]
    return value


def markdown_report(payload: dict) -> str:
    configs = payload["runs"]
    lines = []
    lines.append(f"# 检索消融实验 · {payload['stamp']}\n")
    lines.append(f"- 语料：`{payload['corpus_version']}`（{payload['corpus_info']['n_passages']} 段，"
                 f"{payload['corpus_info']['total_chars']} 字符）")
    lines.append(f"- 题集：`{payload['questions_file']}`（{payload['n_questions']} 题，"
                 f"其中可答 {payload['n_answerable']} 题）")
    lines.append(f"- top-k = {payload['top_k']}，每题重复 {payload['repeat']} 次取均值")
    lines.append("- 指标只统计可答题；`calls` 是每题检索调用次数，作为延迟预算的代理指标。\n")

    header = ("| 配置 | Recall@k | Hit@k | MRR@k | nDCG@k | 平均延迟 (ms) | p95 (ms) | 调用次数 |\n"
              "| --- | --- | --- | --- | --- | --- | --- | --- |")
    lines.append("## 主表\n")
    lines.append(header)
    for run in configs:
        lines.append(
            f"| {run['label']} | {fmt(run['recall@k'])} | {fmt(run['hit@k'])} | "
            f"{fmt(run['mrr@k'])} | {fmt(run['ndcg@k'])} | {fmt(run['latency_mean_ms'], 2)} | "
            f"{fmt(run['latency_p95_ms'], 2)} | {fmt(run['calls_mean'], 2)} |"
        )

    lines.append("\n## 相邻配置的增量\n")
    lines.append("| 对比 | ΔRecall | ΔHit | ΔMRR | ΔnDCG | Δ延迟 (ms) | Δ调用 |\n| --- | --- | --- | --- | --- | --- | --- |")
    for prev, cur in zip(configs, configs[1:]):
        lines.append(
            f"| {prev['config'].upper()} → {cur['config'].upper()} | "
            f"{fmt(cur['recall@k'] - prev['recall@k'])} | {fmt(cur['hit@k'] - prev['hit@k'])} | "
            f"{fmt(cur['mrr@k'] - prev['mrr@k'])} | {fmt(cur['ndcg@k'] - prev['ndcg@k'])} | "
            f"{fmt(cur['latency_mean_ms'] - prev['latency_mean_ms'], 2)} | "
            f"{fmt(cur['calls_mean'] - prev['calls_mean'], 2)} |"
        )

    lines.append("\n## 逐题结果\n")
    for run in configs:
        lines.append(f"### {run['label']}\n")
        lines.append("| 题号 | 类型 | 语言 | 必需段落 | 检索到 | Recall | 是否完整 | 调用 |\n"
                     "| --- | --- | --- | --- | --- | --- | --- | --- |")
        for rec in run["records"]:
            lines.append(
                f"| {rec['question_id']} | {rec['kind']} | {rec['lang']} | "
                f"{','.join(rec['relevant']) or '—'} | {','.join(rec['retrieved']) or '—'} | "
                f"{fmt(rec['recall'], 2)} | {'✅' if rec['hit'] == 1 else ('—' if rec['hit'] != rec['hit'] else '❌')} | "
                f"{rec['calls']} |"
            )
        lines.append("")

    lines.append("## 按题型\n")
    lines.append("| 配置 | 题型 | 题数 | Recall | Hit | 平均调用 |\n| --- | --- | --- | --- | --- | --- |")
    for run in configs:
        kinds: dict[str, list[dict]] = {}
        for rec in run["records"]:
            kinds.setdefault(rec["kind"], []).append(rec)
        for kind, recs in sorted(kinds.items()):
            lines.append(
                f"| {run['config'].upper()} | {kind} | {len(recs)} | "
                f"{fmt(nanmean([r['recall'] for r in recs]))} | "
                f"{fmt(nanmean([r['hit'] for r in recs]))} | "
                f"{fmt(statistics.fmean([r['calls'] for r in recs]), 2)} |"
            )
    lines.append("")
    return "\n".join(lines)


def print_console(payload: dict) -> None:
    print(f"corpus={payload['corpus_version']}  top_k={payload['top_k']}  "
          f"questions={payload['n_questions']}")
    print(f"{'config':<6}{'recall':>8}{'hit':>7}{'mrr':>7}{'ndcg':>7}"
          f"{'lat_ms':>9}{'calls':>7}")
    for run in payload["runs"]:
        print(f"{run['config'].upper():<6}{fmt(run['recall@k']):>8}{fmt(run['hit@k']):>7}"
              f"{fmt(run['mrr@k']):>7}{fmt(run['ndcg@k']):>7}"
              f"{fmt(run['latency_mean_ms'], 2):>9}{fmt(run['calls_mean'], 2):>7}")
    for run in payload["runs"]:
        misses = [r["question_id"] for r in run["records"]
                  if r["answerable"] and r["hit"] != 1]
        if misses:
            print(f"  {run['config'].upper()} 未完整召回: {', '.join(misses)}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--configs", default="v0,v1,v2")
    ap.add_argument("--top-k", type=int, default=5)
    ap.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)
    ap.add_argument("--corpus", default=None)
    ap.add_argument("--repeat", type=int, default=1, help="repeat each question, report the mean")
    ap.add_argument("--log", default=None, help="JSONL trace path")
    ap.add_argument("--out-dir", type=Path, default=RESULTS_DIR)
    args = ap.parse_args(argv)

    if args.repeat < 1 or args.top_k < 1:
        ap.error("--repeat and --top-k must be positive")
    questions_file = args.questions if args.questions.is_absolute() else ROOT / args.questions
    corpus = load_corpus(args.corpus)
    try:
        data = load_questions(questions_file, corpus_version=corpus.version)
    except ValueError as error:
        ap.error(str(error))

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    log_path = Path(args.log) if args.log else ROOT / "logs" / f"experiment-{stamp}.jsonl"
    tracer = Tracer(log_path)

    runs = []
    for name in [c.strip() for c in args.configs.split(",") if c.strip()]:
        runs.append(run_config(name, data["questions"], corpus, top_k=args.top_k,
                               repeat=args.repeat, tracer=tracer))

    payload = {
        "stamp": stamp,
        "corpus_version": corpus.version,
        "corpus_info": corpus.describe(),
        "questions_file": str(questions_file.relative_to(ROOT))
        if questions_file.is_relative_to(ROOT) else str(questions_file),
        "n_questions": len(data["questions"]),
        "n_answerable": sum(1 for q in data["questions"] if q.get("answerable", True)),
        "top_k": args.top_k,
        "repeat": args.repeat,
        "runs": runs,
    }

    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    report_json = json.dumps(json_compatible(payload), ensure_ascii=False, indent=2, allow_nan=False)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{stamp}.json").write_text(
        report_json + "\n", encoding="utf-8")
    report = markdown_report(payload)
    (out_dir / f"{stamp}.md").write_text(report + "\n", encoding="utf-8")
    (out_dir / "latest.md").write_text(report + "\n", encoding="utf-8")

    print_console(payload)
    print(f"\n-> {_display(out_dir)}/{stamp}.md")
    print(f"-> {_display(out_dir)}/latest.md")
    print(f"-> log {_display(tracer.path) if tracer.path else '(none)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
