"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return "review_candidate" if all(r[k] is True for k in ("inventory","site","review","authority","quality")) else "hold"
def scale_distance_m(mm,denominator):
    return mm*denominator/1000

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/dgr_private_map_scope_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
    assert scale_distance_m(1,100000)==100
