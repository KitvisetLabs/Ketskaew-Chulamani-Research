import unittest
from fractions import Fraction
from analyze_kc_na_pho_branch_road_budget_scope import analyze
class TestBudgetScope(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(document_rows=6,provisional_groups=3,naive_sum=72000000,grouped_nominal_sum=36000000,historical_branch_ratio=Fraction(300,19),branches_with_safety_equal=True,actual_spend=None))
