import unittest
from fractions import Fraction
from analyze_kc_buriram_risk_portfolio_scope import analyze
class TestRiskPortfolio(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(row_count=28,total=645000000,places=30,residual=0,
          per_row=Fraction(645000000,28),per_place=Fraction(21500000),selected_budget=55000000,selected_places=3,
          selected_budget_share=Fraction(11,129),selected_place_share=Fraction(1,10),actual_spend=None))
