import unittest
from fractions import Fraction
from analyze_kc_na_pho_capacity_unit_conflict import analyze,load

class TestCapacity(unittest.TestCase):
    def test_conflicting_units_and_null(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["daily_times_days"],18000)
        self.assertEqual(a["month_conflict_ratio"],10)
        self.assertEqual(a["tower_hours_daily_proxy"],Fraction(24,5))
        self.assertEqual(a["tower_hours_monthly_proxy"],48)
        for k in ("actual_site_supply","actual_quality","actual_rights","actual_permits","peace_efficacy"):
            self.assertIsNone(d[k])
        self.assertIsNone(a["accepted_site_supply"])
        self.assertIsNone(a["accepted_quality"])
