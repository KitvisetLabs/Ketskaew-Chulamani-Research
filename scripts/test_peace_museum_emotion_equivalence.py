import unittest
from analyze_peace_museum_emotion_equivalence import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_emotion_not_peace(self):
        self.assertIsNone(evaluate(cases()[0])["peace"])
        self.assertEqual(evaluate(cases()[1])["rights"],"hold")
