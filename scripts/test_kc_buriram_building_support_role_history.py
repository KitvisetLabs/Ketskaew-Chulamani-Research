import json,unittest
from analyze_kc_buriram_building_support_role_history import P,analyze
class TestScope(unittest.TestCase):
    def test_reconciliation(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"construction":[7550000,2800000,8950000],"renovation":[4094000,4513000,2600000],"construction_rows":[1,2,2],"renovation_rows":[3,4,3],"building_residuals":[0,0,0],"support_residuals":[0,0,0],"same_labeled_research_budget":[7550000,7550000],"store_budget":[1400000,1400000,1400000]})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_assets","actual_title","actual_site_access","actual_cost","permissions","actual_engineering","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["lat"],d["owner_site"]["lon"]),(15.6882795,102.9898702))
