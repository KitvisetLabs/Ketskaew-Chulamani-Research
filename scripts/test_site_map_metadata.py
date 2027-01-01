import json,unittest
from pathlib import Path
from analyze_site_map_metadata import analyze,compare,distance
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class MapTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'site_map_metadata_reference.json').read_text())
    def test_reference(self):
        r=analyze(self.d)
        self.assertEqual(r['nominal_ground_m_per_mm'],{'DMR catalog':'50','DPT catalog':'4'})
        self.assertEqual(r['fictional_metadata_review'],{'metadata_marked_only':2,'hold':2})
        self.assertFalse(r['site_confirmed'])
    def test_missing_datum(self):
        c=self.d['synthetic_cases'][2];c['reviewed_transform']=True
        self.assertEqual(compare(c),'hold')
    def test_invalid_scale(self):
        with self.assertRaisesRegex(ValueError,'nominal'):distance(0,1)
    def test_actual_coords(self):
        self.d['actual']['coordinates']='unverified'
        with self.assertRaisesRegex(ValueError,'site evidence'):analyze(self.d)
