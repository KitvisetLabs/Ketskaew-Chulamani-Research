import unittest,json
from analyze_kc_buriram_medium_bridge_history import analyze,P
class TestScope(unittest.TestCase):
    def test_exact_budget_and_lengths(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"planned_length_m":[80,55],"planned_budgets":[16000000,18270000],"residuals":[0,0],"ratio":"1827/1100","same_district_distinct_labels":True})
    def test_actual_null(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_assets","actual_cost","site_access","site_rights","site_permissions","peace_efficacy","site_engineering"):
            self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["lat"],d["owner_site"]["lon"]),(15.6882795,102.9898702))
    def test_distinct_years(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual([s["year"] for s in d["sources"]],[2565,2566])
        self.assertEqual([s["page"] for s in d["sources"]],[30,45])
