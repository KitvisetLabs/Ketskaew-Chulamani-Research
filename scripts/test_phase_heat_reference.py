import json,unittest
from decimal import Decimal
from pathlib import Path
from analyze_phase_heat_reference import analyze,heat
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class PhaseHeatTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'phase_heat_reference.json').read_text())
    def test_reference(self):
        r=analyze(self.d)
        self.assertEqual(r['reference_heat_kj_mol'],'44.004')
        self.assertEqual(r['phase_heat_kwh_for_nominal_kg']['50'],'33.925')
        self.assertIsNone(r['actual_process_energy'])
    def test_negative(self):
        with self.assertRaisesRegex(ValueError,'mass'):heat('-1',Decimal('2442'))
    def test_no_actual(self):
        self.d['actual']['electricity_kwh_day']=1
        with self.assertRaisesRegex(ValueError,'actual data'):analyze(self.d)
    def test_reference_temp(self):
        self.d['reference']['temperature_k']='300'
        with self.assertRaisesRegex(ValueError,'reference state'):analyze(self.d)
    def test_nominal_zero(self):
        self.assertEqual(heat('0',Decimal('2442')),0)
