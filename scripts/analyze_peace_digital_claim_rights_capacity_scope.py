"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["rights"] is False or r["detention"] is True:
        return "stop"
    if r["rights"] is not True or r["detention"] is None:
        return "hold"
    if r["capacity"] is False or r["cost_ok"] is False:
        return "adverse"
    return "compare_only" if all(r[k] is True for k in ("benefit","capacity","cost_ok")) else "hold"
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_digital_claim_rights_capacity_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
