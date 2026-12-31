import unittest
from fractions import Fraction
from analyze_kc_buriram_safety_activity_scope import analyze
class TestSafetyRoles(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(groups={"junction":(90000000,5,0,Fraction(18000000)),
            "geometry":(15000000,1,0,Fraction(15000000)),
            "community":(101000000,7,0,Fraction(101000000,7))},selected_total=206000000,
            selected_places=13,nominal_pooled=Fraction(206000000,13),
            selected_parent_share=Fraction(2060,11591),actual_spend=None))
