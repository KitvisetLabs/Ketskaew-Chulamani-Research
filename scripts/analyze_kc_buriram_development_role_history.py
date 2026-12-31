import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_development_role_history_fixture.json"
def analyze(d):
    residuals=[]; quantities=[]; units=[]; budgets=[]; bridge=[]
    for s in d["sources"]:
        residuals.append(s["parent"]-sum(r["budget"] for r in s["roles"]))
        bridge.append(any(r["label"]=="medium bridge development" for r in s["roles"]))
        for r in s["roles"]:
            if r["label"]=="road-standard upgrading":
                assert r["budget"]==sum(x["budget"] for x in r["rows"])
                quantities.append(str(sum(Fraction(str(x["quantity"])) for x in r["rows"])))
                units.append(r["unit"]);budgets.append(r["budget"])
    return dict(parent_residuals=residuals,road_standard_quantity=quantities,road_standard_units=units,road_standard_budgets=budgets,medium_bridge_role_present=bridge,same_label_units_match=len(set(units))==1)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"))
    r=analyze(d);assert r==d["expected"],r
    print(r)
