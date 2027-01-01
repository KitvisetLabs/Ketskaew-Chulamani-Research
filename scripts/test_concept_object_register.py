import json,unittest
from pathlib import Path
from analyze_concept_object_register import analyze
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class ConceptTest(unittest.TestCase):
    def setUp(self):
        def get(name):return json.loads((BASE/name).read_text())
        self.d=get('concept_object_register.json'); self.s=get('construction_sheet.json'); self.t=get('requirement_cost_trace.json')
    def test_counts(self):
        r=analyze(self.d,self.s,self.t)
        self.assertEqual(r['concept_objects'],17)
        self.assertEqual(r['concept_object_counts']['pillar'],7)
        self.assertEqual(r['concept_object_counts']['subsidiary_stupa'],7)
        self.assertEqual(r['actual_takeoff_rows'],0)
    def test_missing(self):
        self.d['objects'].pop()
        with self.assertRaisesRegex(ValueError,'identity/count'):analyze(self.d,self.s,self.t)
    def test_wrong_pair(self):
        self.d['objects'][0]['symbolic_pair']='S-02'
        with self.assertRaisesRegex(ValueError,'pairing'):analyze(self.d,self.s,self.t)
    def test_fake_quantity(self):
        self.d['objects'][0]['actual_quantity']=1
        with self.assertRaisesRegex(ValueError,'takeoff'):analyze(self.d,self.s,self.t)
    def test_cosmology_not_floors(self):
        self.d['physical_floor_count']=31
        with self.assertRaisesRegex(ValueError,'floor'):analyze(self.d,self.s,self.t)
    def test_package(self):
        self.d['objects'][0]['cost_package']='B99'
        with self.assertRaisesRegex(ValueError,'unmapped'):analyze(self.d,self.s,self.t)
