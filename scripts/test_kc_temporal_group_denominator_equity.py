import json,unittest
from analyze_kc_temporal_group_denominator_equity import P,analyze
class TestScope(unittest.TestCase):
    def test_denominators(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual([x["pooled"] for x in r],["2/5","3/5","1/2","3/4","3/4",None,None])
        self.assertEqual([x["equal_group"] for x in r],["1/2","1/2","13/24",None,None,None,None])
        self.assertEqual(r[3]["group"],["3/4",None]);self.assertEqual(r[4]["group"],["3/4",None])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
