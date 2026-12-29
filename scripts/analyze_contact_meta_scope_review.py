"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    n,d=r["n"],r["d"]
    return str(Fraction(n,d)) if type(n) is int and type(d) is int and 0<=n<=d and d>0 else None
def pooled_scope_difference():
    return Fraction("0.39")-Fraction("0.20")

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/contact_meta_scope_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
    assert str(pooled_scope_difference())=="19/100"
