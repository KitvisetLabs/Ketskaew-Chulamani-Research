import unittest
from fractions import Fraction
from analyze_kc_na_pho_older_road_budget_units import analyze,load

class TestUnits(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["selected_budget"],52938000)
        self.assertEqual(a["by_unit_budget"],{"km":20000000,"place":32938000})
        self.assertEqual(a["budget_per_declared_km"],Fraction(40000000,3))
        for k in ("mixed_unit_rate","actual_spend","actual_site_access"):
            self.assertIsNone(a[k])
        for k in ("actual_spend","actual_completion","site_access","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
