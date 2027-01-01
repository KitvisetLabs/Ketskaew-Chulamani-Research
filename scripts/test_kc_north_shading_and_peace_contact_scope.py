import unittest
from analyze_kc_north_shading_and_peace_contact_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_missing_share_inference(self):
        self.assertIsNone(evaluate({"kind":"energy","share":None,"lo":40,"hi":50})["total_low"])
    def test_no_subgroup_significance_or_efficacy(self):
        got=evaluate({"kind":"peace","sample":117,"planned":174,"no_prior":-12.95,"difference":13.28})
        self.assertIsNone(got["prior_p"])
        self.assertFalse(got["efficacy"])
