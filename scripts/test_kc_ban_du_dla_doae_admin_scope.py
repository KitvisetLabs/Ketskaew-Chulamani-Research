import unittest
from analyze_kc_ban_du_dla_doae_admin_scope import fixture,evaluate
class Tests(unittest.TestCase):
    def test_result(self):
        f=fixture()
        self.assertEqual(evaluate(f),f["expected"])
    def test_place_not_asset(self):
        f=fixture()
        for k in ("actual_stock","actual_delivery","current_population","actual_entitlement","actual_permission","actual_efficacy"): self.assertIsNone(f[k])
        self.assertIsNone(evaluate(f)["actual_shared_asset"])
