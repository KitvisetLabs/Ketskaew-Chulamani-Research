"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    f,c=r["fine"],r["coarse"]
    return dict(difference=round(f-c,3) if f is not None and c is not None else None,nominal_nested=f<=c if f is not None and c is not None else None,actual=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_kalasin_particle_nesting_and_peace_trajectory_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
