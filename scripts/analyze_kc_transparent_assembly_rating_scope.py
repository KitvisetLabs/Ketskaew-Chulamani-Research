"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    state="stop" if r["rights"] is False else "review_only" if all(r[k] is True for k in ("rights","whole","matched","safety")) else "hold"
    return {"state":state,"design_approved":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_transparent_assembly_rating_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
