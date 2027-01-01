import unittest
from decimal import Decimal
from analyze_wetland_catalog_missingness_review import review,load
class TestCatalog(unittest.TestCase):
    def test_counts(self):
        r=review(load())
        self.assertEqual(r['located_pct'],Decimal('80.53'))
        self.assertEqual(r['unresolved_pct'],Decimal('19.47'))
        self.assertEqual(r['district_unresolved_count'],7)
        self.assertEqual(r['subdistrict_record_counts'],{'Dong Mueang':3,'Na Kha':1,'Ban Ku':1,'Waeng Dong':2})
    def test_unknown_not_zero(self):
        d=load()
        d['actual_KC_wetland_absence']=True
        with self.assertRaises(ValueError): review(d)
    def test_count_mismatch(self):
        d=load()
        d['province']['unresolved_type_counts'][0]-=1
        with self.assertRaises(ValueError): review(d)
