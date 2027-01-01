import json
import unittest
from analyze_fountain_health_review import FIXTURE,classify
class TestFountainReview(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text())
        self.assertEqual(len(d["topics"]),8)
        self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(classify(d["topics"],c["flags"]),c["expected"])
    def test_missing_nonboolean_extra(self):
        for f in ({},{"x":1},{"x":True,"y":True}):
            self.assertEqual(classify(["x"],f),"hold")
    def test_no_clearance(self):
        self.assertEqual(classify(["x"],{"x":True}),"review_bundle_marked_not_clearance")
