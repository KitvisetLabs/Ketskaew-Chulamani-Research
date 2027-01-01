"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    d=r["project"]-r["district"]
    return dict(arithmetic_difference=d,matched_difference=d if r["scope_matched"] is True else None,storage=r["capacity"],actual=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_basin_project_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
