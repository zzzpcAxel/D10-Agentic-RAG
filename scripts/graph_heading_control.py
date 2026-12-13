"""Post-hoc attribution check. Only add the section path to the original V2 input."""
import argparse
import asyncio
import json
from pathlib import Path
import time

from rag.corpus import load_corpus
from rag.generation import SYSTEM_PROMPT, question_evidence, validate_answer
from rag.graph_api import read, save
from rag.pipeline import Pipeline
from scripts.graph_dev import QueryClient
from scripts.run_experiments import DEFAULT_QUESTIONS, load_questions


async def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--run',action='store_true',help='Allow billing for missing requests')
    args=parser.parse_args()
    args.check=False
    corpus=load_corpus()
    pipe=Pipeline(corpus,'v2')
    pipe.warmup()
    items=load_questions(DEFAULT_QUESTIONS,corpus_version=corpus.version)['questions']
    for item in items:
        qid,query=item['question_id'],item['question']
        name=qid+'-heading'
        path=args.out/'runs'/(name+'.json')
        if args.run and path.exists():
            continue
        old=any((args.out/'cache').glob(name+'-*.json'))
        client=QueryClient(args,name)
        start=time.perf_counter()
        result=pipe.run(query)
        payload=question_evidence(query,result.evidence)
        for entry,ev in zip(payload['evidence'],result.evidence,strict=True):
            entry['section']=ev.section
        response=await client.ask([dict(role='system',content=SYSTEM_PROMPT),
                                    dict(role='user',content=json.dumps(payload,ensure_ascii=False))])
        answer=validate_answer(json.loads(response))
        latency=round((time.perf_counter()-start)*1000,2)
        baseline=read(args.out/'runs'/(qid+'-v2.json'))
        if result.passage_ids!=baseline['source_order']:
            raise ValueError('Changed V2 evidence order')
        row=dict(question_id=qid,question=query,method='heading',**answer,
                 source_order=result.passage_ids,visible_ids=sorted(result.passage_ids),
                 latency_ms=latency,calls=client.rows)
        if args.run:
            save(path,dict(**row,resumed=old))
        elif any(read(path)[k]!=v for k,v in row.items() if k!='latency_ms'):
            raise ValueError('Replay mismatch '+qid)
        print(name,latency,flush=True)


if __name__=='__main__':
    asyncio.run(main())
