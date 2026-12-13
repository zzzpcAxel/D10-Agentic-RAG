"""Export the stage-two index, vector matrices and human-readable community reports."""
import argparse
from collections import Counter, defaultdict
from email.utils import parsedate_to_datetime
from pathlib import Path
import re
from statistics import median

from rag.graph_api import digest, read, save


def validate(data, units, graph, reports):
    if len(data) != 367 or sorted(units) != sorted(data):
        raise ValueError('Expected exactly the frozen 367 passages')
    assert digest(units) == graph['units_hash'] and digest(data) == graph['extraction_hash']
    assert digest(graph) == reports['graph_hash']
    nodes = {e['id']: e for e in graph['entities']}
    names = {e['title'] for e in nodes.values()}
    edges = {r['id']: r for r in graph['relationships']}
    groups = {c['id']: c for c in graph['communities']}
    reports = {r['id']: r for r in reports['reports']}
    assert len(names) == len(nodes) == len(graph['entities'])
    assert len(edges) == len(graph['relationships'])
    assert len(groups) == len(graph['communities']) and reports.keys() == groups.keys()
    for row in [*nodes.values(), *edges.values()]:
        assert row['text_unit_ids'] and set(row['text_unit_ids']) <= units.keys()
    for edge in edges.values():
        assert edge['source'] in names and edge['target'] in names and edge['source'] != edge['target']
    for k, c in groups.items():
        assert set(c['entity_ids']) <= nodes.keys() and set(c['relationship_ids']) <= edges.keys()
        assert c['text_unit_ids'] and set(c['text_unit_ids']) <= units.keys()
        if c['parent'] != -1:
            parent = groups['C%04d' % c['parent']]
            assert c['community'] in parent['children']
            assert set(c['entity_ids']) <= set(parent['entity_ids'])
        for f in reports[k]['findings']:
            ids = set(re.findall(r'\[(P\d{3})\]', f['explanation']))
            assert ids and ids <= set(c['text_unit_ids'])
    assert {p for c in groups.values() for p in c['text_unit_ids']} == set(units)
    root_ids = [e for c in groups.values() if c['level']==0 for e in c['entity_ids']]
    assert len(root_ids) == len(set(root_ids))
    assert set(root_ids) == {i for i,e in nodes.items() if e['degree'] > 0}


def save_vectors(folder, weights, tokenizer, tables):
    import numpy as np
    import onnxruntime as ort

    opt = ort.SessionOptions()
    opt.intra_op_num_threads = 4
    session = ort.InferenceSession(str(weights/'model_quantized.onnx'), sess_options=opt,
                                   providers=['CPUExecutionProvider'])
    tokenizer.enable_padding()
    tokenizer.enable_truncation(max_length=512)
    fields = {'input_ids': 'ids', 'attention_mask': 'attention_mask', 'token_type_ids': 'type_ids'}
    vectors = {}
    for name, ids, texts in tables:
        parts = []
        order = sorted(range(len(texts)), key=lambda i:len(texts[i]))
        for i in range(0, len(texts), 24):
            batch = tokenizer.encode_batch([texts[j] for j in order[i:i+24]])
            feed = {x.name:np.array([getattr(b, fields[x.name]) for b in batch], dtype=np.int64)
                    for x in session.get_inputs()}
            parts.append(session.run(None, feed)[0][:,0,:])
        matrix = np.concatenate(parts)[np.argsort(order)]
        matrix /= np.linalg.norm(matrix, axis=1, keepdims=True)
        assert matrix.shape == (len(ids),384) and np.isfinite(matrix).all()
        vectors[name+'_ids'] = np.asarray(ids)
        vectors[name] = matrix
        print(name, matrix.shape, flush=True)
    np.savez_compressed(folder/'vectors.npz', **vectors)


def usage(folder):
    result = {}
    for kind, prefix in [('extract','P'),('report','C')]:
        rows = [read(p) for p in sorted((folder/'cache').glob(prefix+'*.json'))]
        # These prices cover this dated Sunday run only. Reprice future runs separately.
        dates = sorted({parsedate_to_datetime(r['date']).date().isoformat() for r in rows})
        cached, miss, output = (sum(r['usage'][k] for r in rows) for k in
                                ('prompt_cache_hit_tokens','prompt_cache_miss_tokens','completion_tokens'))
        total = sum(r['usage']['total_tokens'] for r in rows)
        assert cached+miss+output == total
        result[kind] = dict(calls=len(rows), dates_utc=dates, cached=cached, miss=miss, output=output,
                            total=total, median_s=median(r['seconds'] for r in rows),
                            cny_est=round((cached*.02+miss+output*4)/1e6,8) if dates==['2026-12-13'] else None)
    return result


def main():
    from graphrag.data_model import schemas
    import pandas as pd
    from tokenizers import Tokenizer
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--weights', type=Path, required=True)
    args = parser.parse_args()
    base = args.out
    data, units, graph, reports = [read(base/(name+'.json')) for name in
                                    ('extraction','units','graph','reports')]
    validate(data,units,graph,reports)
    out = base/'output'
    out.mkdir(exist_ok=True)
    tokenizer = Tokenizer.from_file(str(args.weights/'tokenizer.json'))
    reports = reports['reports']
    nodes, edges, communities = [graph[k] for k in ('entities','relationships','communities')]
    refs = defaultdict(lambda: defaultdict(list))
    for kind, rows in [('entity_ids',nodes), ('relationship_ids',edges)]:
        for row in rows:
            for pid in row['text_unit_ids']:
                refs[pid][kind].append(row['id'])
    texts = [dict(id=pid, human_readable_id=i, text=u['original'], document_id='course-guide',
                  n_tokens=len(tokenizer.encode(u['original'],add_special_tokens=False).ids),
                  entity_ids=refs[pid]['entity_ids'], relationship_ids=refs[pid]['relationship_ids'],
                  covariate_ids=[]) for i,(pid,u) in enumerate(sorted(units.items()))]
    docs = [dict(id='course-guide', human_readable_id=0, title='CSC5051 Final Project Guide',
                 text='\n\n'.join(u['text'] for u in texts), text_unit_ids=list(sorted(units)),
                 creation_date='2026-11-13', raw_data='csc5051-guide-v1')]
    for name, rows in [('entities',nodes),('relationships',edges),('communities',communities),
                       ('community_reports',reports),('text_units',texts),('documents',docs)]:
        cols = getattr(schemas,name.upper()+'_FINAL_COLUMNS')
        frame = pd.DataFrame(rows)[cols]
        file = out/(name+'.parquet')
        frame.to_parquet(file,index=False)
        assert len(pd.read_parquet(file)) == len(rows)
    lines = ['# Community reports · csc5051-guide-v1', '']
    for r in reports:
        lines.append('## {id} · Level {level} · {size} entities'.format(**r))
        lines.append('##'+r['full_content'].replace('\n## ', '\n#### '))
        lines.append('')
    (out/'community-reports.md').write_text('\n\n'.join(lines),encoding='utf8')
    from rag.graph_api import encode
    template = (Path(__file__).resolve().parents[1]/'docs/graph-view.template.html').read_text(encoding='utf8')
    payload = encode(dict(graph=graph, units=units, reports=reports)).replace('<', r'\u003c')
    (out/'explorer.html').write_text(template.replace('__DATA__', payload),encoding='utf8')
    stats = dict(usage=usage(base), entities=len(nodes), relationships=len(edges),
                 communities=len(communities), levels=dict(Counter(c['level'] for c in communities)),
                 findings=sum(len(r['findings']) for r in reports),
                 cited_passages=len({p for r in reports for p in r['cited']}),
                 isolates=sum(not e['degree'] for e in nodes))
    save(out/'stats.json',stats)
    print(stats,flush=True)
    def table(name,rows,field):
        return name,[r['id'] for r in rows],[field(r) for r in rows]
    save_vectors(out,args.weights,tokenizer,[
        table('entities',nodes,lambda r:r['title']+': '+r['description']),
        table('text_units',texts,lambda r:r['text']),
        table('community_reports',reports,lambda r:r['full_content'])])


if __name__ == '__main__':
    main()
