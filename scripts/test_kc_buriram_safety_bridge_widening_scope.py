import unittest
from fractions import Fraction
from analyze_kc_buriram_safety_bridge_widening_scope import analyze
class TestDistinctSafetyRoles(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(groups={"safety_efficiency":(2,25000000,2,0,Fraction(12500000)),
                 "bridge_widening":(3,37000000,7,0,Fraction(37000000,7))},rows=5,distinct_codes=4,
                 selected_budget=21000000,selected_quantity=2,selected_roles=2,actual_spend=None))
