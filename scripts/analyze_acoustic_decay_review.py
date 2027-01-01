"""KC-CF-R25 synthetic sampled acoustic decay shape, not RT60 or design."""
from pathlib import Path
import json
import math
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/acoustic_decay_review.json"
def classify(level):
    if len(level)!=3 or any(x is None for x in level):
        return None
    if any(type(x) not in (int,float) or not math.isfinite(x) for x in level):
        raise ValueError("invalid artificial sample")
    a,b,c=level
    return "constant_sampled_drop" if a>b>c and math.isclose(a-b,b-c) else "unequal_sampled_drop"
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=classify(c["db"])
        assert result==c["expected"]
        print(c["id"],result)
