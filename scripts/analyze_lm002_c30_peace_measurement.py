"""Original offline research fixture. No operational or empirical claim."""
import json
from pathlib import Path
from fractions import Fraction
def ratio(n,d):
    if type(n) is not int or type(d) is not int or d<=0 or not 0<=n<=d:
        return None
    return str(Fraction(n,d))
def evaluate(r):
    b=ratio(r["beneficiaries"],r["participants"])
    c=ratio(r["complaints"],r["active"])
    if r["harm"] is True or r["coercion"] is True or r["claims"] is False:
        return ["stop",b,c]
    if r["harm"] is not False or r["coercion"] is not False or r["consent"] is not True or r["claims"] is not True or b is None or c is None:
        return ["hold",b,c]
    return ["review_only",b,c]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/lm002_c30_peace_measurement_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
