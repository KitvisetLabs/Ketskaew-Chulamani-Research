import json
from fractions import Fraction
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_du_health_dashboard_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    rows=data["source"]["snapshots"]
    return [{"displayed_percent":r["displayed_percent"],
             "mixed_column_formula_proxy_percent":Fraction(100*(r["families_2021"]+r["population_three_doctors"]),r["population"]),
             "population_column_ratio_percent":Fraction(100*r["population_three_doctors"],r["population"]),
             "actual_coverage":None} for r in rows]

if __name__=="__main__":
    print(analyze(load()))
