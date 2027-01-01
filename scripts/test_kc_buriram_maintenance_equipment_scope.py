import unittest
from fractions import Fraction
from analyze_kc_buriram_maintenance_equipment_scope import analyze
class TestMaintenanceEquipment(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(),dict(groups={"household":(76000,8,0),"construction_equipment":(8253000,2,0),"machinery":(1815000,1,0)},
             total=10144000,equipment_residual=0,parent_residual=0,trimmer_nominal_per_machine=Fraction(9500),
             actual_stock=None,actual_spend=None))
