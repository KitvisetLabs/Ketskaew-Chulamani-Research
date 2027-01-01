import json,unittest
from analyze_kc_temporal_coarsening_observation_fee_tradeoff import P,analyze
class TestScope(unittest.TestCase):
    def test_fees(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual(r,d["expected"])
        self.assertEqual(r["single"]["fine"],["1/2","1/2","1/4","0"])
        self.assertEqual(r["ambiguous"]["fine"],["1/4","1/4","1/4","0"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
