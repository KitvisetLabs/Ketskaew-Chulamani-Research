"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def direction(x):
    return "positive" if x>0 else "negative" if x<0 else "zero"
def evaluate(r):
    return {"behavior":direction(r["attendance_sd"]),"competence":r["competence"],"parent":direction(r["parent_integration_sd"]),"rights":"review_only" if r["voluntary"] is True else "hold" if r["voluntary"] is False else "unknown","overall":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_contact_empathy_mixed_outcomes_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
