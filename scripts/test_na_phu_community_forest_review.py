import unittest
from analyze_na_phu_community_forest_review import compare,load
class TestForest(unittest.TestCase):
    def test_numbers(self):
        r=compare(load())
        self.assertEqual(r['counts'],[14,14,17])
        self.assertEqual(r['first_only'],[])
        self.assertEqual(r['second_only'],[])
        self.assertEqual(r['not_listed_either'],[13,15,16])
    def test_row_is_not_key(self):
        d=load()
        for i,e in enumerate(d['sources'][1]['entries']): e['row']=800+i
        self.assertEqual(compare(d)['counts'],[14,14,17])
    def test_absence_is_not_permission(self):
        d=load()
        d['actual_land_use_permission']=True
        with self.assertRaises(ValueError): compare(d)
