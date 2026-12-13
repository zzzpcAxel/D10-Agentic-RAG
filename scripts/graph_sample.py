"""Stage 1. Run only explicitly requested calls. Reuse responses from the given directory."""
import argparse
import asyncio
import json
import os
import time
from pathlib import Path
from types import SimpleNamespace
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from importlib.metadata import version

from rag.corpus import load_corpus
from rag.generation import API_PROVIDER, MODEL, CHAT_COMPLETIONS_URL, load_api_key

IDS = [22,23,24,25,26,27,1,14,31,210,211,344,351,354,355,357,358,360,362,364]
TYPES = ['deliverable', 'event', 'date', 'role', 'rule', 'metric', 'method', 'tool', 'resource', 'course']
SCHEMA = {"type": "object", "properties": {"minutes": {"type": "integer"}},
          "required": ["minutes"], "additionalProperties": False}


def save(path, obj):
    with path.open('x', encoding='utf8') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False, allow_nan=False)


class Client:
    def __init__(self, out, name, mode=None):
        self.path = out / f'{name}.json'
        self.mode = mode

    def call(self, messages):
        if self.path.exists():
            return json.loads(self.path.read_text(encoding='utf8'))
        config = dict(model=MODEL, temperature=0, max_tokens=80 if self.mode else 2048,
                      thinking={'type': 'disabled'})
        if self.mode:
            config['response_format'] = {'type': self.mode}
            if self.mode == 'json_schema':
                config['response_format']['json_schema'] = dict(name='Pitch', strict=True, schema=SCHEMA)
        req = Request(CHAT_COMPLETIONS_URL, data=json.dumps(dict(config, messages=messages)).encode(),
                      headers={'Content-Type': 'application/json'})
        req.add_unredirected_header('Authorization', 'Bearer ' + load_api_key())
        start = time.monotonic()
        try:
            with urlopen(req, timeout=95) as f:
                result = json.load(f)
                date = f.headers.get('date')
        except HTTPError as e:
            code = e.code
            print(self.path.stem, 'HTTP', code, flush=True)
            if self.mode and code in (400, 422):
                row = dict(config=config, error=code)
                save(self.path, row)
                return row
            raise RuntimeError(f'HTTP {code}') from None
        choice = result['choices'][0]
        row = dict(config=config, model=result['model'], usage=result['usage'], date=date,
                   finish=choice['finish_reason'], text=choice['message']['content'],
                   seconds=round(time.monotonic()-start, 3))
        save(self.path, row)
        return row

    async def completion_async(self, messages):
        row = await asyncio.to_thread(self.call, messages)
        return SimpleNamespace(content=row['text'])


async def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--run', action='store_true', help='Use DeepSeek API for missing calls (paid)')
    args = parser.parse_args()
    out = args.out
    if not args.run:
        missing = [s for s in ['json_schema', 'json_object']+[f'P{i:03}' for i in IDS]
                   if not (out / (s+'.json')).exists()]
        if missing:
            parser.error('Offline replay missing '+', '.join(missing))
    if API_PROVIDER != 'deepseek' or MODEL != 'deepseek-flash':
        parser.error('Use the DeepSeek official endpoint for this pilot')
    if version('graphrag') != '3.3.0':
        parser.error('Expected graphrag==3.3.0')
    from graphrag.index.operations.extract_graph.graph_extractor import GraphExtractor
    from graphrag.prompts.index.extract_graph import GRAPH_EXTRACTION_PROMPT
    corpus = load_corpus()
    samples = {f'P{i:03}': corpus.get(f'P{i:03}').text for i in IDS}
    out.mkdir(exist_ok=True, parents=True)
    manifest = dict(corpus=corpus.version, samples=samples, types=TYPES, model=MODEL,
                    graphrag=version('graphrag'), gleanings=0)
    path = out / 'sample.json'
    if path.exists():
        if json.loads(path.read_text(encoding='utf8')) != manifest:
            parser.error('Input changed. Use a new output directory.')
    else:
        save(path, manifest)
    msg = 'How many minutes per team for the pitch? Return JSON only, like {"minutes": 0}.\n'
    for mode in ['json_schema', 'json_object']:
        row = Client(out, mode, mode).call([dict(role='user', content=msg+samples['P022'])])
        try:
            ok = json.loads(row.get('text', '')) == {"minutes": 4}
        except ValueError:
            ok = False
        print(mode, ok, row.get('error', ''), flush=True)
    gate = asyncio.Semaphore(3)

    async def extract(pid):
        async with gate:
            client = Client(out, pid)
            extractor = GraphExtractor(client, GRAPH_EXTRACTION_PROMPT, max_gleanings=0)
            entities, edges = await extractor(samples[pid], TYPES, pid)
            response = json.loads(client.path.read_text(encoding='utf8'))
            print(pid, response['finish'], len(entities), len(edges), response['usage']['total_tokens'], flush=True)
            return {'entities': entities.to_dict('records'), 'relations': edges.to_dict('records')}

    first = await extract('P022')
    if not first['entities'] or not first['relations']:
        raise RuntimeError('Review the first extraction before continuing.')
    rest = await asyncio.gather(*(extract(pid) for pid in list(samples)[1:]))
    graph = dict(zip(samples, [first, *rest], strict=True))
    if (out/'graph.json').exists():
        assert graph == json.loads((out/'graph.json').read_text(encoding='utf8'))
    else:
        save(out/'graph.json', graph)


if __name__ == '__main__':
    os.environ.setdefault('LITELLM_LOCAL_MODEL_COST_MAP', 'True')
    asyncio.run(run())
