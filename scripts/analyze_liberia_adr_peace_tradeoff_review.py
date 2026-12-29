"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    return {"reported_benefit":"bounded_benefit","little_change":"not_detected_not_zero","rights_harm":"stop_for_nonharm_review"}.get(r["outcome"],"unmeasured")
def town_assignment_fraction():
    return Fraction(86,246)

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/liberia_adr_peace_tradeoff_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
    assert str(town_assignment_fraction())=="43/123"
