import json,unittest
from analyze_kc_temporal_access_window_equity import P,analyze
class TestScope(unittest.TestCase):
    def test_equity_and_missing(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual([a["counts"] for a in r],[[2,0],[0,2],[1,1],[1,None],[2,0]])
        self.assertEqual([a["pooled"] for a in r],["1/2","1/2","1/2",None,"1/2"])
        self.assertEqual(r[3]["bounds"],["1/4","1/2"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
