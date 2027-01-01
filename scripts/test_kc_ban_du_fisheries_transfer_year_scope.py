import unittest
from analyze_kc_ban_du_fisheries_transfer_year_scope import fixture,evaluate

class TestFixture(unittest.TestCase):
    def test_scope(self):
        f=fixture()
        self.assertEqual(evaluate(f["observed_rows"]),f["expected_counts"])
    def test_distinct_years_and_nulls(self):
        f=fixture()
        for r in f["observed_rows"]:
            self.assertEqual(r["listing_year_be"],2546)
            self.assertLess(r["row_year_be"],r["listing_year_be"])
            for k in ("asset_id","acceptance_date","current_volume_m3"):
                self.assertIsNone(r[k])
        for k in ("actual_site_water_stock","actual_site_entitlement","actual_site_quality","actual_construction_permission","actual_peace_efficacy"):
            self.assertIsNone(f[k])
