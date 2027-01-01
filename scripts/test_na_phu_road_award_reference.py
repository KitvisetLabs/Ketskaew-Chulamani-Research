import unittest
from decimal import Decimal
from analyze_na_phu_road_award_reference import load, normalize
class TestRoad(unittest.TestCase):
    def test_arithmetic(self):
        r=normalize(load())
        self.assertEqual(r['nominal_area_m2'],15000)
        self.assertEqual(r['nominal_geometric_slab_m3'],2250)
        self.assertEqual(r['nominal_shoulders_plan_area_m2'],3000)
        self.assertEqual(r['award_per_minimum_m2'],Decimal('515.33'))
        self.assertEqual(r['award_per_nominal_length_m'],Decimal('2576.67'))
    def test_inconsistent_area(self):
        d=load()
        d['minimum_area_m2']='14000'
        with self.assertRaises(ValueError): normalize(d)
    def test_missing_total(self):
        d=load()
        del d['award_total_thb']
        with self.assertRaises(KeyError): normalize(d)
