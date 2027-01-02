"""Historical livestock planned activity roles (no operations)."""
import json,hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_livestock_planned_role_scope_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    years={}; basic={}; ict={}; strategic={}; integrated={}
    for r in f["rows"]:
        y=str(r["fy"]); v=r["budget_thb"]
        years[y]=years.get(y,0)+v
        basic[y]=basic.get(y,0)+(v if r["category"]=="basic" else 0)
        strategic[y]=strategic.get(y,0)+(v if r["category"]=="strategic" else 0)
        integrated[y]=integrated.get(y,0)+(v if r["category"].startswith("integrated-") else 0)
        ict[y]=ict.get(y,0)+(v if r["role"]=="ICT" else 0)
    return dict(rows=len(f["rows"]),year_totals=years,year_basic=basic,year_ict=ict,year_strategic=strategic,year_integrated=integrated,ict_ratio_66_65=str(Fraction(ict["66"],ict["65"])))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
