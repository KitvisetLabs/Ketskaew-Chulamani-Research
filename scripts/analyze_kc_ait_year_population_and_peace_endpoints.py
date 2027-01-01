"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    matched=r["year_stipulated"] is True and r["volume_year"]==r["pop_year"]
    return {"conditional_per_capita":round(r["volume"]/r["pop"],2) if matched else None,"actual_reuse":None,"peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ait_year_population_and_peace_endpoints_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
