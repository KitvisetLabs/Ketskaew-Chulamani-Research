import json
import unittest
from pathlib import Path
from validate_evidence_request_plan import analyze,metadata_complete
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'02-Design-and-Architecture/pre_feasibility'
class RequestTest(unittest.TestCase):
    def setUp(self):
        self.s=json.loads((BASE/'construction_sheet.json').read_text())
        self.d=json.loads((ROOT/'datasets/m2-site-baseline/indicator_dictionary.json').read_text())
        self.p=json.loads((BASE/'evidence_request_plan.json').read_text())
    def test_report(self):
        r=analyze(self.s,self.d,self.p)
        self.assertEqual((r['requests'],r['indicators_linked'],r['received']),(22,14,0))
        self.assertFalse(r['construction_approved'])
        self.assertEqual(sum(r['requests_by_earliest_screen'].values()),22)
    def test_coverage(self):
        self.p['requests'].pop()
        with self.assertRaisesRegex(ValueError,'input coverage'):
            analyze(self.s,self.d,self.p)
    def test_duplicate_indicator(self):
        self.p['requests'][0]['indicator_ids'][0]='site_longitude'
        with self.assertRaisesRegex(ValueError,'indicator coverage'):
            analyze(self.s,self.d,self.p)
    def test_unverified_receipt(self):
        self.p['requests'][0]['actual_received']=True
        with self.assertRaisesRegex(ValueError,'not received'):
            analyze(self.s,self.d,self.p)
    def test_metadata(self):
        fields=self.p['mandatory_metadata']
        sample={k:'synthetic example' for k in fields}
        self.assertTrue(metadata_complete(fields,sample))
        for k in fields:
            self.assertFalse(metadata_complete(fields,{**sample,k:''}))
