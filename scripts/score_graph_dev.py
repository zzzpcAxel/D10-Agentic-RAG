"""Offline scorecard for the 18 paired development items; never reads holdout."""
import argparse
from collections import Counter
from email.utils import parsedate_to_datetime
from pathlib import Path
from statistics import median

from rag.graph_api import read, save, digest
from scripts.run_experiments import DEFAULT_QUESTIONS, load_questions, percentile
from scripts.graph_retrieval import retrieval_metrics

METHODS=['v2','local','global','g3','g4']


def assess(q,row):
    required=set(q['support_ids'])
    cited={x['passage_id'] for x in row['citations']}
    visible=set(row['visible_ids'])
    wrong=cited-visible
    if not required:
        return dict(refused=row['abstained'] and not cited, unseen=sorted(wrong))
    return dict(visible=required<=visible, cited=not row['abstained'] and required<=cited & visible,
                abstained=row['abstained'],unseen=sorted(wrong))


def score(folder):
    manifest=read(folder/'manifest.json')
    questions=load_questions(DEFAULT_QUESTIONS,corpus_version='csc5051-guide-v1')['questions']
    assert digest(questions)==manifest['dataset']
    retrieval=read(folder/'retrieval.json')
    result={}
    for method in METHODS + ['heading']:
        records=[read(folder/'runs'/(q['question_id']+'-'+method+'.json')) for q in questions]
        checks={}
        calls=[]
        for q,r in zip(questions,records,strict=True):
            assert (q['question_id'],q['question'],method)==(r['question_id'],r['question'],r['method'])
            if method!='global':
                assert r['source_order'][:5]==retrieval['v2' if method=='heading' else method]['rankings'][q['question_id']]
                assert len(r['calls'])==1
            else:
                assert r['source_order'] is None and r['batches']==manifest['batches']
                assert len(r['calls'])==r['batches']+int(bool(r['map_points']))
            for call in r['calls']:
                assert call['finish']=='stop' and call['model']==manifest['model']
            checks[q['question_id']]=assess(q,r)
            calls+=r['calls']
        latencies=[r['latency_ms'] for r in records if not r['resumed']]
        tokens=Counter()
        for c in calls:
            for field in ['prompt_cache_hit_tokens','prompt_cache_miss_tokens','completion_tokens','total_tokens']:
                tokens[field]+=c['usage'][field]
        assert sum(tokens[k] for k in tokens if k!='total_tokens')==tokens['total_tokens']
        dates={parsedate_to_datetime(c['date']).date().isoformat() for c in calls}
        cost=(tokens['prompt_cache_hit_tokens']*.02+tokens['prompt_cache_miss_tokens']+
              tokens['completion_tokens']*4)/1e6
        summary={k:sum(bool(x.get(k)) for x in checks.values())
                 for k in ['visible','cited','abstained','refused','unseen']}
        summary.update(requests=len(calls),tokens=dict(tokens),
                       estimated_cny=round(cost,8) if dates=={'2026-12-13'} else None,
                       timed=len(latencies),median_ms=median(latencies),
                       p95_ms=round(percentile(latencies,.95),2))
        if method in retrieval:
            summary['retrieval']=retrieval_metrics(retrieval[method]['rankings'],questions)
        result[method]=dict(summary=summary,checks=checks)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',required=True,type=Path)
    args=parser.parse_args()
    result=score(args.out)
    save(args.out/'scores.json',result)
    for method,row in result.items():
        print(method,row['summary'])
