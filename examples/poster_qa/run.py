import argparse
import json
from pathlib import Path
from time import perf_counter

from .evaluation import evaluate
from .generation import generate
from .retrieval import retrieve


DATA_DIR = Path(__file__).resolve().parent
SCENARIOS = {
    "correct": "正确引用",
    "wrong-citation": "引用错段",
    "missing-evidence": "少找到一段",
}


def run_pipeline(question_id: str, question: str, corpus: list[dict], scenario: str) -> dict:
    started = perf_counter()
    passages = retrieve(question, corpus, top_k=1 if scenario == "missing-evidence" else 2)
    prediction = generate(passages)
    if scenario == "wrong-citation" and len(prediction["citations"]) >= 2:
        # Change the citation only, leaving the answer text identical for comparison.
        prediction["citations"][1]["passage_id"] = prediction["citations"][0]["passage_id"]
    return {
        "scenario": scenario,
        "question_id": question_id,
        "question": question,
        "generator": "offline-extractive",
        "retrieved_passages": passages,
        "retrieved_ids": [passage["passage_id"] for passage in passages],
        "latency_ms": round((perf_counter() - started) * 1000, 3),
        "status": "ok",
        **prediction,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="运行 D10 海报问答离线原型。")
    parser.add_argument("--scenario", choices=["all", *SCENARIOS], default="all")
    parser.add_argument("--json", action="store_true", help="输出包含证据、答案和评分的 JSON。")
    args = parser.parse_args()

    corpus = json.loads((DATA_DIR / "corpus.json").read_text(encoding="utf-8"))
    gold = json.loads((DATA_DIR / "gold.json").read_text(encoding="utf-8"))
    selected = SCENARIOS if args.scenario == "all" else [args.scenario]
    results = []
    for scenario in selected:
        prediction = run_pipeline(gold["question_id"], gold["question"], corpus, scenario)
        prediction["evaluation"] = evaluate(prediction, gold)
        results.append(prediction)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return

    print(f"问题：{gold['question']}")
    for prediction in results:
        grading = prediction["evaluation"]
        verdict = "通过" if grading["passed"] else "不通过"
        print(f"\n{SCENARIOS[prediction['scenario']]}｜{verdict}")
        print("  找到证据：" + ("、".join(prediction["retrieved_ids"]) or "无"))
        for citation in prediction["citations"]:
            print(f"  回答：{citation['claim']} [{citation['passage_id']}]")
        if prediction["abstained"]:
            print(f"  回答：{prediction['answer']}")
        for check in grading["checks"]:
            print(f"  评分：{check['point']}｜{check['reason']}")


if __name__ == "__main__":
    main()
