import json,unittest
from analyze_kc_temporal_weighted_access_equity import P,analyze
class TestScope(unittest.TestCase):
    def test_weighted_equity(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual([a["pooled"] for a in r],["2/5","3/5","1/2",None,None,"3/10"])
        self.assertEqual([a["group"] for a in r],[["1","0"],["0","1"],["3/4","1/3"],["3/4",None],["3/4",None],["3/4","0"]])
        self.assertEqual([a["unweighted"] for a in r],["1/2","1/2","1/2",None,None,"1/4"])
        self.assertEqual(r[3]["bounds"],["3/10","1/2"]);self.assertEqual(r[4]["bounds"],["3/10","1/2"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
