import unittest
from analyze_lm002_c10_twin_observation_review import cases,evaluate

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
