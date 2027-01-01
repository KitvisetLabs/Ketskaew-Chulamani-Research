"""Original offline research fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    n,d=r["passing"],r["total"]
    if type(n) is not int or type(d) is not int or not 0<=n<=d or d<=0 or r["selection"]!="all_tested" or r["same_scope"] is not True:
        return None
    return str(Fraction(n,d))

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/dgr_quality_selection_gate_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
