import unittest
from analyze_kc_na_pho_budget_edition_replication_scope import analyze,load

class TestEditions(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["document_count"],3)
        self.assertEqual(a["distinct_amount_vectors"],1)
        self.assertEqual(a["distinct_endpoint_vectors"],2)
        self.assertEqual(a["totals"],[47500000]*3)
        self.assertEqual(a["naive_sum"],142500000)
        self.assertEqual(a["name_mismatch_positions"],2)
        self.assertIsNone(a["actual_spend"])
        self.assertIsNone(a["actual_site_access"])
        for k in ("actual_spend","actual_completion","site_access","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
