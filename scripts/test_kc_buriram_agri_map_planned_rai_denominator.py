import json,unittest
from pathlib import Path
from analyze_kc_buriram_agri_map_planned_rai_denominator import result
class Comparator(unittest.TestCase):
    def test_exact(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_agri_map_planned_rai_denominator_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_unique_rai"])
        self.assertIsNone(f["actual_rights"])
        self.assertIsNone(f["peace_efficacy"])
