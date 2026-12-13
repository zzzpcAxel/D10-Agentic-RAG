"""Smoke-test local embedding of extracted entity descriptions on CPU."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('graph', type=Path)
    p.add_argument('weights', type=Path)
    args = p.parse_args()
    graph = json.loads(args.graph.read_text(encoding='utf8'))
    rows = [r for passage in graph.values() for r in passage['entities']]
    questions = [
        'When is the deadline to turn in the poster?',
        'How many pages may the main report have?',
        'What role does GraphRAG play in the retrieval ensemble?',
    ]
    docs = [r['title'] + ': ' + r['description'] for r in rows]
    docs.extend('Represent this sentence for searching relevant passages: ' + q for q in questions)
    model = args.weights / 'model_quantized.onnx'
    tokenizer = args.weights / 'tokenizer.json'
    tok = Tokenizer.from_file(str(tokenizer))
    tok.enable_padding()
    session = ort.InferenceSession(str(model), providers=['CPUExecutionProvider'])
    chunks = []
    for i in range(0, len(docs), 16):
        batch = tok.encode_batch(docs[i:i+16])
        feats = {'input_ids': 'ids', 'attention_mask': 'attention_mask', 'token_type_ids': 'type_ids'}
        feed = {k.name: np.asarray([getattr(x, feats[k.name]) for x in batch], dtype=np.int64)
                for k in session.get_inputs()}
        assert feed['input_ids'].shape[1] <= 512
        chunks.append(session.run(None, feed)[0][:, 0, :])
    vectors = np.concatenate(chunks)
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    assert np.isfinite(vectors).all() and (norms > 0).all()
    vectors /= norms
    n = len(rows)
    results = []
    for question, scores in zip(questions, vectors[n:] @ vectors[:n].T, strict=True):
        results.append(dict(question=question, top3=[
            [rows[i]['source_id'], rows[i]['title'], round(float(scores[i]), 4)]
            for i in np.argsort(-scores)[:3]]))
    print(json.dumps(dict(sha256={x.name: hashlib.sha256(x.read_bytes()).hexdigest()
                                 for x in (tokenizer, model)}, shape=list(vectors.shape),
                          entities=n, queries=results), indent=2))


if __name__ == '__main__':
    main()
