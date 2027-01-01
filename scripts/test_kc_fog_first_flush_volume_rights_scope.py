import unittest
from analyze_kc_fog_first_flush_volume_rights_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_count_not_volume(self):
        self.assertEqual([evaluate(r)["conditional_screened_volume"] for r in cases()[:2]],[95,1])
