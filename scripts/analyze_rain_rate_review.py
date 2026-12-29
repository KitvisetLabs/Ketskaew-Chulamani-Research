"""KC-CF-R23 synthetic decoded half-hour precipitation rates; no KC actual data."""
from pathlib import Path
import json
import math
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/rain_rate_review.json"
def aggregate(rates,unit):
    if unit!="mm/h" or len(rates)!=4 or any(r is None for r in rates):
        return None
    if any(type(r) not in (int,float) or not math.isfinite(r) or r<0 for r in rates):
        raise ValueError("invalid decoded rate")
    return [sum(rates)*.5,max(rates)]
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text())
    assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=aggregate(c["rates"],c["unit"])
        assert result==c["expected"]
        print(c["id"],result)
