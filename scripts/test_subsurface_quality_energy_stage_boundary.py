import unittest
from analyze_subsurface_quality_energy_stage_boundary import cases,evaluate,source_ratio

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_actual_source_arithmetic(self):
        self.assertEqual(tuple(map(str,source_ratio())),("8/69","251/1725"))
