import unittest
from fractions import Fraction
from analyze_kc_buriram_routine_maintenance_scope import analyze
class TestRoutineMaintenance(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(same_documentary_quantity=True,budget_delta=19843000,
          nominal_rates=[Fraction(53580000000,1170063),Fraction(73423000000,1170063)],rate_ratio=Fraction(73423,53580),
          routine_parent_shares=[Fraction(53580000,458034300),Fraction(73423000,901947000)],
          residual_nonroutine_construction=[398750000,818380000],actual_network_length=None,actual_spend=None))
