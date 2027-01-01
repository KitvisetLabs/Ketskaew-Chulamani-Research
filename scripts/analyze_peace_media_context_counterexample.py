"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["direction"]=="adverse":
        return "stop_review"
    if r["direction"]=="little_change":
        return "limited_evidence"
    if r["outcome"]=="discussion":
        return "metric_not_peace"
    if r["direction"]=="reported_change":
        return "bounded_positive"
    return "unmeasured"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_media_context_counterexample_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
