"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_kc_water_chain_operational_verification import evaluate as water_review
def evaluate(r):
    gross=round(r["rate"]*r["days"],6)
    chain=water_review({"source":r["chain"],"operation":r["chain"],"verification":r["chain"],"safety":r["chain"]})
    ok=chain["state"]=="review_only" and r["same_scope"] is True and r["accepted"] is not None and 0<=r["accepted"]<=1
    return {"gross_kg_m2":gross,"qualified_kg_m2":round(gross*r["accepted"],6) if ok else None,"state":"review_only" if ok else chain["state"] if chain["state"]=="stop" else "hold","actual":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_humidity_recovery_quality_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
