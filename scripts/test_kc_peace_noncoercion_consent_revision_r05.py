import unittest
from analyze_kc_peace_noncoercion_consent_revision_r05 import load,run
class TestEvidence(unittest.TestCase):
    def test_exact(self):
        f=load();self.assertEqual(run(f),f['expected']);self.assertIsNone(f['peace_efficacy'])
