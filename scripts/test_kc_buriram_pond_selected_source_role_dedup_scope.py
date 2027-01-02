import json,unittest
from pathlib import Path
from analyze_kc_buriram_pond_selected_source_role_dedup_scope import result
class Comparator(unittest.TestCase):
    def test_exact(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_selected_source_role_dedup_scope_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_asset_association"])
        self.assertIsNone(f["actual_site_water"])
        self.assertIsNone(f["province_total_planned_count_independently_summed"])
        self.assertIsNone(f["peace_efficacy"])
