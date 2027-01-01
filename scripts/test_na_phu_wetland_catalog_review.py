import unittest
from analyze_na_phu_wetland_catalog_review import load,review
class TestWetland(unittest.TestCase):
    def test_records(self):
        self.assertEqual(review(load()),{'na_phu_catalog_entries':7,'same_name_ids':['NE07110001','NE07070046'],'other_nong_yai_subdistrict':'Ban Ku','basin_code':'0519'})
    def test_not_parcel_flood_safety(self):
        d=load()
        d['actual_KC_flood_hazard']=False
        with self.assertRaises(ValueError): review(d)
    def test_duplicate_id(self):
        d=load()
        d['na_phu_records'].append(d['na_phu_records'][0])
        with self.assertRaises(ValueError): review(d)
