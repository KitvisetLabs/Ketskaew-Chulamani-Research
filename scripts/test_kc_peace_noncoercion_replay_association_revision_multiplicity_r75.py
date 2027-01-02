import json,unittest
from pathlib import Path
from analyze_kc_peace_noncoercion_replay_association_revision_multiplicity_r75 import result
class Comparator(unittest.TestCase):
    def test_exact(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"RESEARCH/kc_peace_noncoercion_replay_association_revision_multiplicity_r75_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertIsNone(f["actual_authority"])
        self.assertIsNone(f["actual_decision"])
