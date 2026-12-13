"""Offline development-set retrieval ablation using GraphRAG's ranked local sources."""
import argparse
from dataclasses import replace
from pathlib import Path
from statistics import mean

from rag.corpus import load_corpus
from rag.graph_api import save
from rag.graph_query import LocalRetriever, builders
from rag.pipeline import Pipeline, get_config
from rag.retrievers import RetrieverSet
from scripts.run_experiments import (DEFAULT_QUESTIONS, hit_at_k, load_questions, mrr_at_k,
                                     ndcg_at_k, recall_at_k)


class Mixed(RetrieverSet):
    def __init__(self, corpus, context):
        super().__init__(corpus)
        self._cache['local'] = LocalRetriever(corpus, context)

    def get(self, name):
        return self._cache['local'] if name == 'local' else super().get(name)


def retrieval_metrics(rows, questions):
    scores = {}
    for name, fn in [('hit',hit_at_k),('recall',recall_at_k),('mrr',mrr_at_k),('ndcg',ndcg_at_k)]:
        scores[name] = mean(fn(rows[q['question_id']],q['support_ids'],5)
                            for q in questions if q['answerable'])
    return scores


def hybrid_pipelines(corpus,context):
    shared=Mixed(corpus,context)
    base=get_config('v2')
    configs=[replace(base,name='g3',label='BM25 + Local',retrievers=('bm25','local')),
             replace(base,name='g4',label='BM25 + char3 + Local',
                     retrievers=('bm25','char3','local'),retriever_weights=(1.0,0.6,0.6))]
    pipes={}
    for config in configs:
        pipeline=Pipeline(corpus,config)
        pipeline.retrievers=shared
        pipes[config.name]=pipeline
    return pipes


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--weights',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    args=p.parse_args()
    corpus=load_corpus()
    dataset=load_questions(DEFAULT_QUESTIONS,corpus_version=corpus.version)
    _,context,_=builders(corpus,args.weights)
    results={}
    for pipeline in [Pipeline(corpus,'v2'),*hybrid_pipelines(corpus,context).values()]:
        config=pipeline.config
        pipeline.warmup()
        ranked={q['question_id']:pipeline.run(q['question']).passage_ids for q in dataset['questions']}
        results[config.name]=dict(rankings=ranked,config=config.describe())
    standalone=LocalRetriever(corpus,context)
    results['local']=dict(rankings={
        q['question_id']:[h.passage.passage_id for h in standalone.search(q['question'],5)]
        for q in dataset['questions']})
    for key,value in results.items():
        value['metrics']=retrieval_metrics(value['rankings'],dataset['questions'])
        print(key,value['metrics'],flush=True)
    save(args.out/'retrieval.json',results)


if __name__=='__main__':
    main()
