import unittest
from analyze_na_phu_water_action_review import load,summarize
class TestWaterEvidence(unittest.TestCase):
    def test_actual_notice_facts(self):
        self.assertEqual(summarize(load()),{'shared_villages':[6],'other_activity_villages':[7,10],'calendar_days_between_notices':63,'amount_award_only':9520000})
    def test_not_same_project(self):
        d=load()
        d['same_project_verified']=True
        with self.assertRaises(ValueError): summarize(d)
    def test_not_payment_or_activity_amount(self):
        for key,value in [('actual_payment',9520000),('actual_completion',True),('amount_thb',9520000)]:
            d=load()
            d['records'][1][key]=value
            with self.assertRaises(ValueError): summarize(d)
