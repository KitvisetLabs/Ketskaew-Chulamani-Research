import unittest
from fractions import Fraction
from analyze_kc_ban_ku_moo7_water_budget_scope import analyze,load

class TestBudget(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["placements"],10)
        self.assertEqual(a["water_row_sum"],15000000)
        self.assertEqual(a["bridge_row_sum"],3500000)
        self.assertEqual(a["single_year_total"],3700000)
        self.assertEqual(a["all_placement_total"],18500000)
        self.assertEqual(a["water_share"],Fraction(30,37))
        self.assertIsNone(a["actual_spend"])
        self.assertIsNone(a["actual_sites"])
        for k in ("actual_spend","actual_accepted_assets","site_water","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
