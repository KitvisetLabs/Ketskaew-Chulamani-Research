"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["voluntary"] is False:
        return "stop"
    if r["voluntary"] is not True:
        return "hold"
    if r["year"]==2009 and r["positive"] is False:
        return "material_only"
    if r["year"]==2016 and r["positive"] is True:
        return "modest_comparative"
    return "hold"
def interval(effect,se):
    return [round(effect-1.96*se,5),round(effect+1.96*se,5)]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_gobifo_longitudinal_revision_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
