import json
from fractions import Fraction
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_na_pho_road_budget_edition_units_fixture.json"
def analyze():
    data = json.loads(FIXTURE.read_text())
    rows = data["sources"]
    old = data["prior_r235"]
    explicit = [r for r in rows if r["unit"] == "km"]
    rates = [Fraction(r["budget_thb"], r["quantity"]) for r in explicit]
    old_rate = Fraction(old["budget_thb"]) / Fraction(str(old["quantity"]))
    return dict(document_rows=len(rows), explicit_km_rows=len(explicit),
                naive_document_sum=sum(r["budget_thb"] for r in rows),
                document_rates=rates, historical_rate=old_rate,
                nominal_rate_ratio=rates[0]/old_rate,
                destination_variants=len({r["destination"] for r in rows}),
                actual_spend=data["actual_spend"])

if __name__ == "__main__":
    print(analyze())
