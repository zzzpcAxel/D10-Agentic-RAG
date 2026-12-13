"""GraphRAG 3.3 query adapters for the immutable stage-two index."""
from collections import defaultdict
import hashlib
from pathlib import Path
from types import SimpleNamespace

from rag.graph_api import read
from rag.types import Hit

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / 'eval/graph-stage2'
LOCAL_PARAMS = dict(max_context_tokens=6000, text_unit_prop=.5, community_prop=.25,
                    top_k_mapped_entities=5, top_k_relationships=10)
GLOBAL_PARAMS = dict(use_community_summary=False, include_community_weight=False,
                     include_community_rank=True, shuffle_data=False, max_context_tokens=14000)


class Encoder:
    """Use the same CPU BGE model, CLS and normalization as the stored matrix."""
    def __init__(self, folder):
        import numpy as np
        import onnxruntime as ort
        from tokenizers import Tokenizer
        self.np = np
        self.tokenizer = Tokenizer.from_file(str(folder/'tokenizer.json'))
        opt = ort.SessionOptions()
        opt.intra_op_num_threads = 2
        self.session = ort.InferenceSession(str(folder/'model_quantized.onnx'), sess_options=opt,
                                           providers=['CPUExecutionProvider'])
        vectors = np.load(INDEX/'output/vectors.npz', allow_pickle=False)
        self.ids = vectors['entities_ids']
        self.matrix = vectors['entities']

    def encode(self, text):
        return self.tokenizer.encode(text, add_special_tokens=False).ids

    def num_tokens(self, text):
        return len(self.encode(text))

    def embedding(self, input):
        x = self.tokenizer.encode('Represent this sentence for searching relevant passages: '+input[0])
        cols = {'input_ids':x.ids, 'attention_mask':x.attention_mask, 'token_type_ids':x.type_ids}
        feeds = {i.name:self.np.asarray([cols[i.name]],dtype=self.np.int64)
                 for i in self.session.get_inputs()}
        vec = self.session.run(None, feeds)[0][0,0,:]
        return SimpleNamespace(first_embedding=vec/self.np.linalg.norm(vec))

    def similarity_search_by_text(self, text, text_embedder, k):
        # Exact cosine for this 3,701-row matrix. A stable tie keeps index order.
        sim = self.np.einsum('ij,j->i',self.matrix,text_embedder(text))
        return [SimpleNamespace(document=SimpleNamespace(id=str(self.ids[i])),score=float(sim[i]))
                for i in self.np.argsort(-sim,kind='stable')[:k]]


def builders(corpus, weights):
    from graphrag.data_model.entity import Entity
    from graphrag.data_model.relationship import Relationship
    from graphrag.data_model.community_report import CommunityReport
    from graphrag.data_model.community import Community
    from graphrag.data_model.text_unit import TextUnit
    from graphrag.query.structured_search.local_search.mixed_context import LocalSearchMixedContext
    from graphrag.query.structured_search.global_search.community_context import GlobalCommunityContext

    hashes = read(INDEX/'sha256.json')
    for name in ['graph.json','units.json','reports.json','output/vectors.npz']:
        if hashlib.sha256((INDEX/name).read_bytes()).hexdigest()!=hashes[name]:
            raise ValueError('Corrupt graph input: '+name)
    for file, expected in {'tokenizer.json':'d241a60d5e8f04cc1b2b3e9ef7a4921b27bf526d9f6050ab90f9267a1f9e5c66',
                           'model_quantized.onnx':'6c9c6101a956d62dfb5e7190c538226c0c5bb9cb27b651234b6df063ee7dbfe4'}.items():
        if hashlib.sha256((weights/file).read_bytes()).hexdigest()!=expected:
            raise ValueError('Use stage-two BGE weights')
    if {p.passage_id:p.text for p in corpus.passages} != {
            key:v['original'] for key,v in read(INDEX/'units.json').items()}:
        raise ValueError('Graph and corpus differ')
    encoder = Encoder(weights)
    graph = read(INDEX/'graph.json')
    by_node, by_unit, links = defaultdict(list), defaultdict(list), defaultdict(list)
    groups = []
    for c in graph['communities']:
        for i in c['entity_ids']:
            by_node[i].append(c['id'])
        if not c['children']:
            groups.append(Community(id=c['id'],short_id=c['id'],title=c['title'],level=str(c['level']),
                                    parent=str(c['parent']),children=[],entity_ids=c['entity_ids']))
    leaf = {x.id for x in groups}
    reports = [CommunityReport(id=r['id'], short_id=r['id'], community_id=r['id'], title=r['title'],
                               summary=r['summary'], full_content=r['full_content'],rank=r['rank'])
               for r in read(INDEX/'reports.json')['reports']]
    nodes, edges = [], []
    for n in graph['entities']:
        for p in n['text_unit_ids']:
            by_unit[p].append(n['id'])
        nodes.append(Entity(id=n['id'], short_id=n['id'], title=n['title'], type=n['type'],
                            description=n['description'],community_ids=by_node[n['id']],
                            text_unit_ids=n['text_unit_ids'], rank=n['degree']))
    if list(encoder.ids) != [n.id for n in nodes]:
        raise ValueError('Embedding IDs do not match entities')
    for e in graph['relationships']:
        for p in e['text_unit_ids']:
            links[p].append(e['id'])
        edges.append(Relationship(id=e['id'], short_id=e['id'], source=e['source'],target=e['target'],
                                  description=e['description'],weight=e['weight'],rank=e['combined_degree'],
                                  text_unit_ids=e['text_unit_ids']))
    units = [TextUnit(id=p.passage_id,short_id=p.passage_id,text=p.text,entity_ids=by_unit[p.passage_id],
                      relationship_ids=links[p.passage_id]) for p in corpus.passages]
    local = LocalSearchMixedContext(entities=nodes, entity_text_embeddings=encoder, text_embedder=encoder,
                                    text_units=units,community_reports=reports,relationships=edges,
                                    tokenizer=encoder)
    aggregate = GlobalCommunityContext(community_reports=[r for r in reports if r.id in leaf],
                                       communities=groups,tokenizer=encoder)
    return encoder, local, aggregate


def sources(records):
    frame = records.get('sources')
    if frame is None or frame.empty:
        return []
    return [str(x) for x in frame['id']]


class LocalRetriever:
    name = 'local'
    build_ms = 0
    def __init__(self, corpus, context):
        self.corpus = corpus
        self.context = context

    def search(self, query, k):
        ctx = self.context.build_context(query=query, **LOCAL_PARAMS)
        ids = sources(ctx.context_records)
        return [Hit(self.corpus.get(pid),score=1/i,rank=i,retriever=self.name)
                for i,pid in enumerate(ids[:k],1)]
