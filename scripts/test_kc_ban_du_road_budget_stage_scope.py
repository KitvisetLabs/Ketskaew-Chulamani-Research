import unittest
from fractions import Fraction
from analyze_kc_ban_du_road_budget_stage_scope import analyze,load

class TestRoad(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["nominal_area"],8000)
        self.assertTrue(a["area_matches_printed"])
        self.assertEqual(a["budget_per_reported_area"],[Fraction(1089,2),Fraction(4036000,10390)])
        self.assertEqual(a["nominal_layer_volume"],1200)
        self.assertIsNone(a["actual_completion"])
        self.assertIsNone(a["actual_site_access"])
        for k in ("actual_spend","actual_completion","actual_access","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
