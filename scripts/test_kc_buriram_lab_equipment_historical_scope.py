import unittest
from analyze_kc_buriram_lab_equipment_historical_scope import analyze
class TestEquipmentHistory(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(totals=[108000,638000],equipment_residuals=[0,0],support_residuals=[0,0],
           field_delta=0,selected_equipment_delta=530000,lab_same_unit=False,actual_stock=None,actual_spend=None))
