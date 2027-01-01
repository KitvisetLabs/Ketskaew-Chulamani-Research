import json,unittest
from analyze_kc_temporal_information_cost_refinement import P,analyze
class TestScope(unittest.TestCase):
    def test_fee(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual(r,d["expected"])
        self.assertEqual(r["worst_best_by_fee"]["full"],["1/2","1/4","1/4","0"])
        self.assertFalse(r["refines_base"]["crossed"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
