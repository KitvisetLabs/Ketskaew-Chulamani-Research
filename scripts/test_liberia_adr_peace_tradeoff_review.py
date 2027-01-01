import unittest
from analyze_liberia_adr_peace_tradeoff_review import cases,evaluate,town_assignment_fraction

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_assignment(self):
        self.assertEqual(str(town_assignment_fraction()),"43/123")
