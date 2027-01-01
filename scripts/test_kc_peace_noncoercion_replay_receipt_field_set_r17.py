import unittest
from analyze_kc_peace_noncoercion_replay_receipt_field_set_r17 import load,run
class Control(unittest.TestCase):
    def test_exact(self):
        f=load();self.assertEqual(run(f),f['expected'])
if __name__=='__main__':unittest.main()
