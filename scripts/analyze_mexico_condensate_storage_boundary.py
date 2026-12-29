"""Original offline research fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    c,g=r["capacity"],r["gross"]
    if type(c) is not int or type(g) is not int or c<0 or g<=0:
        return None
    return str(Fraction(c,g))
def actual_turnover(withdrawals,other_inputs,overflow):
    if any(v is None for v in (withdrawals,other_inputs,overflow)):
        return None
    return "qualified_hydraulic_model_required"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/mexico_condensate_storage_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
    assert actual_turnover(None,None,None) is None
