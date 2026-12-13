"""Regression checks for saved development runs. No API or ONNX required."""
import hashlib
import unittest

from rag.graph_api import read
from rag.graph_query import ROOT
from scripts.score_graph_dev import score, assess


class GraphDevTests(unittest.TestCase):
    def test_unseen_reference_is_not_credit(self):
        r=dict(visible_ids=['P022'],citations=[dict(passage_id='P023')],abstained=False)
        result=assess(dict(support_ids=['P023']),r)
        self.assertFalse(result['cited'])
        self.assertEqual(result['unseen'],['P023'])

    def test_unanswerable_requires_empty_citations(self):
        r=dict(visible_ids=['P022'],citations=[dict(passage_id='P022')],abstained=True)
        self.assertFalse(assess(dict(support_ids=[]),r)['refused'])

    def test_paired_dev_snapshot(self):
        path=ROOT/'eval/graph-stage3'
        if not path.exists():
            self.skipTest('Dev snapshot not installed')
        result=score(path)
        self.assertEqual(result,read(path/'scores.json'))
        audit=read(path/'audit.json')
        self.assertEqual(len(audit),108)
        self.assertEqual(len({(r['id'],r['method']) for r in audit}),108)
        for r in audit:
            file=path/'runs'/f"{r['id']}-{r['method']}.json"
            self.assertEqual(r['anchor'],hashlib.sha256(file.read_bytes()).hexdigest())
            self.assertEqual(read(file)['answer'],r['answer'])
        self.assertEqual(sum(row['summary']['requests'] for row in result.values()),269)
