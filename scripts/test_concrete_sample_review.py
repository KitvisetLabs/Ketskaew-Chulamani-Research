import json
import unittest
from analyze_concrete_sample_review import FIXTURE,group_mean
class TestConcreteSample(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text()); self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(group_mean(c["rows"]),c["expected"])
    def test_invalid_and_different_unit(self):
        self.assertIsNone(group_mean([["S1",28,"lab","150x300","MPa",True],["S1",28,"lab","150x300","MPa",34]]))
        self.assertIsNone(group_mean([["S1",28,"lab","150x300","MPa",30],["S1",28,"lab","150x300","psi",34]]))
