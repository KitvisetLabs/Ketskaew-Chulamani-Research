import unittest
from analyze_kc_airflow_unit_and_peace_longitudinal_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_same_number_not_same_flow(self):
        got=evaluate({"kind":"building","seconds":300,"hours":300,"english_dimension":"velocity","body_dimension":"volume_flow"})
        self.assertTrue(got["same_number"])
        self.assertFalse(got["dimension_match"])
        self.assertIsNone(got["verified_capacity"])
    def test_longitudinal_not_randomized(self):
        got=evaluate({"kind":"peace","belfast":231,"bradford":159,"belfast_sim":440,"bradford_sim":600})
        self.assertFalse(got["causal_claim"])
        self.assertFalse(got["kc_efficacy"])
