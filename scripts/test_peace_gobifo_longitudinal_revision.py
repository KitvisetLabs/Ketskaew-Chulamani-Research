import unittest
from analyze_peace_gobifo_longitudinal_revision import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_normal_intervals(self):
        from analyze_peace_gobifo_longitudinal_revision import interval
        self.assertEqual(interval(.204,.040),[.1256,.2824])
        self.assertEqual(interval(.059,.024),[.01196,.10604])
