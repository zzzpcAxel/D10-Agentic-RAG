"""Use Microsoft's FastGraphRAG extraction step with a local passage ranker."""

import asyncio
from collections import defaultdict

from rag.index import BM25Index


class PassageUnits:
    """The graph builder reads an async table. Keep one unit per frozen passage."""

    def __init__(self, corpus):
        self.corpus = corpus

    async def length(self):
        return len(self.corpus)

    async def __aiter__(self):
        for passage in self.corpus.passages:
            yield {"id": passage.passage_id, "text": passage.text}


async def extract_graph(corpus):
    from graphrag.index.operations.build_noun_graph.build_noun_graph import build_noun_graph
    from graphrag.index.operations.build_noun_graph.np_extractors.regex_extractor import (
        RegexENNounPhraseExtractor,
    )
    from graphrag.index.operations.build_noun_graph.np_extractors.stop_words import EN_STOP_WORDS
    from graphrag_cache.memory_cache import MemoryCache

    extractor = RegexENNounPhraseExtractor(
        exclude_nouns=EN_STOP_WORDS, max_word_length=15, word_delimiter=" ",
    )
    return await build_noun_graph(
        PassageUnits(corpus), extractor, normalize_edge_weights=False, cache=MemoryCache(),
    )


class PassageGraph:
    """Seed phrase nodes with BM25 and propagate one step along co-occurrence edges."""

    @classmethod
    def build(cls, corpus):
        nodes, edges = asyncio.run(extract_graph(corpus))
        sources = {node.title: sorted(set(node.text_unit_ids)) for node in nodes.itertuples()}
        if not sources or any(not ids or not set(ids) <= corpus.by_id.keys() for ids in sources.values()):
            raise ValueError("Expected nonempty graph nodes linked to frozen passage IDs")
        return cls(sources, edges.itertuples())

    def __init__(self, sources, edges):
        self.sources = sources
        self.titles = sorted(sources)
        self.index = BM25Index([(title, title) for title in self.titles])
        neighbors = defaultdict(dict)
        for edge in edges:
            neighbors[edge.source][edge.target] = edge.weight
            neighbors[edge.target][edge.source] = edge.weight
        self.neighbors = {}
        for title, links in neighbors.items():
            total = sum(links.values())
            self.neighbors[title] = [(name, links[name] / total) for name in sorted(links)]
        self.stats = {
            "phrases": len(sources),
            "edges": sum(map(len, neighbors.values())) // 2,
            "covered_passages": len({pid for ids in sources.values() for pid in ids}),
        }

    def search(self, query, k):
        votes = defaultdict(float)
        for idx, score in self.index.search(query, k=5):
            title = self.titles[idx]
            links = self.neighbors.get(title, ())
            # Keep half the vote on the seed unless it has no neighbors.
            votes[title] += score / 2 if links else score
            for neighbor, fraction in links:
                votes[neighbor] += score * fraction / 2

        scores = defaultdict(float)
        for title, vote in votes.items():
            ids = self.sources[title]
            for pid in ids:
                scores[pid] += vote / len(ids)
        return sorted(scores.items(), key=lambda pair: (-pair[1], pair[0]))[:k]
