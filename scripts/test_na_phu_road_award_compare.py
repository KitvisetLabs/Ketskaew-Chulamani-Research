import unittest
from decimal import Decimal
from analyze_na_phu_road_award_compare import load,summarize
class TestAwards(unittest.TestCase):
    def test_geometry_and_cost(self):
        a,b=summarize(load())
        self.assertEqual(a['composite_per_min_m2'],Decimal('515.33'))
        self.assertEqual(b['area'],4000)
        self.assertEqual(b['volume'],600)
        self.assertEqual(b['shoulder_area'],600)
        self.assertEqual(b['composite_per_min_m2'],Decimal('412.50'))
        self.assertEqual(b['inferred_budget'],2103000)
        self.assertEqual(b['rate'],Decimal('21.54'))
    def test_price_trend_not_established(self):
        d=load()
        d['actual_local_price_trend']='decline'
        with self.assertRaises(ValueError): summarize(d)
    def test_bad_rate(self):
        d=load()
        d['records'][1]['reported_discount_pct']='20'
        with self.assertRaises(ValueError): summarize(d)
