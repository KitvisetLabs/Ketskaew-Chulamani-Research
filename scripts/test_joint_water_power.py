import json,unittest
from pathlib import Path
from analyze_joint_water_power import analyze,joint
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class JointTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'joint_water_power_availability.json').read_text())
    def test_equal_marginals_different_joint(self):
        r=analyze(self.d)['synthetic']
        self.assertEqual(r['aligned']['joint_marked'],3)
        self.assertEqual(r['offset']['joint_marked'],2)
        self.assertEqual(r['aligned']['water_marked'],r['offset']['water_marked'])
        self.assertEqual(r['aligned']['power_marked'],r['offset']['power_marked'])
    def test_unknown(self):
        self.assertIsNone(joint([True,None],[True,False]))
    def test_unpaired(self):
        with self.assertRaisesRegex(ValueError,'unpaired'):joint([True],[True,False])
    def test_fake_actual(self):
        self.d['actual']['joint_availability']=1
        with self.assertRaisesRegex(ValueError,'actual evidence'):analyze(self.d)
