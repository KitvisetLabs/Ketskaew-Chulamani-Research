"""R26 selected TMD station climatology consistency, no actual site estimation."""
from pathlib import Path
import json
import math
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/station_climate_reference.json"
def share(months,annual):
    if annual is None or any(x is None for x in months): return None
    if any(type(x) not in (int,float) or not math.isfinite(x) or x<0 for x in months) or type(annual) not in (float,int) or not math.isfinite(annual) or annual<=0 or sum(months)>annual: raise ValueError("invalid comparable station-normal data")
    return sum(months)/annual
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); assert all(v is None for v in d["actual"].values())
    s=d["station"]; m=s["monthly_mean_rain_mm"]; r=share([m["Aug"],m["Sep"]],s["annual_mean_rain_mm"])
    assert math.isclose(r,d["derived"]["aug_sep_share_of_annual_mean"]); assert s["sunshine_hours"] is None
    print("station normal Aug/Sep share",r,"site unknown")
