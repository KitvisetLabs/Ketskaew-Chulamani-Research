"""Original offline research fixture; no operational or empirical claim."""
import json
from pathlib import Path
from fractions import Fraction
def share(v):
    if len(v)!=8 or any(type(x) is not int or x<0 for x in v) or sum(v[:5])==0:
        return None
    return Fraction(sum(v[2:5]),sum(v[:5]))
def evaluate(r):
    q1,q2=r["q1"],r["q2"]
    a,b=share(q1),share(q2)
    if a is None or b is None or sum(q1)!=sum(q2):
        return None
    return [str(a),str(b),str((a+b)/2)]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/sdg1672_inclusive_response_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
