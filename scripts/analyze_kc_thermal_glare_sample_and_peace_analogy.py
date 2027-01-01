"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    n=sum(r["building_counts"])
    matched=n==r["class_a"]+r["class_b"]
    return {"samples":n,"classes_match":matched,"class_a_pct":round(100*r["class_a"]/n,2) if matched else None,"class_b_pct":round(100*r["class_b"]/n,2) if matched else None,"studies_total":sum(r["studies"]),"malleability_diff":round(r["treatment"]-r["control"],2),"actual_glare":None,"peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_thermal_glare_sample_and_peace_analogy_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
