import unittest
from analyze_nong_yai_dual_season_review import deficits,evaluate
class TestSeason(unittest.TestCase):
    def test_fixture(self):
        for name,got,expected in evaluate():
            with self.subTest(name=name): self.assertEqual(got,expected)
    def test_same_total_not_same_outcome(self):
        self.assertEqual(120+80,80+120)
        self.assertEqual(deficits(100,120,100,80),(0,20))
        self.assertEqual(deficits(100,80,100,120),(20,0))
    def test_unknown_is_not_zero(self):
        self.assertEqual(deficits(100,120,100,None),(None,None))
        self.assertEqual(deficits(100,-1,100,120),(None,None))
