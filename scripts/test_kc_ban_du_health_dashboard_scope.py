import unittest
from fractions import Fraction
from analyze_kc_ban_du_health_dashboard_scope import analyze,load

class TestDashboard(unittest.TestCase):
    def test_scope(self):
        d=load()
        a,b=analyze(d)
        self.assertEqual(a["mixed_column_formula_proxy_percent"],Fraction(360700,2638))
        self.assertEqual(b["mixed_column_formula_proxy_percent"],Fraction(361400,2640))
        self.assertEqual(a["population_column_ratio_percent"],Fraction(242700,2638))
        self.assertEqual(b["population_column_ratio_percent"],Fraction(243400,2640))
        self.assertEqual(a["displayed_percent"],100)
        self.assertEqual(b["displayed_percent"],100)
        self.assertIsNone(a["actual_coverage"])
        self.assertIsNone(b["actual_coverage"])
        for k in ("actual_access","actual_coverage","site_health_service","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
