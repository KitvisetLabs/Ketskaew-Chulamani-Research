"""KC R31 scanned plan target arithmetic only, no actual work or water storage."""
from pathlib import Path
import json
import math
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/local_plan_target_review.json"
def plan_rect_volume(w,l,d):
    if any(x is None for x in (w,l,d)): return None
    if any(type(x) not in (float,int) or not math.isfinite(x) or x<=0 for x in (w,l,d)): raise ValueError("invalid plan quantity")
    return w*l*d
if __name__=="__main__":
    data=json.loads(FIXTURE.read_text()); assert all(v is None for v in data["actual"].values()); p=data["reported"]["nong_yai_plan"]
    v=plan_rect_volume(p["width_m"],p["length_m"],p["average_depth_m"]); assert v==p["reported_excavated_material_m3"]; print("printed plan rectangle arithmetic",v,"m³; actual storage null")
