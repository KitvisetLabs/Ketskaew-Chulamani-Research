import unittest
from analyze_kc_awg_differential_future_acceptance import cases,evaluate,relative_threshold

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_relative_threshold(self):
        self.assertEqual(str(relative_threshold()),"145/161")
