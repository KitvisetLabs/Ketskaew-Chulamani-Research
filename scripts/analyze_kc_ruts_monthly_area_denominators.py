"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    total=sum(r["monthly"])
    matched=total==sum(r["areas"]) and len(r["monthly"])==12
    return {"total":total,"areas_match":matched,"max_min":round(max(r["monthly"])/min(r["monthly"]),3),"area_share":round(100*r["trang"]/total,2) if matched else None,"natural_share":round(100*r["nat"]/r["sai"],2),"reuse":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ruts_monthly_area_denominators_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
