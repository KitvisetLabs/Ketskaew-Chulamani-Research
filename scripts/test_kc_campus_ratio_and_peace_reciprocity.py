import unittest
from analyze_kc_campus_ratio_and_peace_reciprocity import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_unpaired_extrema_not_measured_ratio(self):
        got=evaluate({"kind":"physical","indoor_max":20.8,"outdoor_max":44.3})
        self.assertIsNone(got["paired_ratio"])
        self.assertFalse(got["approved"])
    def test_unconditional_not_reciprocity(self):
        got=evaluate({"kind":"peace","sample_a":180,"sample_b":180,"unconditional_positive":True,"conditional_significant":False,"discussion_significant":False})
        self.assertTrue(got["unconditional_reported"])
        self.assertFalse(got["reciprocity_verified"])
        self.assertFalse(got["kc_efficacy"])
