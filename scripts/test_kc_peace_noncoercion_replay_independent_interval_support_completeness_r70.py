import json, unittest
from pathlib import Path
from analyze_kc_peace_noncoercion_replay_independent_interval_support_completeness_r70 import result
class Comparator(unittest.TestCase):
    def test_counts(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"RESEARCH/kc_peace_noncoercion_replay_independent_interval_support_completeness_r70_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_authority"])
        self.assertIsNone(f["actual_city_forecast"])
        self.assertIsNone(f["actual_decision"])
        self.assertIsNone(f["actual_people"])
        self.assertIsNone(f["peace_efficacy"])
