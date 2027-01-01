import unittest
from analyze_kc_ait_backup_capacity_and_peace_context import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_capacity_not_actual(self):
        self.assertIsNone(evaluate(cases()[0])["actual_coverage"])
        self.assertEqual(evaluate(cases()[1])["rights"],"hold")
