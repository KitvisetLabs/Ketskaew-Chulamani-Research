"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    gross=6545/r["area"]
    accepted=round(gross*r["accepted"],6) if r["quality"] is True and r["accepted"] is not None else None
    return {"gross_l_m2":round(gross,6),"qualified_l_m2":accepted,"actual_kc_supply":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ridge_dew_area_quality_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
