import unittest
from analyze_kc_peace_noncoercion_replay_frame_digest_envelope_r25 import load,run
class Control(unittest.TestCase):
    def test_exact(self):
        f=load();self.assertEqual(run(f),f['expected'])
if __name__=='__main__':unittest.main()
