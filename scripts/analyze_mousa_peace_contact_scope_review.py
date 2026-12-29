"""Original offline evidence fixture; no live operation."""
import json
from pathlib import Path
def evaluate(r):
    if r["context"]=="within" and type(r["pp"]) is int and r["p_reported"]:
        return "reported_bounded_effect"
    if r["context"]=="outside" and r["pp"] is None:
        return "not_detected_not_zero"
    return "not_measured"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/mousa_peace_contact_scope_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
