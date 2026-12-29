import unittest
from analyze_peace_restorative_nonpunitive_refusal import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_punishment_for_refusal(self):
        self.assertEqual(evaluate(cases()[4]),{"state":"stop","efficacy":False})
