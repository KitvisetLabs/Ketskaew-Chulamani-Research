"""Original offline evidence review, no operational claim."""
import json
from pathlib import Path
from datetime import datetime
def evaluate(r):
    if not r["time"] or not r["url"]:
        return "not_established"
    return {"community_discussion":"discussion_only","draft_preparation":"draft_only","draft_review":"draft_only"}.get(r["stage"],"not_established")
def intervals(rows):
    t=[datetime.fromisoformat(x["time"]) for x in rows if x["time"]]
    assert t==sorted(t)
    return [(b-a).total_seconds()/3600 for a,b in zip(t,t[1:])]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/na_phu_plan_stage_trace_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)

    assert intervals(cases())==[264.0,4.0]
    print("reported_elapsed_hours",intervals(cases()))
