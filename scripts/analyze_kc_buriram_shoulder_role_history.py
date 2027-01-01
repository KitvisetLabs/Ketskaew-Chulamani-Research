import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_shoulder_role_history_fixture.json"
def analyze(d):
    s=d["sources"];m=[{r[0]:(r[1],r[2]) for r in a["rows"]} for a in s]
    return dict(residuals=[a["heading"]-sum(r[2] for r in a["rows"]) for a in s],row_counts=[len(a["rows"]) for a in s],planned_units=[sum(r[1] for r in a["rows"]) for a in s],common_64_65=sorted(set(m[0])&set(m[1])),common_64_66=sorted(set(m[0])&set(m[2])),common_65_66=sorted(set(m[1])&set(m[2])),br3001_planned_budget=[a["BR3001"][1] for a in m],br3001_planned_units=[a["BR3001"][0] for a in m])
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
    assert r==d["expected"],r
    print(r)
