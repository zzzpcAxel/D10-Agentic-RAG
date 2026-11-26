#!/usr/bin/env python3
"""Run the two offline P3 experiment groups.

P3 is intentionally API-free.  Group 1 checks the prototype hand-off with the
naive and improved retrievers.  Group 2 runs the full course-guide retrieval
ablation (V0, V1, V2).  The output is a single JSON file and a Markdown table
that a teammate can use as the input contract when replacing the rule-based
reader with an API model.

Usage::

    python3 -m scripts.run_p3_experiments
    python3 -m scripts.run_p3_experiments --out-dir eval/p3
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from prototype import evaluation, retrieval  # noqa: E402
from prototype.run import run_question  # noqa: E402
from rag.corpus import load_corpus  # noqa: E402
from rag.pipeline import Pipeline, get_config  # noqa: E402


def prototype_group() -> list[dict]:
    corpus = retrieval.load_corpus()
    gold = evaluation.load_gold()
    rows = []
    for question_id in ("q1", "q1q"):
        question = corpus["questions"][question_id]
        for name in ("naive", "improved"):
            record = run_question(question, question_id=question_id,
                                  retriever_name=name, top_k=2)
            rows.append({
                "question_id": question_id,
                "retriever": name,
                "retrieved_ids": record["retrieved_ids"],
                "status": record["status"],
                "latency_ms": record["latency_ms"],
                "evaluation": record["evaluation"],
            })
    return rows


def retrieval_group() -> list[dict]:
    corpus = load_corpus()
    questions = json.loads((ROOT / "eval" / "dev_questions.json").read_text(
        encoding="utf-8"))["questions"]
    rows = []
    for name in ("v0", "v1", "v2"):
        pipeline = Pipeline(corpus, get_config(name, top_k=5, per_query_k=5))
        pipeline.warmup()
        records = []
        for item in questions:
            result = pipeline.run(item["question"])
            relevant = item.get("support_ids", [])
            found = sum(pid in result.passage_ids for pid in relevant)
            records.append({"question_id": item["question_id"],
                            "retrieved_ids": result.passage_ids,
                            "recall": found / len(relevant) if relevant else None,
                            "hit": bool(relevant) and found == len(relevant),
                            "latency_ms": result.latency_ms,
                            "calls": result.retrieval_calls})
        answerable = [r for r, q in zip(records, questions) if q.get("answerable", True)]
        rows.append({"config": name,
                     "recall@5": statistics.fmean(r["recall"] for r in answerable),
                     "hit@5": statistics.fmean(r["hit"] for r in answerable),
                     "latency_mean_ms": statistics.fmean(r["latency_ms"] for r in records),
                     "calls_mean": statistics.fmean(r["calls"] for r in records),
                     "records": records})
    return rows


def markdown(payload: dict) -> str:
    lines = ["# P3 离线实验", "",
             "生成器使用 `prototype/generation.py` 的规则式 reader，未调用 API。",
             "", "## 实验一：原型检索与交接", "",
             "| 题号 | 检索器 | 返回段落 | 状态 | 耗时 ms |",
             "| --- | --- | --- | --- | --- |"]
    for row in payload["prototype"]:
        lines.append(f"| {row['question_id']} | {row['retriever']} | "
                     f"{','.join(row['retrieved_ids']) or '—'} | {row['status']} | "
                     f"{row['latency_ms']:.2f} |")
    lines += ["", "## 实验二：课程指南检索消融", "",
              "| 配置 | Recall@5 | Hit@5 | 平均耗时 ms | 平均调用 |",
              "| --- | --- | --- | --- | --- |"]
    for row in payload["retrieval"]:
        lines.append(f"| {row['config'].upper()} | {row['recall@5']:.3f} | "
                     f"{row['hit@5']:.3f} | {row['latency_mean_ms']:.2f} | "
                     f"{row['calls_mean']:.2f} |")
    lines += ["", "## 交接", "",
              "组员可替换 `prototype/run.py` 中的 `generation.generate`，保持 "
              "`answer`、`claims`、`citations`、`abstained` 字段，即可接入真实模型。"]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", type=Path, default=ROOT / "eval" / "p3")
    args = ap.parse_args(argv)
    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = {"stamp": datetime.now().strftime("%Y%m%d-%H%M%S"),
               "prototype": prototype_group(), "retrieval": retrieval_group()}
    (out_dir / "latest.json").write_text(json.dumps(payload, ensure_ascii=False,
                                                       indent=2) + "\n", encoding="utf-8")
    (out_dir / "latest.md").write_text(markdown(payload), encoding="utf-8")
    print(markdown(payload))
    print(f"-> {out_dir / 'latest.json'}")
    print(f"-> {out_dir / 'latest.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
