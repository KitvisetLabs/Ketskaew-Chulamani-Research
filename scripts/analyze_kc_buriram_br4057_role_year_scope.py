"""Historical planned budget scope only."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_br4057_role_year_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]
    assert len({(r["fy"],r["role"]) for r in rows})==len(rows)
    years={}
    for row in rows:
        y=str(row["fy"])
        years[y]=years.get(y,0)+row["budget_thb"]
    return dict(rows=len(rows),places=sum(r["planned_places"] for r in rows),years=years,shares=[str(Fraction(r["budget_thb"],r["parent_thb"])) for r in rows],district_labels=len({r["district_label"] for r in rows}))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
