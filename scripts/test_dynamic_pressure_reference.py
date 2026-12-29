import json,unittest
from pathlib import Path
from analyze_dynamic_pressure_reference import analyze,q
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class PressureTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'dynamic_pressure_reference.json').read_text())
    def test_reference(self):
        r=analyze(self.d)
        self.assertEqual(r['synthetic_q_pa'],['15.0','60.0',None])
        self.assertIsNone(r['actual_building_pressure'])
    def test_invalid_speed(self):
        with self.assertRaisesRegex(ValueError,'invalid'):q(-1,1.2)
    def test_unknown_density(self):
        self.assertIsNone(q(5,None))
    def test_actual(self):
        self.d['actual']['site_design_wind']=10
        with self.assertRaisesRegex(ValueError,'unverified'):analyze(self.d)
