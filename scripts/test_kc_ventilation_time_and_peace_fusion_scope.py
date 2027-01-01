import unittest
from analyze_kc_ventilation_time_and_peace_fusion_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_same_volume_does_not_remove_weather_confound(self):
        got=evaluate({"kind":"building","volume_a":25,"volume_b":25,"months_a":[1,2],"months_b":[4,5]})
        self.assertTrue(got["same_volume"])
        self.assertFalse(got["matched_months"])
        self.assertIsNone(got["design_effect"])
    def test_no_fused_randomization(self):
        got=evaluate({"kind":"peace","rct":138,"cross_section":645})
        self.assertFalse(got["additional_randomized"])
        self.assertFalse(got["kc_efficacy"])
