"""Historical planned roles and reference scope; no new-row credit."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_na_pho_subject_reference_reconciliation_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]
    assert len({r["row_id"] for r in rows})==len(rows)
    totals={}
    for r in rows:
        y=str(r["fy"]); target=totals.setdefault(r["scope"],{})
        target[y]=target.get(y,0)+r["budget_thb"]
    return dict(rows=len(rows),places=sum(r["count"] for r in rows if r["unit"]=="place"),km=str(sum(Fraction(str(r["count"])) for r in rows if r["unit"]=="km")),by_scope=totals,direct_vs_coded_reference_66=str(Fraction(totals["direct"]["66"],totals["reference"]["66"])),new_row_credit=sum(r["prior_credit"]!="reconciliation only; no new-row credit" for r in rows))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
