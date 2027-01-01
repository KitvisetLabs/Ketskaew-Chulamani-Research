"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="season":
        return {"cooler":r["temp_delta"]<0,"less_energy":r["energy_delta"]<0,"site":None,"approved":False}
    if r["kind"]=="annual":
        return {"difference_pp":round(r["cooling_saving"]-r["total_saving"],2),"annual_from_season":None,"approved":False}
    return {"local_pct":round(100*r["locals"]/r["enrolled"],2),"dose_ratio":r["hours_high"]/r["hours_low"],"proven_benefit":False,"kc_efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_seasonal_glazing_and_peace_duration_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
