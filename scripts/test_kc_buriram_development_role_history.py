import json,unittest
from analyze_kc_buriram_development_role_history import P,analyze
class TestScope(unittest.TestCase):
    def test_roles(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"parent_residuals":[0,0,0],"road_standard_quantity":["1557/100","2"],"road_standard_units":["km","set"],"road_standard_budgets":[39968000,384000],"medium_bridge_role_present":[False,True,True],"same_label_units_match":False})
    def test_null_actual(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_assets","actual_site_access","actual_title","permissions","actual_engineering","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
    def test_no_cross_role_units(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertFalse(analyze(d)["same_label_units_match"])
