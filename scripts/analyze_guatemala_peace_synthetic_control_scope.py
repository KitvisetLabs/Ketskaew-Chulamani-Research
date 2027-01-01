"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal
def evaluate(r):
    if r["counterfactual"] is None:
        return None
    o,c=Decimal(r["observed"]),Decimal(r["counterfactual"])
    if c<=0:
        return None
    return [format(o-c,".2f"),format((c-o)/c*100,".2f")]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/guatemala_peace_synthetic_control_scope_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
