import unittest
from fractions import Fraction
from analyze_kc_buriram_shoulder_portfolio_scope import analyze
class TestShoulderPortfolio(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(row_count=16,total=239000000,places=21,residual=0,per_row=Fraction(239000000,16),
                 per_place=Fraction(239000000,21),branch_rate=Fraction(7500000),prior_community_rate=Fraction(15000000),
                 actual_spend=None))
