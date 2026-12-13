"""Small deterministic graph fixtures exercise the pilot without optional packages."""

import unittest
from types import SimpleNamespace
from unittest.mock import patch

from rag.corpus import load_corpus
from rag.graphrag_index import PassageGraph
from rag.retrievers import RetrieverSet


class GraphPilotTests(unittest.TestCase):
    def test_one_hop_and_no_match(self):
        sources = {"POSTER": ["P001"], "DEADLINE": ["P002", "P003"], "DATE": ["P004"]}
        edges = [
            SimpleNamespace(source="POSTER", target="DEADLINE", weight=2),
            SimpleNamespace(source="POSTER", target="DATE", weight=1),
        ]
        graph = PassageGraph(sources, edges)
        self.assertEqual(graph.search("xyzabc", 5), [])
        self.assertEqual([pid for pid, _ in graph.search("poster", 3)], ["P001", "P002", "P003"])
        self.assertEqual(graph.stats, {"phrases": 3, "edges": 2, "covered_passages": 4})

    def test_returns_original_passage_and_reuses_index(self):
        corpus = load_corpus()
        graph = PassageGraph({"POSTER": ["P022"]}, [])
        retrievers = RetrieverSet(corpus)
        with patch.object(PassageGraph, "build", return_value=graph) as build:
            first = retrievers.get("graphrag")
            self.assertIs(first, retrievers.get("graphrag"))
            build.assert_called_once_with(corpus)
        hit = first.search("poster", k=1)[0]
        self.assertIs(hit.passage, corpus.get("P022"))
        self.assertEqual((hit.retriever, hit.rank), ("graphrag", 1))

    def test_rejects_unknown_passage_id(self):
        nodes = SimpleNamespace(itertuples=lambda: [SimpleNamespace(title="POSTER", text_unit_ids=["X"])])
        with patch("rag.graphrag_index.extract_graph", return_value=(nodes, None)):
            with self.assertRaisesRegex(ValueError, "frozen passage IDs"):
                PassageGraph.build(load_corpus())
