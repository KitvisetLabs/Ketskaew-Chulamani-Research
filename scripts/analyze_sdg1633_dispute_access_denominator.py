"""Original offline research fixture; no operational or empirical claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    d,a,v,u=(r[k] for k in ("disputes","access","voluntary","unknown"))
    if any(type(x) is not int or x<0 for x in (d,a,v,u)) or a+v+u>d:
        return None
    min_d,max_d=d-v-u,d-v
    if min_d<=0:
        return None
    return [str(Fraction(a,max_d)),str(Fraction(a,min_d))]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/sdg1633_dispute_access_denominator_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
