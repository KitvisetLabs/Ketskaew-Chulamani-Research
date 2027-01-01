"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    total=r["mains"]+r["natural"]
    return {"total":total,"per_person":round(total/r["pop"],2),"daily_l":round(1000*total/r["pop"]/365,2),"reuse":r["reuse"] if r["meter"] is True else None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ruts_water_reuse_meter_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
