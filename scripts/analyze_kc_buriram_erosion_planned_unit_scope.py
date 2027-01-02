"""Historical erosion role denominator and unit separation."""
import json,hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_erosion_planned_unit_scope_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    years={}; rates={}; stats={}
    for r in f["rows"]:
        y=str(r["fy"]); v=r["budget_thb"]; q=r["planned_quantity"]
        years[y]=years.get(y,0)+v
        rates[y+":"+r["role"]]=str(Fraction(v,q))
        s=stats.setdefault(y+":"+r["unit"],dict(quantity=0,budget_thb=0))
        s["quantity"]+=q; s["budget_thb"]+=v
    return dict(rows=len(f["rows"]),year_total=years,unit_role_rates=rates,year_unit_stats=stats)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
