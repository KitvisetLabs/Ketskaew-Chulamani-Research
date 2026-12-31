import json,unittest
from analyze_kc_temporal_uncertain_information_fee_bounds import P,analyze
class TestScope(unittest.TestCase):
    def test_bounds(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual(r,d["expected"])
        self.assertEqual(r[0]["robust"],{"base":"1/4","full":"1/4"})
        self.assertEqual(r[-1]["robust"],{"base":None,"full":None})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
