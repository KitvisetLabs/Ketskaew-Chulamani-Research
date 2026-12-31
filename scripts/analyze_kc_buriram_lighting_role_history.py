import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_lighting_role_history_fixture.json"
def analyze(d):
    src=d["sources"]
    maps=[{x[0]:(x[1],x[2]) for x in s["rows"]} for s in src]
    shared=sorted(set(maps[0])&set(maps[1]))
    return dict(lighting_residuals=[s["heading"]-sum(r[2] for r in s["rows"]) for s in src],lighting_planned_units=[sum(r[1] for r in s["rows"]) for s in src],lighting_rows=[len(s["rows"]) for s in src],shared_lighting_codes=shared,shared_code_unit_rates=[str(Fraction(m["BR3009"][1],m["BR3009"][0])) for m in maps],br5024_distinct_roles_64=int("BR5024" in maps[0])+sum(x["year"]==2564 and x["road"]=="BR5024" for x in d["other_roles"]))
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
    assert r==d["expected"],r
    print(r)
