import json,unittest
from pathlib import Path
from analyze_windcatcher_literature import analyze,normalized
BASE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility'
class WindReferenceTest(unittest.TestCase):
    def setUp(self):self.d=json.loads((BASE/'windcatcher_literature_reference.json').read_text())
    def test_reference(self):
        r=analyze(self.d)
        self.assertEqual(r['study_measurement_points'],12)
        self.assertEqual(r['normalized_reported_max_reduction_indices'],[70,58])
        self.assertIsNone(r['actual_site_airflow'])
    def test_actual(self):
        self.d['actual']['measured_airflow_m3_s']=1
        with self.assertRaisesRegex(ValueError,'site evidence'):analyze(self.d)
    def test_invalid(self):
        with self.assertRaisesRegex(ValueError,'index'):normalized(100,101)
    def test_source_context(self):
        self.d['published_observations']['experimental_method']['inlet_measurement_points']=0
        with self.assertRaisesRegex(ValueError,'context'):analyze(self.d)
