"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["voluntary"] is False:
        return "stop"
    if r["voluntary"] is not True:
        return "hold"
    if r["cohesion"] is False or r["closeness"] is False:
        return "adverse"
    if all(r[k] is True for k in ("fear_reduced","cohesion","closeness")):
        return "comparative_only"
    return "partial" if r["fear_reduced"] is True else "hold"
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_zimbabwe_pilot_adverse_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
