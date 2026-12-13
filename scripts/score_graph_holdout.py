"""Verify the frozen paired supplement, then call the unmodified project scorer."""
import argparse
from collections import Counter
from email.utils import parsedate_to_datetime
import json
from math import comb, isfinite
from pathlib import Path

from evaluation.formal import prepare, DEFAULT_CORPUS, DEFAULT_GOLD, GOLD_HASH
from evaluation.run import score_batch
from rag.experiment import digest as formal_digest
from rag.generation import validate_answer
from rag.graph_api import digest, read, save
from scripts.graph_holdout import METHODS, questions, QUESTIONS, FROZEN


def paired(baseline, another):
    if set(baseline) != set(another):
        raise ValueError('Unpaired predictions')
    wins = sorted(k for k in baseline if another[k] and not baseline[k])
    losses = sorted(k for k in baseline if baseline[k] and not another[k])
    n = len(wins)+len(losses)
    k = min(len(wins),len(losses))
    # Two-sided exact McNemar test on discordant question pairs.
    p = min(1.0, 2*sum(comb(n,i) for i in range(k+1))/(2**n))
    return dict(wins=wins,losses=losses,ties=len(baseline)-n,exact_p=p)


def covers(gold, ids):
    return all(set(p['passage_ids']) <= ids if p.get('require_all_passages')
               else bool(set(p['passage_ids']) & ids) for p in gold['expected_points'])


def check(r, item, method, stamp, corpus_ids, manifest):
    if (r['stamp']!=stamp or r['method']!=method or r['question']!=item['question']
            or r['question_id']!=item['question_id'] or not isfinite(r['latency_ms']) or r['latency_ms']<=0):
        raise ValueError('Broken provenance')
    ids = set(r['visible_ids'])
    if not ids <= corpus_ids:
        raise ValueError('Unknown evidence')
    if method=='global':
        count = manifest['batches'] + int(bool(r['map_points']))
        if r['source_order'] is not None or r['batches']!=manifest['batches']:
            raise ValueError('Invalid global trace')
    else:
        count = 1
        if len(ids)!=5 or sorted(r['source_order'])!=sorted(ids):
            raise ValueError('Unexpected top five')
    if len(r['calls'])!=count:
        raise ValueError('Incomplete call trace')
    for c in r['calls']:
        if c['finish']!='stop' or c['model']!=manifest['model']:
            raise ValueError('Model or finish reason differs')
        u = c['usage']
        if (u['prompt_cache_hit_tokens']+u['prompt_cache_miss_tokens']!=u['prompt_tokens']
                or u['prompt_tokens']+u['completion_tokens']!=u['total_tokens']):
            raise ValueError('Broken usage')
    return dict(question_id=r['question_id'],status='ok',retrieved_ids=sorted(ids),
                latency_ms=None if r['resumed'] else r['latency_ms'], **validate_answer(r))


def score(base):
    manifest=read(base/'manifest.json')
    stamp=digest(manifest)
    keys=('index','model','settings','local','global_params','leaf_count','batches','prompts','graphrag')
    if (digest({k:manifest[k] for k in keys})!=FROZEN or manifest['dataset']!=QUESTIONS
            or manifest['methods']!=list(METHODS)):
        raise ValueError('Incorrect model, methods or dataset')
    dataset,gold,corpus=prepare(DEFAULT_GOLD,DEFAULT_CORPUS)
    items=questions()
    if (formal_digest(dataset)!=GOLD_HASH or dataset['corpus_version']!=manifest['corpus']
            or items!=[{k:g[k] for k in ('question_id','question')} for g in gold]):
        raise ValueError('Frozen gold or questions changed')
    corpus_ids={p['passage_id'] for p in corpus}
    reports, decisions, orders = {},{},{}
    expected={f"{q['question_id']}-{m}.json" for q in items for m in METHODS}
    if {p.name for p in (base/'runs').glob('*.json')}!=expected:
        raise ValueError('Expected the four complete runs')
    kinds={q['question_id']:q['kind'] for q in dataset['questions']}
    for method in METHODS:
        rows=[read(base/'runs'/f"{q['question_id']}-{method}.json") for q in items]
        orders[method]=[r['source_order'] for r in rows]
        preds=[check(r,q,method,stamp,corpus_ids,manifest) for r,q in zip(rows,items,strict=True)]
        rep=score_batch(gold,preds,corpus)
        calls=[c for r in rows for c in r['calls']]
        dates={parsedate_to_datetime(c['date']).date().isoformat() for c in calls}
        usage={key:sum(c['usage'][key] for c in calls) for key in
               ('prompt_cache_hit_tokens','prompt_cache_miss_tokens','completion_tokens','total_tokens')}
        price=(usage['prompt_cache_hit_tokens']*.02+usage['prompt_cache_miss_tokens']
               +4*usage['completion_tokens'])/1e6
        decisions[method]={r['question_id']:r['passed'] for r in rep['questions']}
        detail=[]
        for raw,q,s in zip(rows,gold,rep['questions'],strict=True):
            ids=set(raw['visible_ids'])
            refs={c['passage_id'] for c in raw['citations']}
            detail.append(dict(question_id=s['question_id'],kind=kinds[s['question_id']],
                               passed=s['passed'],reason=s['reason'],
                               all_evidence=covers(q,ids) if q['answerable'] else None,
                               all_cited=(not raw['abstained'] and covers(q,ids & refs)) if q['answerable'] else None,
                               unseen=sorted(refs-ids), checks=s['checks'],citation_checks=s['citation_checks'],
                               fingerprint=digest(raw)))
        by_kind={k:sum(r['passed'] for r in detail if r['kind']==k) for k in sorted(set(kinds.values()))}
        summary=rep['summary']
        summary.update(by_kind=by_kind, requests=len(calls), usage=usage,
                       estimated_cny=round(price,8) if dates=={'2026-12-13'} else None,
                       all_evidence=sum(r['all_evidence'] is True for r in detail),
                       all_cited=sum(r['all_cited'] is True for r in detail),
                       unseen=sum(bool(r['unseen']) for r in detail),
                       answerable_abstentions=sum(g['answerable'] and r['abstained']
                                                    for r,g in zip(rows,gold,strict=True)),
                       reasons=dict(Counter(r['reason'] for r in detail)))
        reports[method]=dict(summary=summary,questions=detail,
                             vs_v2=paired(decisions['v2'],decisions[method]))
    if orders['v2']!=orders['heading']:
        raise ValueError('Heading control must preserve V2 passages and order')
    return dict(stamp=stamp, gold_hash=GOLD_HASH,counts=dict(Counter(kinds.values())),runs=reports)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    result=score(args.out)
    target=args.out/'scores.json'
    if args.verify:
        if read(target)!=result:
            raise ValueError('Saved scores differ')
    else:
        save(target,result)
    for method,run in result['runs'].items():
        print(method,run['summary'])
