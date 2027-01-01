import unittest
from fractions import Fraction
from analyze_kc_na_pho_road_portfolio_scope import analyze
class TestPortfolio(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(row_count=15,total=433000000,length=Fraction(5367,200),reconciliation=0,
                        selected_count=2,selected_budget_share=Fraction(60,433),selected_length_share=Fraction(500,5367),
                        pooled_nominal_rate=Fraction(86600000000,5367),actual_spend=None))
