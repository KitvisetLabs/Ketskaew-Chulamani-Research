"""KC-CF-R24 synthetic sample grouping, not concrete acceptance."""
from pathlib import Path
import json
import math
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/concrete_sample_review.json"
def group_mean(rows):
    if not rows or any(len(r)!=6 or any(x is None for x in r) for r in rows):
        return None
    metadata=rows[0][:5]
    if any(r[:5]!=metadata for r in rows):
        return None
    count={"150x300":2,"100x200":3}.get(metadata[3])
    if count is None or len(rows)<count or metadata[4]!="MPa":
        return None
    values=[r[-1] for r in rows]
    if any(type(x) not in (int,float) or not math.isfinite(x) or x<=0 for x in values):
        return None
    return sum(values)/len(values)
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=group_mean(c["rows"])
        assert result==c["expected"]
        print(c["id"],result)
