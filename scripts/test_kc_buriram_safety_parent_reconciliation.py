import unittest
from fractions import Fraction
from analyze_kc_buriram_safety_parent_reconciliation import analyze
class TestReconcileParent(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(lighting_total=7100000,lighting_places=2,lighting_residual=0,total=1159100000,
          parent_residual=0,activities=8,rows=64,nominal_places=75,lighting_share=Fraction(71,11591),actual_spend=None))
