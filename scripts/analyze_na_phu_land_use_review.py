"""KC-CF-R28 subdistrict source arithmetic, not a parcel suitability screen."""
from pathlib import Path
import json
import math
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/na_phu_land_use_reference.json"
def ratio(area,total):
    if area is None or total is None: return None
    if type(area) not in (int,float) or type(total) not in (int,float) or not math.isfinite(area) or not math.isfinite(total) or not 0<=area<=total or total<=0: raise ValueError("invalid same-boundary area")
    return area/total*100
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); a=d["area"]; v=d["derived"]; assert all(x is None for x in d["actual"].values())
    assert a["natural_water_rai"]+a["built_water_rai"]==a["water_rai"]
    assert math.isclose(ratio(a["water_rai"],a["total_rai"]),v["water_percent"])
    assert math.isclose(ratio(a["community_government_zone_rai"],a["total_rai"]),v["community_percent"])
    print("reported subdistrict aggregate ratios",v,"parcel not known")
