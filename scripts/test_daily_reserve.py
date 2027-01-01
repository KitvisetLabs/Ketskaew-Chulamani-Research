import json,unittest
from pathlib import Path
from analyze_daily_reserve import analyze
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class ReserveTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'daily_reserve_fixture.json').read_text())
    def test_balance(self):
        r=analyze(self.d)
        self.assertEqual(r['totals']['end_l'],40)
        self.assertEqual(r['totals']['unmet_l'],10)
        self.assertEqual(r['totals']['overflow_accounting_l'],20)
        self.assertIsNone(r['actual_storage_capacity_l'])
    def test_recirculation_separate(self):
        self.d['scenario']['days'][0]['gross_recirculation_l']+=100
        self.d['scenario']['expected_totals']['gross_recirculation_l']+=100
        self.assertEqual(analyze(self.d)['totals']['end_l'],40)
    def test_invalid(self):
        self.d['scenario']['days'][0]['awh_l']=-1
        with self.assertRaisesRegex(ValueError,'invalid'):analyze(self.d)
    def test_actual(self):
        self.d['actual']['storage_capacity_l']=100
        with self.assertRaisesRegex(ValueError,'actual evidence'):analyze(self.d)
    def test_initial(self):
        self.d['scenario']['initial_l']=101
        with self.assertRaisesRegex(ValueError,'capacity'):analyze(self.d)
