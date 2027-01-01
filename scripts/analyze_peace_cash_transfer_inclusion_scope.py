"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["voluntary"] is False:
        return "stop"
    if r["voluntary"] is not True or r["nonrecipient"] is None or r["recipient"] is None:
        return "hold"
    if r["nonrecipient"] is False or r["recipient"] is False:
        return "adverse"
    return "compare_only"
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_cash_transfer_inclusion_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
