import unittest
from analyze_yangsi_water_asset_count_audit import cases,evaluate,crosscheck

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_conflict(self):
        self.assertEqual(crosscheck(cases()),"unreconciled")
