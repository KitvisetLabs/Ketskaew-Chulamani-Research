import unittest
from analyze_peace_freedom_of_belief_access_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_belief_condition(self):
        self.assertEqual(evaluate(cases()[1]),{"state":"stop","efficacy":False})
