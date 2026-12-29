"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["voluntary"] is False:
        return "stop"
    if r["voluntary"] is not True or r["behavior"] is not True:
        return "hold"
    if r["adverse_opinion"] is True or r["belief"] is not True:
        return "mixed"
    return "comparative_only"
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_virtual_contact_mixed_outcomes_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
