"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    state="stop" if r["rights"] is False or r["safety"] is False else "review_only" if all(r[k] is True for k in ("rights","control","adverse_checked","safety")) else "hold"
    return {"state":state,"efficacy":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_contact_cooperation_competition_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
