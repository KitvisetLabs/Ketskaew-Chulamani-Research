"""Offline source-conditioned bound, no design or water-quality claim."""
import json
from pathlib import Path
def evaluate(r):
    union=263+250-r["overlap"]
    assert 148<=r["overlap"]<=250 and union<=365
    accepted=r["accepted"]
    if accepted is not None:
        assert 0<=accepted<=union
    return {"gross_union":union,"qualified_nights":accepted if r["voluntary"] is True else None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_dew_event_joint_quality_scope_fixture.json").read_text())["cases"]
if __name__=="__main__":
    for r in cases():
        assert evaluate(r)==r["expect"]
        print(r["id"],evaluate(r))
