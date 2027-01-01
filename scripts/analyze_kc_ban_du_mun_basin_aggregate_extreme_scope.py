"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal as D
def evaluate(r):
    m=list(map(D,r["months"]))
    total=sum(m)
    return {"monthly_sum_mm":str(total),"summary_mm":r["summary"],"residual_mm":str(total-D(r["summary"])),"may_july_mm":str(sum(m[4:7])),"aug_oct_mm":str(sum(m[7:10])),"actual_na_pho_rainfall":None,"actual_site_water":None,"permission":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_mun_basin_aggregate_extreme_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
