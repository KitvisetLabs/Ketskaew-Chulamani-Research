import json,unittest
from pathlib import Path
from analyze_access_evidence_screen import analyze,missing
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class AccessTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'access_evidence_screen.json').read_text())
    def test_results(self):
        r=analyze(self.d)
        self.assertEqual(r['toy_unreachable_targets']['missing_view_edge'],['exit','service','view'])
        self.assertEqual(r['toy_unreachable_targets']['alternate_view_edge'],[])
        self.assertFalse(r['actual_accessibility_approved'])
    def test_unknown_flag(self):
        with self.assertRaisesRegex(ValueError,'flag'):missing(['a','b'],'a',['b'],[['a','b','true']])
    def test_invalid_node(self):
        with self.assertRaisesRegex(ValueError,'node'):missing(['a'],'a',['b'],[])
    def test_actual_applicability(self):
        self.d['actual_applicable_rules_confirmed']=True
        with self.assertRaisesRegex(ValueError,'applicability'):analyze(self.d)
    def test_fake_approval(self):
        self.d['requirements'][0]['approved']=True
        with self.assertRaisesRegex(ValueError,'evidence'):analyze(self.d)
