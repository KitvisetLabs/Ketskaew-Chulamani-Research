import json, unittest
from pathlib import Path
from analyze_kc_peace_noncoercion_replay_tuple_encoding_receipt_length_r51 import result
class Comparator(unittest.TestCase):
    def test_counts(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"RESEARCH/kc_peace_noncoercion_replay_tuple_encoding_receipt_length_r51_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_authority"])
        self.assertIsNone(f["actual_people"])
        self.assertIsNone(f["peace_efficacy"])
