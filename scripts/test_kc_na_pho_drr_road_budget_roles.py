import unittest
from fractions import Fraction
from analyze_kc_na_pho_drr_road_budget_roles import analyze,load

class TestRoadBudget(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["document_rows"],4)
        self.assertEqual(a["distinct_road_labels"],2)
        self.assertEqual(a["budget_5045"],18500000)
        self.assertEqual(a["budget_5024"],32000000)
        self.assertEqual(a["selected_budget_sum"],50500000)
        self.assertEqual(a["safety_share_5045"],Fraction(6,37))
        self.assertIsNone(a["actual_spend"])
        self.assertIsNone(a["actual_site_access"])
        for k in ("actual_spend","actual_completion","site_access","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
