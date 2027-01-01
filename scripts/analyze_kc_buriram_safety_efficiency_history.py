import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_safety_efficiency_history_fixture.json"
def analyze(d):
    a,b,c=[d[k] for k in ("source64","source65","source66")]
    return dict(residual64=a["heading"]-sum(x[1] for x in a["rows"]),residual65=b["parent"]-sum(x[1] for x in b["activities"]),residual66=c["heading"]-sum(x[1] for x in c["rows"]),planned_rows64=len(a["rows"]),planned_rows66=len(c["rows"]),common_codes=sorted({x[0] for x in a["rows"]}&{x[0] for x in c["rows"]}),separate_efficiency_heading65="safety efficiency" in {x[0] for x in b["activities"]})
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
