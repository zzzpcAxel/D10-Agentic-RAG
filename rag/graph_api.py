"""Content-addressed DeepSeek requests. Offline replay is the default."""
import asyncio
import hashlib
import json
import re
import time
from types import SimpleNamespace
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from rag.generation import API_PROVIDER, CHAT_COMPLETIONS_URL, MODEL, load_api_key


def encode(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False)


def digest(obj):
    return hashlib.sha256(encode(obj).encode()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding='utf8'))


def save(path, obj):
    path.parent.mkdir(exist_ok=True, parents=True)
    temp = path.with_suffix('.tmp')
    temp.write_text(encode(obj) + '\n', encoding='utf8', newline='\n')
    temp.replace(path)


class Adapter:
    max_tokens = 3072

    def __init__(self, args, name, attempt=0):
        self.args, self.name, self.attempt = args, name, attempt
        self.error = None
        self.row = None

    def call(self, messages, structured):
        if API_PROVIDER != 'deepseek' or MODEL != 'deepseek-flash':
            raise ValueError('This index is pinned to DeepSeek official Flash')
        payload = dict(model=MODEL, messages=messages, temperature=0, max_tokens=self.max_tokens,
                       thinking={'type': 'disabled'})
        if structured:
            payload['response_format'] = dict(type='json_object')
        tag = digest([payload, self.attempt])
        path = self.args.out / 'cache' / f'{self.name}-{tag[:16]}.json'
        if path.exists():
            data = read(path)
            if data['hash'] != tag:
                raise ValueError('cache mismatch')
            return data
        if not self.args.run:
            raise ValueError('Missing cache: ' + path.name)
        req = Request(CHAT_COMPLETIONS_URL, data=encode(payload).encode(),
                      headers={'Content-Type': 'application/json'})
        req.add_unredirected_header('Authorization', 'Bearer ' + load_api_key())
        for i in range(5):
            try:
                start = time.monotonic()
                with urlopen(req, timeout=100) as response:
                    item = json.load(response)
                    date = response.headers['date']
                break
            except (HTTPError, URLError, TimeoutError, ConnectionError) as exc:
                if i == 4 or (isinstance(exc, HTTPError) and exc.code < 500 and exc.code not in (408, 429)):
                    raise
                time.sleep(3 * (i+1))
        choice = item['choices'][0]
        row = dict(hash=tag, task=self.name, attempt=self.attempt, model=item['model'],
                   seconds=round(time.monotonic()-start, 3), date=date, usage=item['usage'],
                   text=choice['message']['content'], finish=choice['finish_reason'])
        save(path, row)
        return row

    async def completion_async(self, messages, response_format=None):
        if isinstance(messages, str):
            messages = [dict(role='user', content=messages)]
        try:
            self.row = await asyncio.to_thread(self.call, messages, response_format is not None)
            text = self.row['text']
            if response_format is None:
                # Recover the dropped opening bracket on a final numeric delimiter.
                text = re.sub(r'(?<!<)\|>(?=\s*\d+(?:\.\d+)?\s*\))', '<|>', text)
                text = re.sub(r'\)\s*\n\s*\("(?=entity|relationship)', ')##("', text)
                text = text.replace('<|COMPLETE|>', '').strip()
            return SimpleNamespace(content=text, formatted_response=(
                response_format.model_validate_json(text) if response_format else None))
        except Exception as exc:
            self.error = exc
            raise


async def batch(args, items, func):
    gate = asyncio.Semaphore(args.workers)
    done = 0

    async def worker(item):
        nonlocal done
        async with gate:
            result = await func(item)
            done += 1
            if done % 25 == 0 or done == len(items):
                print(f'Completed {done}/{len(items)}', flush=True)
            return result

    return await asyncio.gather(*(worker(item) for item in items))
