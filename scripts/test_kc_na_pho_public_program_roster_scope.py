import unittest
from fractions import Fraction
from analyze_kc_na_pho_public_program_roster_scope import analyze,load

class TestRoster(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["roster_rows"],4)
        self.assertEqual(a["local_rows"],2)
        self.assertEqual(a["local_row_share"],Fraction(1,2))
        self.assertEqual(a["overlap_2022"],4)
        self.assertEqual(a["overlap_2025"],3)
        self.assertEqual(a["three_roster_overlap"],3)
        self.assertIsNone(a["actual_delivery"])
        self.assertIsNone(a["actual_outcomes"])
        for k in ("actual_service_delivery","actual_outcomes","site_access","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
