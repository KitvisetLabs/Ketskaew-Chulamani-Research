import json,unittest
from analyze_kc_buriram_maintenance_budget_denominator_history import P,analyze
class TestScope(unittest.TestCase):
    def test_reconciliation(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"parent_residuals":[0]*4,"land_less_routine":[318647000,414700000,398750000,818380000],"fy65_66_delta":[443912700,4439700,19843000,419630000],"delta_residual":0,"same_routine_km":True})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_assets","actual_cost","actual_site_access","title","permissions","engineering","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["lat"],d["owner_site"]["lon"]),(15.6882795,102.9898702))
