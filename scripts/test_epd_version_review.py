import json
import unittest
from analyze_epd_version_review import FIXTURE,check_pcr
class TestEPDVersions(unittest.TestCase):
    def test_observed_discrepancies(self):
        d=json.loads(FIXTURE.read_text())
        self.assertTrue(all(v is None for v in d["actual"].values()))
        self.assertEqual(len(d["records"]),2)
        for r in d["records"]:
            with self.subTest(id=r["id"]):
                self.assertEqual(check_pcr(r),"hold_version_discrepancy")
    def test_match_not_clearance(self):
        self.assertEqual(check_pcr({"catalog_pcr":"1.3.4","pdf_pcr":"1.3.4"}),"version_label_match_only")
    def test_unknown(self):
        self.assertEqual(check_pcr({"catalog_pcr":"1.3.4"}),"hold_missing_version")
