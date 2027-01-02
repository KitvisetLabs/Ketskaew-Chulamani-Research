import json,unittest
from pathlib import Path
from analyze_kc_buriram_erosion_planned_unit_scope import result
class Comparator(unittest.TestCase):
    def test_exact(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_erosion_planned_unit_scope_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_unique_rai"])
        self.assertIsNone(f["actual_seedling_delivery"])
        self.assertIsNone(f["peace_efficacy"])
