import unittest
from analyze_dgr_private_map_scope_review import cases,evaluate,scale_distance_m

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_scale(self):
        self.assertEqual(scale_distance_m(1,100000),100)
