import json, unittest
from pathlib import Path
from analyze_kc_peace_noncoercion_replay_frame_metadata_source_tuple_revision_r60 import result
class Comparator(unittest.TestCase):
    def test_counts(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"RESEARCH/kc_peace_noncoercion_replay_frame_metadata_source_tuple_revision_r60_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_authority"])
        self.assertIsNone(f["actual_people"])
        self.assertIsNone(f["peace_efficacy"])
