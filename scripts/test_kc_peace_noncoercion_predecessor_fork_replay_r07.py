import unittest
from analyze_kc_peace_noncoercion_predecessor_fork_replay_r07 import load,run
class TestEvidence(unittest.TestCase):
    def test_exact(self):
        f=load();self.assertEqual(run(f),f['expected']);self.assertIsNone(f['peace_efficacy'])
