"""Historical planned risk and other role-year scopes."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_br4002_role_year_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]
    years={}
    for r in rows:
        y=str(r["fy"]); years[y]=years.get(y,0)+r["budget_thb"]
    a,b=[r for r in rows if r["role"]=="road-safety"]
    return dict(rows=len(rows),places=sum(r["count"] for r in rows if r["unit"]=="place"),years=years,shares=[str(Fraction(r["budget_thb"],r["parent_thb"])) for r in rows],safety_nominal_66_to_64=str(Fraction(b["budget_thb"],a["budget_thb"])),safety_share_66_to_64=str(Fraction(b["budget_thb"],b["parent_thb"])/Fraction(a["budget_thb"],a["parent_thb"])),district_labels=len({r["district_label"] for r in rows}))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
