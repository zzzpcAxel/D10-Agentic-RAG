"""Supplement checks without model packages, keys or API access."""
import unittest
from pathlib import Path

from rag.graph_api import read, digest
from scripts.graph_holdout import METHODS, questions, QUESTIONS
from scripts.score_graph_holdout import covers, paired, score


class HoldoutGraphTests(unittest.TestCase):
    def test_no_labels(self):
        items = questions()
        self.assertEqual(len({x['question_id'] for x in items}),40)
        self.assertTrue(all(set(x)=={'question_id','question'} for x in items))

    def test_joint_and_alternative(self):
        point=dict(passage_ids=['P022','P024'])
        q=dict(expected_points=[point])
        self.assertTrue(covers(q,{'P022'}))
        point['require_all_passages']=True
        self.assertFalse(covers(q,{'P022'}))
        self.assertTrue(covers(q,{'P022','P024'}))

    def test_paired(self):
        self.assertEqual(paired({'a':True},{'a':True})['exact_p'],1)
        self.assertEqual(paired(dict.fromkeys(range(5),False),dict.fromkeys(range(5),True))['exact_p'],.0625)
        with self.assertRaises(ValueError):
            paired({'a':True},{'b':True})

    def test_archived_scores(self):
        base=Path(__file__).resolve().parents[1]/'eval/graph-stage4'
        if not base.exists():
            self.skipTest('Supplement archive missing')
        saved=read(base/'scores.json')
        self.assertEqual(score(base),saved)
        self.assertEqual(read(base/'manifest.json')['dataset'],QUESTIONS)
        self.assertEqual(set(saved['runs']),set(METHODS))
        self.assertTrue(all(len(r['questions'])==40 for r in saved['runs'].values()))
        for r in read(base/'audit.json'):
            record=read(base/'runs'/(r['id']+'-'+r['method']+'.json'))
            self.assertEqual(r['answer'],record['answer'])
            self.assertEqual(r['anchor'],digest(record))
