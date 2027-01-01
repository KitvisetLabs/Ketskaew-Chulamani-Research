import unittest
from analyze_kc_na_pho_water_interruption_notice_scope import analyze,load

class TestNoticeScope(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["date_gap_days"],0)
        self.assertEqual(a["planned_window_hours"],30)
        self.assertIsNone(a["actual_duration"])
        self.assertIsNone(a["actual_site_supply"])
        for k in ("actual_site_supply","actual_duration","actual_quality","actual_rights","actual_permits","peace_efficacy"):
            self.assertIsNone(d[k])
