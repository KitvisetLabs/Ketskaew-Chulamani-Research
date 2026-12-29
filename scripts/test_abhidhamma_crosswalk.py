import json
import unittest
from pathlib import Path
from analyze_abhidhamma_crosswalk import analyze,compare
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class CrosswalkTest(unittest.TestCase):
    def setUp(self):
        self.r=json.loads((BASE/'construction_sheet.json').read_text())
        self.d=json.loads((BASE/'abhidhamma_research_crosswalk.json').read_text())
    def test_results(self):
        r=analyze(self.r,self.d)
        self.assertEqual((r['parent_lanes'],r['lane_and_sublane_records']),(8,10))
        self.assertFalse(r['construction_approved'])
        self.assertEqual(r['synthetic_access']['capacity_equal_split']['unmet'],80)
        self.assertEqual(r['synthetic_access']['capacity_proportional']['max_shortfall_rate_minus_min'],'2.5')
    def test_missing(self):
        self.d['lanes'].pop()
        with self.assertRaisesRegex(ValueError,'lane coverage'):
            analyze(self.r,self.d)
    def test_grounding(self):
        self.d['lanes'][0]['canon_source']['creator']=''
        with self.assertRaisesRegex(ValueError,'attribution'):
            analyze(self.r,self.d)
    def test_gate(self):
        self.d['lanes'][0]['gate_approved']=True
        with self.assertRaisesRegex(ValueError,'unverified'):
            analyze(self.r,self.d)
    def test_exceeds_capacity(self):
        s=self.d['synthetic_access']['scenarios'][1]
        s['available']=39
        self.assertEqual(compare(s),'invalid_exceeds_capacity')
    def test_no_actual_effect(self):
        self.d['actual_peace_effect']=0
        with self.assertRaisesRegex(ValueError,'actual site'):
            analyze(self.r,self.d)
