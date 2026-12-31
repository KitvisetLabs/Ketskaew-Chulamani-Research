import unittest
from fractions import Fraction
from analyze_kc_buriram_routine_maintenance_history import analyze
class TestRoutineHistory(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(year_count=5,quantity_deltas=[Fraction(36874,1000),Fraction(26267,1000),Fraction(4922,1000),0],
          budget_deltas=[11210000,5000000,0,19843000],nominal_rates=[Fraction(37370000,1102),Fraction(48580000000,1138874),
            Fraction(53580000000,1165141),Fraction(53580000000,1170063),Fraction(73423000000,1170063)],
          fy64_to_65_rate_ratio=Fraction(1165141,1170063),actual_network_length=None,actual_spend=None))
