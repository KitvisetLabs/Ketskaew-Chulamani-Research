"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    a=r["attended"]
    c=r["completers"]
    extra=r["lost"]-r["lost_no_attend"]
    status="stop" if r["voluntary"] is False else ("hold" if r["voluntary"] is not True else "compare_only")
    return [round(100*a/c,2),round(100*(a+extra)/(c+r["lost"]),2),round(100*r["controls_visit"]/r["controls_answered"],2),status]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_center_attendance_denominator_revision_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
