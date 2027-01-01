import json,unittest
from analyze_kc_temporal_missing_denominator_bounds import P,analyze
class TestScope(unittest.TestCase):
    def test_missing_bounds(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual([x["pooled"] for x in r],["3/4",None,None,None,None,"1/2"])
        self.assertEqual([x["bounds"] for x in r],[["3/4","3/4"],["3/10","9/10"],["3/10","9/10"],["3/10","9/10"],None,["1/2","1/2"]])
        self.assertEqual([x["equal_group"] for x in r],[None,None,None,None,None,"13/24"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
