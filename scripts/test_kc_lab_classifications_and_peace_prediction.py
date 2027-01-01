import unittest
from analyze_kc_lab_classifications_and_peace_prediction import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_positive_mean_not_future_guarantee(self):
        got=evaluate({"kind":"peace","ci":[.163,.485],"pi":[-.770,1.418]})
        self.assertTrue(got["positive_mean_interval"])
        self.assertTrue(got["prediction_spans_zero"])
        self.assertFalse(got["guaranteed_benefit"])
    def test_classification_not_infection(self):
        got=evaluate({"kind":"physical","suitable":2,"insufficient":4,"unsuitable":11,"total":17})
        self.assertTrue(got["reconciles"])
        self.assertIsNone(got["infection_rate"])
