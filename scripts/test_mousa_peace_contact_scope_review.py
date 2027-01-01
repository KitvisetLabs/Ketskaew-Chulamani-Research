import unittest
from analyze_mousa_peace_contact_scope_review import cases,evaluate

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
