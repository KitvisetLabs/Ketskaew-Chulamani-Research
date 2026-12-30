import unittest
from analyze_kc_air_change_context_and_peace_adverse import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_higher_ach_not_causal_benefit(self):
        got=evaluate({"kind":"air","a_peak":1243,"b_peak":5310,"a_ach_hi":.37,"b_ach_lo":.81,"a_occupancy":73,"b_occupancy":175})
        self.assertTrue(got["higher_ach"])
        self.assertTrue(got["higher_peak"])
        self.assertIsNone(got["causal_rank"])
    def test_adverse_outcome_not_overridden_by_null(self):
        got=evaluate({"kind":"peace","liberia":997,"ghana":1390,"reported_adverse":True,"donation_null":True})
        self.assertTrue(got["harm_hold"])
        self.assertFalse(got["efficacy"])
