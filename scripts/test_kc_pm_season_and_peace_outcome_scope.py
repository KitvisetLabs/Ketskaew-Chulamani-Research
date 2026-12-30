import unittest
from analyze_kc_pm_season_and_peace_outcome_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_environmental_difference_not_causal(self):
        got=evaluate({"kind":"pm","a":53.1,"b":25.6})
        self.assertIsNone(got["causal_effect"])
        self.assertFalse(got["approved"])
    def test_specific_relative_not_total_incidence(self):
        got=evaluate({"kind":"peace","chapter_relative_decline":39,"journal_approx":40})
        self.assertIsNone(got["overall_crime_change"])
        self.assertIsNone(got["absolute_incidents"])
        self.assertFalse(got["kc_efficacy"])
