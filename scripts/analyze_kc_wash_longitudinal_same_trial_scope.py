"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    overlap=max(r["elo"],r["llo"])<=min(r["ehi"],r["lhi"])
    status="stop" if r["voluntary"] is False else ("hold" if r["voluntary"] is not True else "compare_only")
    return [r["early"]-r["late"],overlap,status]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_wash_longitudinal_same_trial_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
