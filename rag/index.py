"""Two inverted indexes, both stdlib-only and deterministic.

``BM25Index``
    Classic lexical ranking over tokens from :mod:`rag.text` (stemmed Latin words
    + Chinese bigrams).  Strong when the question and the passage share wording.

``CharNgramIndex``
    TF-IDF cosine over character 3-grams of a space-stripped stream.  It has no
    notion of words, so it survives morphology, hyphenation, spacing and small
    typos, and it is the reason the ensemble is worth building at all: the two
    retrievers fail on different questions.

Both indexes are built once per corpus and reused across questions, which is why
the pipeline can afford to call them several times per query.
"""

from __future__ import annotations

import math
from collections import Counter, defaultdict

from rag.text import char_ngrams, expand_text, expand_query_tokens, tokenize


class BM25Index:
    def __init__(self, docs: list[tuple[str, str]], k1: float = 1.5, b: float = 0.75):
        """``docs`` is [(doc_id, text)] in a stable order."""
        self.k1 = k1
        self.b = b
        self.doc_ids = [doc_id for doc_id, _ in docs]
        self.doc_len: list[int] = []
        self.tf: list[Counter] = []
        self.postings: dict[str, list[int]] = defaultdict(list)
        self._expand = True

        for doc_id, text in docs:
            tokens = tokenize(text)
            counts = Counter(tokens)
            self.tf.append(counts)
            self.doc_len.append(len(tokens))
            for term in counts:
                self.postings[term].append(len(self.tf) - 1)

        n = len(self.tf)
        self.avg_len = (sum(self.doc_len) / n) if n else 0.0
        self.idf: dict[str, float] = {}
        for term, docs_idx in self.postings.items():
            df = len(docs_idx)
            self.idf[term] = math.log(1 + (n - df + 0.5) / (df + 0.5))

    # -- query ------------------------------------------------------------ #
    def query_tokens(self, query: str) -> list[str]:
        tokens = tokenize(query)
        return expand_query_tokens(tokens, query) if self._expand else tokens

    def search(self, query: str, k: int = 5) -> list[tuple[int, float]]:
        q_tokens = self.query_tokens(query)
        if not q_tokens:
            return []
        weight = Counter(q_tokens)
        scores: dict[int, float] = defaultdict(float)
        for term, q_tf in weight.items():
            docs_idx = self.postings.get(term)
            if not docs_idx:
                continue
            idf = self.idf[term]
            for idx in docs_idx:
                freq = self.tf[idx].get(term, 0)
                denom = freq + self.k1 * (1 - self.b + self.b * self.doc_len[idx] / (self.avg_len or 1))
                scores[idx] += idf * freq * (self.k1 + 1) / denom * min(q_tf, 3)
        ranked = sorted(scores.items(), key=lambda kv: (-kv[1], self.doc_ids[kv[0]]))
        return ranked[:k]

    @property
    def stats(self) -> dict:
        return {"n_docs": len(self.doc_ids), "n_terms": len(self.postings),
                "avg_doc_len": round(self.avg_len, 1)}


class CharNgramIndex:
    def __init__(self, docs: list[tuple[str, str]], n: int = 3):
        self.n = n
        self.doc_ids = [doc_id for doc_id, _ in docs]
        self.postings: dict[str, list[tuple[int, int]]] = defaultdict(list)
        self.doc_norm: list[float] = []
        df: Counter = Counter()
        doc_counts: list[Counter] = []

        for idx, (_, text) in enumerate(docs):
            grams = Counter(char_ngrams(expand_text(text), n))
            doc_counts.append(grams)
            for gram in grams:
                df[gram] += 1

        n_docs = len(docs)
        idf = {gram: math.log((1 + n_docs) / (1 + freq)) + 1.0 for gram, freq in df.items()}
        for idx, grams in enumerate(doc_counts):
            norm = 0.0
            for gram, freq in grams.items():
                weight = (1 + math.log(freq)) * idf[gram]
                self.postings[gram].append((idx, weight))
                norm += weight * weight
            self.doc_norm.append(math.sqrt(norm) or 1.0)
        self.idf = idf

    def search(self, query: str, k: int = 5) -> list[tuple[int, float]]:
        grams = Counter(char_ngrams(expand_text(query), self.n))
        if not grams:
            return []
        q_norm = 0.0
        weighted: dict[str, int] = {}
        for gram, freq in grams.items():
            weight = (1 + math.log(freq)) * self.idf.get(gram, 1.0)
            weighted[gram] = weight
            q_norm += weight * weight
        q_norm = math.sqrt(q_norm) or 1.0
        scores: dict[int, float] = defaultdict(float)
        for gram, weight in weighted.items():
            for idx, doc_weight in self.postings.get(gram, ()):  # noqa: B905
                scores[idx] += weight * doc_weight
        ranked = [(idx, score / (self.doc_norm[idx] * q_norm))
                  for idx, score in scores.items() if score > 0]
        ranked.sort(key=lambda kv: (-kv[1], self.doc_ids[kv[0]]))
        return ranked[:k]

    @property
    def stats(self) -> dict:
        return {"n_docs": len(self.doc_ids), "n_grams": len(self.postings), "n": self.n}
