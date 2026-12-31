import json,unittest
from analyze_kc_buriram_maintenance_equipment_history import P,analyze
class TestScope(unittest.TestCase):
    def test_exact_reconciliation(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"category_residuals":[0]*8,"equipment_residuals":[0]*3,"parent_residuals":[0]*3,"planned_item_rows":[5,3,4],"machinery_heading_present":[True,False,True],"equipment_delta_64_65":942300})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_assets","actual_cost","actual_site_access","title","permissions","engineering","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["lat"],d["owner_site"]["lon"]),(15.6882795,102.9898702))
