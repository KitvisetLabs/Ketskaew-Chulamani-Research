import json,unittest
from analyze_kc_buriram_fy64_development_role_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_reconciliation(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"residuals":[0,0,0,0],"road_km":"1557/100","bridge_m":80,"row_budget_ratios":["4","4","4"],"same_planned_km":True})
    def test_null_actual(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_assets","actual_cost","site_title","site_access","site_permissions","site_engineering","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["lat"],d["owner_site"]["lon"]),(15.6882795,102.9898702))
