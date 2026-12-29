import json,unittest
from pathlib import Path
from analyze_transparent_material_reference import analyze,converted
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class MaterialTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'transparent_material_reference.json').read_text())
    def test_units(self):
        r=analyze(self.d)
        self.assertEqual(r['reference_kg_m2'],{'glass':'15','pc':'7.18'})
        self.assertEqual(r['missing_assembly_evidence'],7)
        self.assertFalse(r['construction_approved'])
    def test_wrong_unit(self):
        m=self.d['materials'][0];m['unit']='kg'
        with self.assertRaisesRegex(ValueError,'unknown unit'):converted(m,self.d['conversion'])
    def test_selected(self):
        self.d['actual_selected_material']='glass'
        with self.assertRaisesRegex(ValueError,'assertion'):analyze(self.d)
    def test_wrong_thickness(self):
        self.d['materials'][1]['reference_mm']=5
        with self.assertRaisesRegex(ValueError,'thickness'):analyze(self.d)
    def test_unsupported_assembly(self):
        self.d['required_evidence'][0]['actual_evidence']='assumed'
        with self.assertRaisesRegex(ValueError,'evidence'):analyze(self.d)
