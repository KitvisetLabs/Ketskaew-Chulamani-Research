import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_bridge_widening_role_history_fixture.json"
def analyze(d):
    s=d["sources"]
    m=[{x[0]:(x[1],x[2]) for x in a["rows"]} for a in s]
    return dict(residuals=[a["heading"]-sum(x[2] for x in a["rows"]) for a in s],row_counts=[len(a["rows"]) for a in s],planned_units=[sum(x[1] for x in a["rows"]) for a in s],shared_64_65=sorted(set(m[0])&set(m[1])),shared_64_66=sorted(set(m[0])&set(m[2])),shared_65_66=sorted(set(m[1])&set(m[2])),br3001_rates=[str(Fraction(a["BR3001"][1],a["BR3001"][0])) for a in m[1:]],fy66_other_role_overlap=sorted(set(m[2])&{x["road"] for x in d["other_roles"] if x["year"]==2566}))
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
    assert r==d["expected"],r
    print(r)
