import json,unittest
from analyze_kc_temporal_association_model_ambiguity import P,analyze
class TestScope(unittest.TestCase):
    def test_models(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual(r,d["expected"])
        self.assertEqual([x["common_policy_worst"] for x in r],["1/2","0","1/4","0",None])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
