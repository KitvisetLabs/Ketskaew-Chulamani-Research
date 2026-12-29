import unittest
from decimal import Decimal
from analyze_na_phu_lighting_lifecycle_review import load,summarize
class TestLighting(unittest.TestCase):
    def test_reported_facts(self):
        self.assertEqual(summarize(load()),{'average_composite_award_per_specified_set_thb':Decimal('63987.18'),'budget_minus_award_thb':2000,'reported_points':2,'shared_moo':[10],'other_moo':[3],'calendar_days_between_notices':460})
    def test_failure_rate_not_inferred(self):
        d=load()
        d['actual_failure_rate']=2/156
        with self.assertRaises(ValueError): summarize(d)
    def test_no_asset_match(self):
        d=load()
        d['actual_asset_link']=True
        with self.assertRaises(ValueError): summarize(d)
