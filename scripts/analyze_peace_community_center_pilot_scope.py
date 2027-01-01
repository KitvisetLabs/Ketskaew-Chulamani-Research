"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    state="stop" if r["voluntary"] is False else ("hold" if r["voluntary"] is not True else "comparative_only")
    return [r["randomized"]-r["followup"],round(100*r["followup"]/r["randomized"],2),round(100*r["attended"]/r["inferred_arm"],2),state]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_community_center_pilot_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
