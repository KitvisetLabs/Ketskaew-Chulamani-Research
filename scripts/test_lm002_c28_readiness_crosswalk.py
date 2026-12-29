import unittest
from analyze_lm002_c28_readiness_crosswalk import classify,evaluate
class TestReadiness(unittest.TestCase):
    def test_fixture(self):
        for name,got,expected in evaluate():
            with self.subTest(name=name): self.assertEqual(got,expected)
    def test_peace_precedes_ready(self):
        self.assertEqual(classify(False,True,True,True),'hold')
    def test_safety_failure_stops_even_with_approval_marker(self):
        self.assertEqual(classify(True,True,False,True),'stop')
