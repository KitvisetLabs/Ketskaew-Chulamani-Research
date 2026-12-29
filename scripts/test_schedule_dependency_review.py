import json
import unittest
from analyze_schedule_dependency_review import FIXTURE,earliest
class TestScheduleReview(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text())
        self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(earliest([[key,t+c["delta"].get(key,0),deps] for key,t,deps in d["nodes"]]),c["expected"])
    def test_unknown(self):
        self.assertIsNone(earliest([["A",None,[]]]))
    def test_invalid(self):
        for case in ([["A",1,["A"]]],[["A",2,["B"]]],[["A",-1,[]]],[["A",True,[]]]):
            with self.subTest(case=case),self.assertRaises(ValueError):
                earliest(case)
