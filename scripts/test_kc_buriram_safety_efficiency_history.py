import json,unittest
from analyze_kc_buriram_safety_efficiency_history import P,analyze
class TestScope(unittest.TestCase):
    def test_historical_roles(self):
        d=json.loads(P.read_text(encoding="utf-8"));self.assertEqual(analyze(d),d["expected"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_assets","actual_cost","site_title","site_access","site_permissions","site_engineering","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["lat"],d["owner_site"]["lon"]),(15.6882795,102.9898702))
