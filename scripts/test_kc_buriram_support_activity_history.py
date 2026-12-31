import unittest
from analyze_kc_buriram_support_activity_history import analyze
class TestSupportHistory(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(groups={"equipment":(85000,2,0),"construction":(8950000,2,0),"renovation":(2600000,3,0)},
          total=11635000,support_residual=0,output_residual=0,support_delta_63_to_65=-117000,support_delta_65_to_66=-10997000,
          actual_stock=None,actual_spend=None))
