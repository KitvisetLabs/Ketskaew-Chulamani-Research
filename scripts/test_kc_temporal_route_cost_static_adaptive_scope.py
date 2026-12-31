import json,unittest
from analyze_kc_temporal_route_cost_static_adaptive_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_scenarios(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual([x["static_common_best"] for x in r],["0","1/4",None])
        self.assertEqual([x["adaptive_worst_best"] for x in r],["1/2","1/2",None])
        self.assertEqual([x["static_common_count"] for x in r],[1,4,None])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
