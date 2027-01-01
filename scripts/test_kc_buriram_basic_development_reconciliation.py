import unittest
from fractions import Fraction
from analyze_kc_buriram_basic_development_reconciliation import analyze
class TestDevelopmentScope(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(groups={"road_standard":(384000,0),"medium_bridges":(18270000,0),"development_support":(638000,0)},
          total=19292000,output_residual=0,initial_residual=638000,bridge_length=55,bridge_nominal_rate=Fraction(18270000,55),actual_spend=None))
