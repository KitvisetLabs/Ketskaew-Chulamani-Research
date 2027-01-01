"""Historical portfolio reconciliation, distinct units, no double credit."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_br4023_role_portfolio_reconciliation_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]
    rural,separate={},{}
    for r in rows:
        y=str(r["fy"]); target=rural if r["portfolio"]=="rural" else separate
        target[y]=target.get(y,0)+r["budget_thb"]
    return dict(rows=len(rows),places=sum(r["count"] for r in rows if r["unit"]=="place"),km=str(sum(Fraction(str(r["count"])) for r in rows if r["unit"]=="km")),routes=sum(r["count"] for r in rows if r["unit"]=="route"),rural_years=rural,separate_years=separate,shares=[str(Fraction(r["budget_thb"],r["parent_thb"])) for r in rows],previous_comparator_rows=sum(r["previous_comparator"] for r in rows))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
