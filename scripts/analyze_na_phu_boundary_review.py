"""KC R30 administrative aggregate boundary discrepancy; no actual parcel mapping."""
from pathlib import Path
import json
import math
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/na_phu_boundary_discrepancy.json"
def difference(sao_km2,ldd_rai,factor):
    if sao_km2 is None or ldd_rai is None or factor is None: return None
    if any(type(x) not in (int,float) or not math.isfinite(x) or x<=0 for x in (sao_km2,ldd_rai,factor)): raise ValueError("bad area unit")
    return sao_km2-ldd_rai/factor
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); a=d["reported"]; v=d["derived"]; assert all(x is None for x in d["actual"].values())
    assert math.isclose(a["ldd_area_rai"]/a["rai_per_km2"],v["ldd_area_km2"])
    assert math.isclose(difference(a["sao_area_km2"],a["ldd_area_rai"],a["rai_per_km2"]),v["absolute_area_difference_km2"])
    print("regional source discrepancy",v,"km²; plot remains unknown")
