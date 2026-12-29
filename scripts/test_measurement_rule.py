import json,unittest
from pathlib import Path
from analyze_measurement_rule import analyze,takeoff
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class MeasurementTest(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((BASE/'measurement_rule_fixture.json').read_text())
        self.reg=json.loads((BASE/'concept_object_register.json').read_text())
    def test_results(self):
        r=analyze(self.d,self.reg)
        self.assertEqual(r['toy_results']['T2']['adjusted'],'6.60')
        self.assertIsNone(r['actual_takeoff'])
        self.assertEqual(r['toy_results']['T4'],'invalid')
    def test_missing_not_zero(self):
        self.assertIsNone(takeoff(self.d['cases'][2]))
    def test_fractional_count(self):
        c=self.d['cases'][0]
        c['quantity']='0.5'
        self.assertEqual(takeoff(c),'invalid')
    def test_unreviewed_area(self):
        self.reg['objects'][0]['area_m2']=10
        with self.assertRaisesRegex(ValueError,'actual drawing'):analyze(self.d,self.reg)
    def test_unverified_allowance(self):
        self.d['actual']['procurement_allowance']=0.1
        with self.assertRaisesRegex(ValueError,'actual data'):analyze(self.d,self.reg)
