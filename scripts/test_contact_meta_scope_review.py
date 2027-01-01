import unittest
from analyze_contact_meta_scope_review import cases,evaluate,pooled_scope_difference

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_pool_scope(self):
        self.assertEqual(str(pooled_scope_difference()),"19/100")
