import unittest
from analyze_kc_buriram_br5025_br5062_reference_history import load,run
class TestEvidence(unittest.TestCase):
    def test_exact(self):
        f=load(); self.assertEqual(run(f),f['expected'])
    def test_null(self):
        f=load(); self.assertIsNone(f['peace_efficacy'])
