"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    v=r["value"]
    match=r["listed"] is True and r["coverage"] is True and type(v) is int and 0<=v<=100
    return dict(synthetic_occurrence=v if match else None,actual_hazard=None,actual_water=None,rights=None,peace_effect=None,hold=True)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_surface_water_inventory_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
