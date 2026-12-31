import unittest
from fractions import Fraction
from analyze_kc_buriram_bridge_portfolio_scope import analyze
class TestBridgePortfolio(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(count=3,total=65488000,length=430,activity_residual=0,project_residual=0,
                         individual_rates=[Fraction(313050),Fraction(60000),Fraction(340000,7)],
                         nominal_pooled=Fraction(6548800,43),first_budget_share=Fraction(50088,65488),
                         first_length_share=Fraction(16,43),actual_spend=None))
