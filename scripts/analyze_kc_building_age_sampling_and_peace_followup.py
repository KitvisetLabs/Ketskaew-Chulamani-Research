"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    total,n,counts=r["total"],r["buildings"],r["counts"]
    minimum=min(counts) if counts and len(counts)==n and sum(counts)==total else None
    early,late=r["early"],r["late"]
    return dict(mean=total/n,min=minimum,difference=round(early-late,2) if late is not None else None,formal_decay=None,site=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_building_age_sampling_and_peace_followup_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
