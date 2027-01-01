import unittest
from fractions import Fraction
from analyze_kc_ban_du_school_enrollment_scope import analyze,load

class TestEnrollment(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["annual_snapshots"],5)
        self.assertEqual(a["changes"],[-17,-13,-4,-10])
        self.assertEqual(a["endpoint_change"],-44)
        self.assertEqual(a["endpoint_percent"],Fraction(-4400,108))
        self.assertIsNone(a["actual_capacity"])
        self.assertIsNone(a["actual_site_access"])
        for k in ("actual_capacity","actual_access","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
