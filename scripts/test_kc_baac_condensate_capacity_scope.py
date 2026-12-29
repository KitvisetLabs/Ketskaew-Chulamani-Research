import unittest
from analyze_kc_baac_condensate_capacity_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_projection(self):
        self.assertIsNone(evaluate(cases()[2])["actual_kc_available"])
