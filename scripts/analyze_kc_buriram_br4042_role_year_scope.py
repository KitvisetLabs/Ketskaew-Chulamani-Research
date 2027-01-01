"""Historical planned budget scope only."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_br4042_role_year_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]
    assert len({(r["fy"],r["role"]) for r in rows})==len(rows)
    years={}
    for row in rows:
        y=str(row["fy"])
        years[y]=years.get(y,0)+row["budget_thb"]
    a,b=[r for r in rows if r["role"]=="maintenance"]
    return dict(rows=len(rows),places=sum(r["planned_places"] for r in rows),years=years,shares=[str(Fraction(r["budget_thb"],r["parent_thb"])) for r in rows],maintenance_nominal_66_to_64=str(Fraction(b["budget_thb"],a["budget_thb"])),maintenance_share_66_to_64=str(Fraction(b["budget_thb"],b["parent_thb"])/Fraction(a["budget_thb"],a["parent_thb"])))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
