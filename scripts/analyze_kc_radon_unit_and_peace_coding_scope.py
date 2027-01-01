"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    lo,hi,m=(r[k] for k in ("min","max","mean"))
    return dict(inside=lo<=m<=hi if None not in (lo,hi,m) else None,min_over_mean=round(lo/m,2) if lo is not None and m else None,site=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_radon_unit_and_peace_coding_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
