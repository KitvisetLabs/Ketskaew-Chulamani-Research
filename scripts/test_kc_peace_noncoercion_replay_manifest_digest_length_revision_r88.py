import json,unittest
from pathlib import Path
from analyze_kc_peace_noncoercion_replay_manifest_digest_length_revision_r88 import result
class Comparator(unittest.TestCase):
    def test_exact(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"RESEARCH/kc_peace_noncoercion_replay_manifest_digest_length_revision_r88_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_authority"])
        self.assertIsNone(f["actual_decision"])
