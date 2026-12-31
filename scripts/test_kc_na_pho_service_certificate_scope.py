import unittest
from fractions import Fraction
from analyze_kc_na_pho_service_certificate_scope import analyze,load

class TestCertificates(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["selected_rows"],4)
        self.assertEqual(a["selected_ban_du"],2)
        self.assertEqual(a["selected_share"],Fraction(1,2))
        self.assertEqual(a["province_range_count"],221)
        self.assertEqual(a["province_reported_count"],221)
        self.assertIsNone(a["actual_coverage"])
        self.assertIsNone(a["actual_site_health_service"])
        for k in ("actual_site_health_service","actual_access","actual_capacity","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
