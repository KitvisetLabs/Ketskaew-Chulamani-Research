import unittest
from analyze_kc_peace_noncoercion_replay_receipt_kind_r13 import load,run
class Control(unittest.TestCase):
    def test_exact(self):
        f=load();self.assertEqual(run(f),f.get('counts',f.get('expected')))
if __name__=='__main__':unittest.main()
