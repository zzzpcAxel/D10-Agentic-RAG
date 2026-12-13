"""Retriever objects: one interface, several ranking signals.

A retriever answers "give me the top-k passages for this text".  It does not know
about query planning or fusion -- that keeps the ensemble honest: adding a
retriever cannot change what the others return.

``RetrieverSet`` owns the corpus-to-index mapping so an index is built once and
reused by every config and every question in an experiment.
"""

from __future__ import annotations

import time

from rag.corpus import Corpus
from rag.index import BM25Index, CharNgramIndex
from rag.text import tokenize
from rag.types import Hit


class Retriever:
    name = "base"

    def __init__(self, corpus: Corpus):
        self.corpus = corpus
        self.build_ms = 0.0
        self.docs_scored = 0

    def search(self, query: str, k: int) -> list[Hit]:
        raise NotImplementedError


class BM25Retriever(Retriever):
    """Keyword BM25 over stemmed words + Chinese bigrams, with glossary expansion."""

    name = "bm25"

    def __init__(self, corpus: Corpus):
        super().__init__(corpus)
        started = time.perf_counter()
        self.index = BM25Index([(p.passage_id, p.index_text) for p in corpus.passages])
        self.build_ms = (time.perf_counter() - started) * 1000.0

    def search(self, query: str, k: int) -> list[Hit]:
        ranked = self.index.search(query, k=k)
        self.docs_scored += len(self.corpus.passages)
        return [Hit(self.corpus.by_id[self.index.doc_ids[idx]], score, rank=i + 1, retriever=self.name)
                for i, (idx, score) in enumerate(ranked)]


class CharNgramRetriever(Retriever):
    """Fuzzy character 3-gram TF-IDF cosine: independent of tokenisation."""

    name = "char3"

    def __init__(self, corpus: Corpus):
        super().__init__(corpus)
        started = time.perf_counter()
        self.index = CharNgramIndex([(p.passage_id, p.index_text) for p in corpus.passages], n=3)
        self.build_ms = (time.perf_counter() - started) * 1000.0

    def search(self, query: str, k: int) -> list[Hit]:
        ranked = self.index.search(query, k=k)
        self.docs_scored += len(self.corpus.passages)
        return [Hit(self.corpus.by_id[self.index.doc_ids[idx]], score, rank=i + 1, retriever=self.name)
                for i, (idx, score) in enumerate(ranked)]


class SectionRetriever(Retriever):
    """Rank passages by the best-matching section heading, then whole passage.

    A cheap third opinion: questions about a topic ("regression suite") often
    name the section more precisely than any single sentence does.
    """

    name = "section"

    def __init__(self, corpus: Corpus):
        super().__init__(corpus)
        started = time.perf_counter()
        self.heading_index = BM25Index([(p.passage_id, p.section or p.passage_id)
                                        for p in corpus.passages])
        self.build_ms = (time.perf_counter() - started) * 1000.0

    def search(self, query: str, k: int) -> list[Hit]:
        ranked = self.heading_index.search(query, k=k)
        self.docs_scored += len(self.corpus.passages)
        return [Hit(self.corpus.by_id[self.heading_index.doc_ids[idx]], score, rank=i + 1,
                    retriever=self.name)
                for i, (idx, score) in enumerate(ranked)]


class GraphRetriever(Retriever):
    """Optional Microsoft GraphRAG noun graph, projected to frozen passage IDs."""

    name = "graphrag"

    def __init__(self, corpus: Corpus):
        super().__init__(corpus)
        from rag.graphrag_index import PassageGraph

        started = time.perf_counter()
        self.index = PassageGraph.build(corpus)
        self.build_ms = (time.perf_counter() - started) * 1000.0

    def search(self, query: str, k: int) -> list[Hit]:
        ranked = self.index.search(query, k)
        return [Hit(self.corpus.by_id[pid], score, rank=i, retriever=self.name)
                for i, (pid, score) in enumerate(ranked, start=1)]


RETRIEVER_TYPES: dict[str, type[Retriever]] = {
    "bm25": BM25Retriever,
    "char3": CharNgramRetriever,
    "section": SectionRetriever,
    "graphrag": GraphRetriever,
}


class RetrieverSet:
    """Lazily build and cache the retrievers a config asks for."""

    def __init__(self, corpus: Corpus):
        self.corpus = corpus
        self._cache: dict[str, Retriever] = {}
        self.build_log: list[dict] = []

    def get(self, name: str) -> Retriever:
        if name not in RETRIEVER_TYPES:
            raise KeyError(f"unknown retriever {name!r}; available: {sorted(RETRIEVER_TYPES)}")
        if name not in self._cache:
            retriever = RETRIEVER_TYPES[name](self.corpus)
            self._cache[name] = retriever
            self.build_log.append({"retriever": name,
                                   "build_ms": round(retriever.build_ms, 2)})
        return self._cache[name]

    def stats(self, name: str) -> dict:
        retriever = self.get(name)
        index = getattr(retriever, "index", None) or getattr(retriever, "heading_index")
        return {"retriever": name, **index.stats,
                "build_ms": round(retriever.build_ms, 2)}


def query_summary(query: str, limit: int = 6) -> list[str]:
    """Debug aid: what the index actually saw for a query."""
    return tokenize(query)[:limit]
