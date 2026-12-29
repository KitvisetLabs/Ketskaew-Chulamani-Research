"""KC R29 actual regional source arithmetic and scope/period distinction, no site estimate."""
from pathlib import Path
import json
import math
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/na_phu_resource_reference.json"
def trend_comparison_status(a,b):
    if a.get("period")!=b.get("period") or a.get("site_scope")!=b.get("site_scope") or a.get("site_scope") is None:
        return "hold_different_or_missing_period_scope"
    return "matching_labels_not_temporal_trend"
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); a=d["ldd"]; b=d["tmd"]; v=d["derived"]; assert all(x is None for x in d["actual"].values())
    assert a["public_borehole_records"]+a["private_borehole_records"]==v["registry_records_total"]
    assert a["lowland_mapped_soil_units"]+a["upland_mapped_soil_units"]==a["reported_total_mapped_soil_units"]==v["soil_map_units_total"]
    assert math.isclose(a["annual_mean_rain_mm"]-b["annual_mean_rain_mm"],v["regional_minus_station_normals_mm"])
    assert trend_comparison_status(a,b)=="hold_different_or_missing_period_scope"
    print("regional-minus-station normal mm",v["regional_minus_station_normals_mm"],trend_comparison_status(a,b))
