import json
import unittest
from analyze_acoustic_decay_review import FIXTURE,classify
class TestAcousticDecay(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text()); self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]): self.assertEqual(classify(c["db"]),c["expected"])
    def test_same_endpoints_not_shape(self):
        self.assertNotEqual(classify([0,-10,-20]),classify([0,-5,-20]))
    def test_bad_value(self):
        with self.assertRaises(ValueError): classify([0,float("nan"),-20])
