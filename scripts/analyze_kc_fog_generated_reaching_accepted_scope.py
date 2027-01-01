"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    g,j,c,a=(r[k] for k in ("generated","reaches","collected","accepted"))
    assert g>0 and 0<=c<=g
    if j is not None:
        assert c<=j<=g and j>0
    if a is not None:
        assert 0<=a<=c
    return [c/g,c/j if j is not None else None,a/g if a is not None else None]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_fog_generated_reaching_accepted_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
