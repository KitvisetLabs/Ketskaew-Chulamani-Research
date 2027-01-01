import unittest
from fractions import Fraction
from analyze_kc_na_pho_network_target_scope import analyze,load

class TestTarget(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["target_slots"],180)
        self.assertEqual(a["ban_du_slots"],60)
        self.assertEqual(a["nominal_share"],Fraction(1,3))
        self.assertEqual(a["selected_name_overlap"],4)
        self.assertEqual(a["date_span_days"],8)
        self.assertIsNone(a["actual_participants"])
        self.assertIsNone(a["actual_outcomes"])
        for k in ("actual_participants","actual_outcomes","site_access","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
