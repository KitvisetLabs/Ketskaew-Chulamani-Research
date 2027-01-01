"""Historical planned role/reference scope only."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_br4048_role_reference_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]
    years={}
    for r in rows:
        y=str(r["fy"]); years[y]=years.get(y,0)+r["budget_thb"]
    a,b=[r for r in rows if r["role"]=="maintenance" and r["fy"] in (65,66)]
    return dict(rows=len(rows),places=sum(r["count"] for r in rows if r["unit"]=="place"),years=years,shares=[str(Fraction(r["budget_thb"],r["parent_thb"])) for r in rows],district_labels=len({r["district_label"] for r in rows}),reference_labels=len({r["reference"] for r in rows}),maintenance_nominal_66_to_65=str(Fraction(b["budget_thb"],a["budget_thb"])),maintenance_share_66_to_65=str(Fraction(b["budget_thb"],b["parent_thb"])/Fraction(a["budget_thb"],a["parent_thb"])))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
