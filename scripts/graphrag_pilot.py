"""Compare graph and lexical retrieval on the development questions only."""

import argparse
import json
from dataclasses import replace
from importlib.metadata import version
from pathlib import Path

from rag.corpus import load_corpus
from rag.retrievers import RetrieverSet
from rag.pipeline import Pipeline, get_config
from scripts.run_experiments import DEFAULT_QUESTIONS, evaluate_pipeline, json_compatible, load_questions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="new JSON file for detailed rankings")
    args = parser.parse_args()
    if args.out and args.out.exists():
        parser.error("Choose a new output path.")
    corpus = load_corpus()
    dataset = load_questions(DEFAULT_QUESTIONS, corpus_version=corpus.version)
    baseline = get_config("v2")
    configs = [
        baseline,
        replace(baseline, name="g1", label="G1 BM25 + GraphRAG noun graph",
                retrievers=("bm25", "graphrag")),
        replace(baseline, name="g2", label="G2 BM25 + char3 + GraphRAG noun graph",
                retrievers=("bm25", "char3", "graphrag"), retriever_weights=(1.0, 0.6, 0.6)),
    ]
    shared = RetrieverSet(corpus)
    try:
        graph = shared.get("graphrag")
    except (ImportError, LookupError) as error:
        parser.error(f"See the GraphRAG setup in README.md. {error}")
    report = {
        "corpus_version": corpus.version, "dataset": dataset["version"],
        "graphrag_version": version("graphrag"), "graph": graph.index.stats,
        "graph_build_ms": graph.build_ms, "runs": [],
    }
    print("Graph:", report["graph"])
    print("config   recall@5    hit@5    mrr@5    ndcg@5")
    for config in configs:
        pipeline = Pipeline(corpus, config)
        pipeline.retrievers = shared
        run = evaluate_pipeline(pipeline, dataset["questions"], repeat=3)
        report["runs"].append(run)
        print(f"{config.name:6}   {run['recall@k']:.3f}      {run['hit@k']:.3f}    "
              f"{run['mrr@k']:.3f}    {run['ndcg@k']:.3f}")
    if args.out:
        with args.out.open("x", encoding="utf-8") as output:
            json.dump(json_compatible(report), output, ensure_ascii=False, indent=2, allow_nan=False)
            output.write("\n")


if __name__ == "__main__":
    main()
