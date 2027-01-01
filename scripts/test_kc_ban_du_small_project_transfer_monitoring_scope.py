import unittest
from analyze_kc_ban_du_small_project_transfer_monitoring_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_transfer_not_operation(self):
        r=evaluate(cases()[1])
        self.assertTrue(r["documentary_transfer_match"])
        self.assertFalse(r["all_document_classes"])
        self.assertIsNone(r["current_operator"])
