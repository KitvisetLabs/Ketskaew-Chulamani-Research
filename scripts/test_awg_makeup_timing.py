import json,unittest
from pathlib import Path
from analyze_awg_makeup_timing import report,sim
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class TimingTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'awg_makeup_interface_timing.json').read_text())
    def test_result(self):
        r=report(self.d)['timing_comparison']
        self.assertEqual(r['supply_before_demand']['unmet_l'],10)
        self.assertEqual(r['demand_before_supply']['unmet_l'],30)
    def test_gross_loop_not_supply(self):
        self.d['scenario']['daily'][0]['gross_loop_l']=100000
        self.assertEqual(report(self.d)['timing_comparison']['demand_before_supply']['unmet_l'],30)
    def test_unknown_actual(self):
        self.d['actual']['capacity_l']=100
        with self.assertRaisesRegex(ValueError,'actual evidence'):report(self.d)
    def test_invalid(self):
        self.d['scenario']['daily'][0]['fresh_usable_l']=-1
        with self.assertRaisesRegex(ValueError,'invalid toy input'):report(self.d)
    def test_mode(self):
        with self.assertRaisesRegex(ValueError,'timing'):sim(self.d['scenario'],'unknown')
