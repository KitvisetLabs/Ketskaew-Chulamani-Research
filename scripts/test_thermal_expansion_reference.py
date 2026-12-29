import json,unittest
from pathlib import Path
from analyze_thermal_expansion_reference import analyze,normalize
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class ExpansionTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'thermal_expansion_reference.json').read_text())
    def test_coefficients(self):
        r=analyze(self.d)
        self.assertEqual(r['reference'],{'glass_mm_m_C':'0.0083','pc_mm_m_C':'0.0650','reference_coefficient_ratio':'7.83'})
        self.assertIsNone(r['actual_joint_clearance'])
        self.assertFalse(r['construction_approved'])
    def test_wrong_units(self):
        with self.assertRaisesRegex(ValueError,'unsupported'):normalize({'coefficient':'0.065','unit':'mm/C'})
    def test_invalid(self):
        with self.assertRaisesRegex(ValueError,'invalid'):normalize({'coefficient':'0','unit':'mm/m/C'})
    def test_fake_assembly(self):
        self.d['actual']['joint_clearance']=2
        with self.assertRaisesRegex(ValueError,'assembly'):analyze(self.d)
