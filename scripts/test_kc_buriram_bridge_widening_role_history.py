import json,unittest
from analyze_kc_buriram_bridge_widening_role_history import P,analyze
class TestScope(unittest.TestCase):
    def test_reconciliation(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"residuals":[0,0,0],"row_counts":[5,2,3],"planned_units":[5,2,7],"shared_64_65":[],"shared_64_66":[],"shared_65_66":["BR3001"],"br3001_rates":["7000000","5000000"],"fy66_other_role_overlap":["BR3001","BR4032"]})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_assets","actual_cost","actual_site_access","title","permissions","engineering","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["lat"],d["owner_site"]["lon"]),(15.6882795,102.9898702))
