import json
import unittest
from pathlib import Path
from validate_requirement_cost_trace import report,subtotal
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class TraceTest(unittest.TestCase):
    def setUp(self):
        self.sheet=json.loads((BASE/'construction_sheet.json').read_text())
        self.study=json.loads((BASE/'requirement_cost_trace.json').read_text())
    def test_report(self):
        r=report(self.sheet,self.study)
        self.assertEqual((r['requirements'],r['lanes'],r['inputs_covered']), (10,8,22))
        self.assertEqual(len(r['blocked_or_unreviewed']),10)
        self.assertIsNone(r['actual_subtotal_thb'])
        self.assertEqual(r['synthetic_subtotal_thb'],'90')
        self.assertFalse(r['construction_approved'])
    def test_missing_requirement(self):
        self.study['requirements'].pop()
        with self.assertRaisesRegex(ValueError,'requirements coverage'):
            report(self.sheet,self.study)
    def test_missing_cost(self):
        self.assertIsNone(subtotal(self.study['cost_template']))
    def test_negative(self):
        with self.assertRaisesRegex(ValueError,'invalid'):
            subtotal([{'quantity':-1,'unit':'example','unit_rate_thb':3}])
    def test_unfounded_total(self):
        self.study['actual_total_thb']=0
        with self.assertRaisesRegex(ValueError,'actual cost'):
            report(self.sheet,self.study)
    def test_peace_gate(self):
        self.study['peace_gate']['reviewed']=True
        with self.assertRaisesRegex(ValueError,'scope'):
            report(self.sheet,self.study)
