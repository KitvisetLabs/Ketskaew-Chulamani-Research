import unittest
from analyze_liberia_adr_longitudinal_scope_review import cases,evaluate,same_comparison

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_different_time_and_scope(self):
        rows=cases()
        self.assertFalse(same_comparison(rows[0],rows[1]))
        self.assertFalse(same_comparison(rows[2],rows[3]))
        self.assertTrue(same_comparison(rows[0],rows[0]))
