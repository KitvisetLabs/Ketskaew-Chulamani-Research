"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    total=sum(r["counts"])
    return [total,total-r["reported"]]
def crosscheck(rows):
    assert len(rows)==2
    assert rows[0]["counts"][3]==rows[1]["counts"][3]==49
    assert all(evaluate(r)[1]!=0 for r in rows)
    return "unreconciled"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/yangsi_water_asset_count_audit_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
    assert crosscheck(cases())=="unreconciled"
