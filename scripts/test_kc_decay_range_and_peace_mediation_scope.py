import unittest
from analyze_kc_decay_range_and_peace_mediation_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_overlap_not_equivalence(self):
        got=evaluate({"kind":"physical","co2":[25,86],"pm":[14,66]})
        self.assertEqual(got["overlap"],[25,66])
        self.assertFalse(got["equal_or_paired"])
        self.assertIsNone(got["actual_site"])
    def test_reduced_self_report_not_trust_or_actual_count(self):
        got=evaluate({"kind":"peace","treatment_sites":44,"comparison_sites":44,"treatment_pct":29,"comparison_pct":55})
        self.assertIsNone(got["actual_incident_count"])
        self.assertFalse(got["trust_improvement_verified"])
        self.assertFalse(got["kc_efficacy"])
