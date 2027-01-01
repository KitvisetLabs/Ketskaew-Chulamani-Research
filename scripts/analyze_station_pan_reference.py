"""R27 regional station climatological arithmetic, not a water budget."""
from pathlib import Path
import json
import math
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/station_pan_reference.json"
def depth_difference(rain,pan):
    if rain is None or pan is None: return None
    if any(type(x) not in (int,float) or not math.isfinite(x) or x<0 for x in (rain,pan)): raise ValueError("invalid depth summary")
    return rain-pan
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); assert all(v is None for v in d["actual"].values())
    for c in d["comparisons"]:
        result=depth_difference(c["rain_mm"],c["pan_mm"]); assert math.isclose(result,c["expected_difference_mm"]); print(c["period"],result,"not site water balance")
