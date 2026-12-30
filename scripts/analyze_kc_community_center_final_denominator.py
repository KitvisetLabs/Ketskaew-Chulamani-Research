"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    def pct(a,b): return round(100*a/b,2)
    status="stop" if r["voluntary"] is False else "comparative_only" if all(r[k] is True for k in ("voluntary","travel","capacity")) else "hold"
    return dict(eligible_pct=pct(362,522),confirmed_pct=pct(206,362),baseline_pct=pct(202,206),endline_pct=pct(177,202),complete_attendance_pct=pct(70,92),conditional_attendance_pct=pct(73,104),status=status,actual=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_community_center_final_denominator_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
