import json,unittest
from pathlib import Path
from analyze_mof_evidence_reference import analyze
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class MOFEvidenceTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'mof_water_evidence_reference.json').read_text())
    def test_reference(self):
        r=analyze(self.d)
        self.assertEqual(r['MOF801_lab_g_kg_cycle'],'141.8')
        self.assertEqual(r['MOF801_field_g_kg_cycle'],'100.0')
        self.assertEqual(r['field_to_lab_pct_for_reported_example'],'70.5')
        self.assertIsNone(r['actual_KC_yield'])
    def test_actual(self):
        self.d['actual']['kc_supply_l_day']=1000
        with self.assertRaisesRegex(ValueError,'actual data'):analyze(self.d)
    def test_zero_mass(self):
        self.d['mof801']['sorbent_mass_kg']='0'
        with self.assertRaisesRegex(ValueError,'invalid reported'):analyze(self.d)
    def test_units(self):
        self.d['mof303']['unit']='liters'
        with self.assertRaisesRegex(ValueError,'unit boundaries'):analyze(self.d)
