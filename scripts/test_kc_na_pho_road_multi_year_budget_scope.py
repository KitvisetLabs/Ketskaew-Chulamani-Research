import unittest
from analyze_kc_na_pho_road_multi_year_budget_scope import analyze,load

class TestBudgets(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["selected_budget_sum"],67000000)
        self.assertEqual(a["5045_budget_sum"],27000000)
        self.assertEqual(a["hazard_budget_per_declared_place"],20000000)
        self.assertEqual(a["certificate_candidate_count"],2)
        for k in ("actual_spend","actual_completion","actual_site_access"):
            self.assertIsNone(a[k])
        for k in ("actual_spend","actual_completion","site_access","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
