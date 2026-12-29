"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    gross=round(r["ceiling"]+r["table"]+r["cooling"],1)
    net=round(gross-r["pv"],1)
    saving=round(r["baseline"]-net,1)
    return [gross,net,saving,round(r["baseline"]-gross,1),round(100*r["pv"]/saving,2),round(100*saving/r["baseline"],2)]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_glazing_office_energy_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
