import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_maintenance_budget_denominator_history_fixture.json"
def analyze(d):
    s=d["sources"]
    residuals=[x["parent"]-x["equipment"]-x["land_works"] for x in s]
    rest=[x["land_works"]-x["routine"] for x in s]
    a,b=s[-2:]
    delta=[b[k]-a[k] for k in ("parent","equipment","routine")]+[rest[-1]-rest[-2]]
    return dict(parent_residuals=residuals,land_less_routine=rest,fy65_66_delta=delta,delta_residual=delta[0]-sum(delta[1:]),same_routine_km=a["routine_km"]==b["routine_km"])
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
    assert r==d["expected"],r
    print(r)
