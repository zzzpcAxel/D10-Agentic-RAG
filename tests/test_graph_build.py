"""No API calls or optional graph libraries are needed for these regression tests."""
import json
import unittest
from pathlib import Path
from types import SimpleNamespace

from rag.corpus import load_corpus
from rag.graph_compile import check_report
from scripts.build_graph import canonical, units


class GraphBuildTests(unittest.TestCase):
    def test_month_aliases(self):
        for date in ['Nov. 20', 'Nov 20th', 'november 20']:
            self.assertEqual(canonical(date), 'NOVEMBER 20')
        self.assertEqual(canonical('NOVEL 20'), 'NOVEL 20')
        self.assertNotEqual(canonical('Nov. 20'), canonical('Nov. 21'))

    def test_faq_context(self):
        data = units(load_corpus())
        self.assertNotIn('Is a position paper', data['P360']['text'])
        self.assertIn('Is a position paper', data['P360']['original'])
        self.assertIn('falsifiable claim', data['P361']['text'])
        for i in range(361,365):
            self.assertEqual(data[f'P{i}']['sources'], [f'P{i-1}', f'P{i}'])
            self.assertFalse(data[f'P{i}']['text'].endswith('?'))

    def test_hardware_name_is_not_a_citation(self):
        def valid(line):
            report = SimpleNamespace(title='GPU',summary='P100',rating=5,
                model_dump_json=lambda: json.dumps(line), findings=[
                    SimpleNamespace(summary='GPU',explanation=line)])
            return check_report(report, {'P351'})
        self.assertTrue(valid('T4/P100 sessions [P351].'))
        self.assertFalse(valid('T4/P100 sessions [P351][P100].'))
        self.assertFalse(valid('T4/P100 sessions.'))

    def test_frozen_graph(self):
        folder = Path(__file__).resolve().parents[1]/'eval'/'graph-stage2'
        if not folder.exists():
            self.skipTest('Stage two snapshot absent')
        def read(name):
            return json.loads((folder/(name+'.json')).read_text(encoding='utf-8'))
        from scripts.export_graph import validate
        graph, reports, raw = read('graph'),read('reports'),read('extraction')
        validate(raw, units(load_corpus()), graph, reports)
        day = [e for e in graph['entities'] if e['title']=='NOVEMBER 20']
        self.assertEqual(len(day),1)
        self.assertTrue({'P022','P355'} <= set(day[0]['text_unit_ids']))
        self.assertNotIn('position paper', json.dumps(raw['P360']).lower())
        self.assertIn('falsifiable claim', json.dumps(raw['P361']).lower())
        self.assertIn('at least one measurement', json.dumps(raw['P361']).lower())
        self.assertIn('matched latency where possible', json.dumps(raw['P210']).lower())
        for pid in ['P026','P364']:
            public = [r for r in raw[pid]['relations'] if 'made public after' in r['description'].lower()]
            self.assertTrue(public)
            for r in public:
                self.assertRegex(r['description'].lower(), r'\b(unless|if)\b')
