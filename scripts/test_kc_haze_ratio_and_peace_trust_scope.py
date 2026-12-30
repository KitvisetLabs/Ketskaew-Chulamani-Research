import unittest
from analyze_kc_haze_ratio_and_peace_trust_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_relative_direction_not_absolute(self):
        got=evaluate({"kind":"direction","haze":106.8,"nonhaze":5.52,"haze_ratio":.91,"nonhaze_ratio":1.16})
        self.assertTrue(got["relative_direction_differs"])
        self.assertIsNone(got["outdoor_inferred"])
    def test_attitudes_not_behavior_or_grievance_override(self):
        got=evaluate({"kind":"peace","n":716,"attitude_positive":True,"behavior_significant":False,"perceived_discrimination_increase":True})
        self.assertFalse(got["behavior_verified"])
        self.assertTrue(got["grievance_hold"])
        self.assertFalse(got["kc_efficacy"])
