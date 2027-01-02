"""Historical budget grant category reconciliation, not actual capacity."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_na_pho_agricultural_cooperative_planned_roles_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]
    selected=[r for r in rows if r["na_pho"]]
    total=sum(r["budget_thb"] for r in selected)
    parent=f["parent_thb"]
    a,b=selected
    return dict(rows=len(rows),places=sum(r["planned_places"] for r in rows),category_sum=sum(r["budget_thb"] for r in rows),na_pho_rows=len(selected),na_pho_planned_thb=total,na_pho_share=str(Fraction(total,parent)),na_pho_warehouse_share=str(Fraction(a["budget_thb"],parent)),na_pho_yard_share=str(Fraction(b["budget_thb"],parent)),na_pho_minimum_area_thresholds={r["role"]:r["minimum_area_m2"] for r in selected})
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
