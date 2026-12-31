import unittest
from fractions import Fraction
from analyze_kc_na_pho_road_role_rate_comparison import analyze
class TestRateScope(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(br4031_document_rows=3,br4031_naive_sum=90000000,rates=[Fraction(20000000),Fraction(30000000)],nominal_mean=Fraction(25000000),nominal_pooled=Fraction(24000000),historical_role_unit_ratio=None,actual_spend=None))
