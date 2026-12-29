"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    state="stop" if any(r[k] is False for k in ("belief","criticism","refusal")) else "review_only" if all(r[k] is True for k in ("belief","criticism","refusal","equal_access")) else "hold"
    return {"state":state,"efficacy":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_freedom_of_belief_access_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
