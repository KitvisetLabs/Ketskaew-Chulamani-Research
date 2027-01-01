import json,unittest
from analyze_kc_temporal_uncertain_cost_common_allocations import P,analyze
class TestScope(unittest.TestCase):
    def test_common(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual([x["common_cap_best"] for x in r],["1/4","1/2","1/2"])
        self.assertEqual([x["common_exact_best"] for x in r],[None,None,"1/2"])
        self.assertEqual([x["interval_cap_best"] for x in r],["1/4","1/4","1/2"])
        self.assertEqual([x["common_cap_count"] for x in r],[6,8,10])
        self.assertEqual(r[1]["scenario_exact_best"],["1/2","1/2"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
