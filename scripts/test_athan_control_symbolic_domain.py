import unittest
from analyze_athan_control_symbolic_domain import load,symbolic
class TestSymbolic(unittest.TestCase):
    def test_fixture(self):
        for name,args,expected in load()['cases']:
            with self.subTest(name=name): self.assertEqual(symbolic(*args),expected)
    def test_cancellation_singularity(self):
        self.assertIsNone(symbolic(1,1,2,-3,1,1))
    def test_non_identifiability(self):
        x=symbolic(2,1,2,3,1,24); y=symbolic(-2,-1,-2,-3,1,24)
        self.assertEqual(x[2:],y[2:])
        self.assertNotEqual(x[:2],y[:2])
