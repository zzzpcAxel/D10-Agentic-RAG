"""Frozen four-way supplement. Only question text and IDs are loaded during inference."""
import argparse
import asyncio
import json
import os
import re
import time
from importlib.metadata import version
from pathlib import Path

from rag.corpus import load_corpus
from rag.generation import MODEL, MODEL_SETTINGS, SYSTEM_PROMPT, question_evidence, validate_answer
from rag.graph_api import digest, read, save
from rag.graph_query import GLOBAL_PARAMS, INDEX, LOCAL_PARAMS, ROOT, builders
from rag.pipeline import Pipeline
from scripts.graph_dev import LOCAL, MAP, REDUCE, QueryClient, run_one
from scripts.graph_retrieval import hybrid_pipelines

FROZEN = 'b60cc39c950b88417aa6f0bab007477c6b98d8699af01a551581c92f5f636cd9'
METHODS = ('v2', 'heading', 'g4', 'global')
QUESTIONS = '3a6225d8ff456fa8cbc1157cc6275ad4bea95cc4b34a83dacf0d78d125de2252'
INPUT = ROOT / 'evaluation/holdout-v2.questions.json'


def questions():
    obj = read(INPUT)
    if digest(obj) != QUESTIONS:
        raise ValueError('Question file differs from holdout-v2')
    return obj['questions']


def manifest(v2, g4):
    settings = dict(index=digest(read(INDEX/'sha256.json')),model=MODEL,settings=MODEL_SETTINGS,
                    local=LOCAL_PARAMS,global_params=GLOBAL_PARAMS,leaf_count=346,batches=9,
                    prompts=digest([SYSTEM_PROMPT,LOCAL,MAP,REDUCE]),graphrag=version('graphrag'))
    if digest(settings) != FROZEN:
        raise ValueError('Stage-three model, prompt, index or budget changed')
    files = ['rag/'+s+'.py' for s in ['graph_api','graph_query','generation','fusion','pipeline',
                                      'retrievers','planner','text','index','corpus']]
    files += ['scripts/'+s+'.py' for s in ['graph_dev','graph_retrieval','graph_holdout']]
    code = {f:digest((ROOT/f).read_text(encoding='utf8')) for f in files}
    return dict(**settings, methods=list(METHODS), corpus='csc5051-guide-v1', dataset=QUESTIONS,
                v2=v2.config.describe(), heading='same V2, append section per evidence item',
                g4=g4.config.describe(), order='cyclic by question, sequential',code=code)


async def heading(args, item, pipe):
    qid, query = item['question_id'],item['question']
    client = QueryClient(args,qid+'-heading')
    start = time.perf_counter()
    result = pipe.run(query)
    payload = question_evidence(query, result.evidence)
    for entry,ev in zip(payload['evidence'],result.evidence,strict=True):
        entry['section'] = ev.section
    response = await client.ask([dict(role='system',content=SYSTEM_PROMPT),
                                 dict(role='user',content=json.dumps(payload,ensure_ascii=False))])
    answer = validate_answer(json.loads(response))
    latency = round((time.perf_counter()-start)*1000,2)
    return dict(question_id=qid,question=query,method='heading',**answer,
                source_order=result.passage_ids,visible_ids=sorted(result.passage_ids),
                latency_ms=latency,calls=client.rows)


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--weights', type=Path, required=True)
    parser.add_argument('--run', action='store_true',help='Pay for missing calls. Default is offline verification.')
    args = parser.parse_args()
    args.check = False
    items = questions()
    corpus = load_corpus()
    encoder,local,aggregate = builders(corpus,args.weights)
    v2 = Pipeline(corpus,'v2')
    g4 = hybrid_pipelines(corpus,local)['g4']
    frozen = manifest(v2,g4)
    stamp = digest(frozen)
    path = args.out/'manifest.json'
    if path.exists():
        if digest(read(path)) != stamp:
            raise ValueError('Incompatible run directory')
    elif args.run:
        save(path,frozen)
    else:
        raise ValueError('Supply a completed run and its response cache')
    v2.warmup()
    g4.warmup()
    local.build_context(query='course', **LOCAL_PARAMS)
    ctx = await aggregate.build_context(query='course', **GLOBAL_PARAMS)
    expected = {c.id for c in aggregate.community_reports}
    actual = re.findall(r'(?m)^(C\d{4})\|','\n'.join(ctx.context_chunks))
    if (len(ctx.context_chunks)!=9 or len(expected)!=346 or len(actual)!=346 or set(actual)!=expected):
        raise ValueError('Global context differs')
    print('Frozen',stamp,flush=True)
    for i,item in enumerate(items):
        shift = i%4
        ranks = {}
        for method in METHODS[shift:]+METHODS[:shift]:
            label = item['question_id']+'-'+method
            file = args.out/'runs'/(label+'.json')
            if args.run and file.exists():
                row = read(file)
                if row['stamp']!=stamp or row['question']!=item['question'] or row['method']!=method:
                    raise ValueError('Mismatched checkpoint')
            else:
                resumed = any((args.out/'cache').glob(label+'-*.json'))
                if method=='heading':
                    row = await heading(args,item,v2)
                else:
                    row = await run_one(args,method,item,g4 if method=='g4' else v2,
                                        encoder,local,aggregate)
                row['stamp'] = stamp
                if args.run:
                    save(file,dict(row,resumed=resumed))
                else:
                    saved = read(file)
                    if any(row[k]!=saved[k] for k in row if k!='latency_ms'):
                        raise ValueError('Replay mismatch '+label)
            ranks[method] = row['source_order']
        if ranks['v2']!=ranks['heading']:
            raise ValueError('Evidence order mismatch')
        print(f'{i+1}/40 pairs complete', flush=True)


if __name__=='__main__':
    os.environ.setdefault('LITELLM_LOCAL_MODEL_COST_MAP','True')
    asyncio.run(main())
