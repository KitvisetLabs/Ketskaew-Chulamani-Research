"""KC-CF-R19 original synthetic evidence completeness check, never public health clearance."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/fountain_health_review.json"

def classify(topics,flags):
    if set(flags)!=set(topics) or any(flags[t] is not True for t in topics):
        return "hold"
    return "review_bundle_marked_not_clearance"

if __name__=="__main__":
    d=json.loads(FIXTURE.read_text())
    assert all(v is None for v in d["actual"].values())
    for case in d["cases"]:
        result=classify(d["topics"],case["flags"])
        assert result==case["expected"]
        print(case["id"],result)
