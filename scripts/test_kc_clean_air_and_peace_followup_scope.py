import unittest
from analyze_kc_clean_air_and_peace_followup_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_approximate_co2_or_site_inference(self):
        got=evaluate({"kind":"physical","baseline":[9,10],"comparison":2})
        self.assertIsNone(got["exact_co2_delta"])
        self.assertFalse(got["approved"])
    def test_linked_effect_not_independent_trial_or_interaction(self):
        got=evaluate({"kind":"peace","prior_communities":88,"followup_communities":88,"comparison":41,"mediation":19,"both":10.4})
        self.assertIsNone(got["independent_trial_count"])
        self.assertIsNone(got["added_dialogue_effect"])
        self.assertFalse(got["kc_efficacy"])
