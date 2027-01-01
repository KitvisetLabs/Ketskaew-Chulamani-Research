"""Original offline evidence review; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["scope"]=="connectedness_heterogeneity":
        return "equity_review"
    if r["pp"] is None:
        return "not_detected_not_zero"
    return "time_scoped_report"
def same_comparison(a,b):
    return all(a[k]==b[k] for k in ("scope","metric","time"))

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/liberia_adr_longitudinal_scope_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
