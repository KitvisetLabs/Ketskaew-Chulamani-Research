import unittest
from analyze_kc_co2_statistic_and_peace_cohort_dedup import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_translation_conflict_blocks_reduction(self):
        got=evaluate({"kind":"building","high":5314,"comparator":459.5,"thai":"maximum","english":"average"})
        self.assertFalse(got["statistic_match"])
        self.assertIsNone(got["relative_reduction"])
    def test_linked_publications_not_two_trials(self):
        got=evaluate({"kind":"peace","n1":983,"n2":983,"linked":True})
        self.assertEqual(got["linked_trial_families"],1)
        self.assertIsNone(got["independent_randomized_count"])
        self.assertFalse(got["efficacy"])
