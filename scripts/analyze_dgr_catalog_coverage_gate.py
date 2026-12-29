"""Original offline research fixture, no live activity."""
import json
from pathlib import Path
def evaluate(r):
    return "reconciliation_candidate" if type(r["local_records"]) is int and r["local_records"]>=0 and r["coverage"]==r["target"] else "hold"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/dgr_catalog_coverage_gate_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
