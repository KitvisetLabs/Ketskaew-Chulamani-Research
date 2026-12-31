import json
from pathlib import Path
from fractions import Fraction

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_older_road_budget_units_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    rows=data["sources"]
    by_unit={unit:sum(r["budget_thb"] for r in rows if r["unit"]==unit) for unit in {r["unit"] for r in rows}}
    km=rows[0]
    return {"selected_budget":sum(r["budget_thb"] for r in rows),"by_unit_budget":by_unit,
            "budget_per_declared_km":Fraction(km["budget_thb"],1)/Fraction(str(km["quantity"])),
            "mixed_unit_rate":None,"actual_spend":None,"actual_site_access":None}

if __name__=="__main__":
    print(analyze(load()))
