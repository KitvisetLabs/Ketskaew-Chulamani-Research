"""Historical selected pond planned budget and conditional quotient only."""
import json,hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_farm_pond_planned_unit_scope_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    stats={}; rates={}; ns_q={}; ns_v={}
    for r in f["rows"]:
        y=str(r["fy"]); v=r["budget_thb"]; q=r["planned_ponds"]
        rate=Fraction(v,q)
        if y in rates: assert rates[y]==rate
        rates[y]=rate
        s=stats.setdefault(y,dict(quantity=0,budget_thb=0))
        s["quantity"]+=q; s["budget_thb"]+=v
        if r["place"]=="Nong Sai": ns_q[y]=q; ns_v[y]=v
    return dict(rows=len(f["rows"]),selected_stats=stats,observed_nominal_thb_per_pond={y:str(v) for y,v in rates.items()},conditional_parent_quotient={y:str(Fraction(v)/rates[y]) for y,v in f["parent_budget_thb"].items()},nong_sai_selected_planned_ponds=ns_q,nong_sai_selected_budget_thb=ns_v)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
