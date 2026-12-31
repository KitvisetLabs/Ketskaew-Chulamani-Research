import unittest
from fractions import Fraction
from analyze_kc_na_pho_road_budget_edition_units import analyze

class TestDocumentScope(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze(), dict(document_rows=3, explicit_km_rows=2,
                         naive_document_sum=90000000,
                         document_rates=[Fraction(30000000)]*2,
                         historical_rate=Fraction(40000000,3),
                         nominal_rate_ratio=Fraction(9,4), destination_variants=2,
                         actual_spend=None))
