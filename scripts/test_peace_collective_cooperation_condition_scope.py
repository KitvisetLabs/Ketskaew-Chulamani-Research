import unittest
from analyze_peace_collective_cooperation_condition_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_cooperation_not_coverage(self):
        self.assertEqual(evaluate(cases()[1]),{"state":"hold","efficacy":False})
