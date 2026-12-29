import unittest
from analyze_peace_contact_empathy_mixed_outcomes import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_positive_not_compensation(self):
        self.assertIsNone(evaluate(cases()[0])["overall"])
