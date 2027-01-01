"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    d,v,t=r["d"],r["v"],r["t"]
    ok=not r["mask"] and all(type(x) is int for x in (d,v,t)) and 0<=d<=v<=t and v>0
    return dict(valid_fraction=f"{d}/{v}" if ok else None,all_scene_fraction=f"{d}/{t}" if ok else None,actual_hazard=None,actual_water=None,rights=None,peace_effect=None,hold=True)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_surface_water_denominator_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
