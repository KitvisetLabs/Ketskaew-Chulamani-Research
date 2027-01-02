"""Historical planned audit-support portfolio, not actual auditing or service."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_cooperative_audit_role_year_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    years={}; ict={}; software={}; vehicles={}
    for row in f["rows"]:
        y=str(row["fy"]); amount=row["budget_thb"]
        years[y]=years.get(y,0)+amount
        ict[y]=ict.get(y,0)+(amount if row["category"]=="ICT" else 0)
        software[y]=software.get(y,0)+(row["count"] if row["role"] in {"OS","office-software","antivirus"} else 0)
        vehicles[y]=vehicles.get(y,0)+(amount if row["category"]=="vehicle" else 0)
    return dict(rows=len(f["rows"]),year_totals=years,year_ict=ict,year_software_sets=software,ict_ratio=str(Fraction(ict["66"],ict["65"])),year_vehicle_budget=vehicles)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
