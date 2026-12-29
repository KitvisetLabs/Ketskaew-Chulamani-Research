"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    d=r["total"]
    if type(d) is not int or d<=0 or not r["areas"]:
        return None
    seen=set()
    n=0
    for feature,a,category,verified in r["areas"]:
        if feature in seen or type(a) is not int or a<0 or category not in ("open","street") or verified is None:
            return None
        seen.add(feature)
        if verified is True:
            n+=a
    return str(Fraction(n,d)) if n<=d else None

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/public_space_area_overlap_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
