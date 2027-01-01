import unittest
from fractions import Fraction
from analyze_kc_ban_du_education_equipment_budget_scope import analyze,load

class TestBudget(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["local_units"],8)
        self.assertEqual(a["local_total"],47000)
        self.assertEqual(a["unit_rates"],{"two-door cabinet":{Fraction(5500)},"four-drawer cabinet":{Fraction(7000)}})
        self.assertEqual(a["mixed_ratio"],Fraction(5875))
        self.assertIsNone(a["actual_spend"])
        self.assertIsNone(a["actual_site_equipment"])
        for k in ("actual_spend","actual_delivery","site_equipment","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
