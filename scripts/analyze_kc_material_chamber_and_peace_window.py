"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    a,v,n=r["area"],r["volume"],r["ach"]
    return dict(loading=round(a/v,6) if a and v else None,multiplier=round(n*v/a,6) if a and v and n is not None else None,room=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_material_chamber_and_peace_window_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
