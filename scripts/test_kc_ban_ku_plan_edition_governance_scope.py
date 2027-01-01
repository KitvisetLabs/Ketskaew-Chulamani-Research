import unittest
from fractions import Fraction
from analyze_kc_ban_ku_plan_edition_governance_scope import analyze,load

class TestGovernance(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertTrue(a["same_plan_horizon"])
        self.assertEqual(a["matching_counts"],3)
        self.assertEqual(a["ponds_per_village_proxy"],Fraction(22,15))
        for k in ("observed_unique_ponds","owner_site_water","owner_site_consent"):
            self.assertIsNone(a[k])
        for k in ("site_water","site_rights","site_permits","site_consent","peace_efficacy"):
            self.assertIsNone(d[k])
