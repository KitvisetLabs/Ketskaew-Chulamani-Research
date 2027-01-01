"""Original offline research fixture, not empirical approval."""
import json
from pathlib import Path
def evaluate(r):
    n,t,a,v,e=(r[k] for k in ("now","time","age_limit","value","error"))
    if any(type(x) is not int for x in (n,t,a,v,e)) or not 0<=n-t<=a or e<0 or v<e:
        return None
    if r["unit"]!="mm" or r["source_complete"] is not True or r["calibrated"] is not True:
        return None
    return [v-e,v+e]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/lm002_c10_twin_observation_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
