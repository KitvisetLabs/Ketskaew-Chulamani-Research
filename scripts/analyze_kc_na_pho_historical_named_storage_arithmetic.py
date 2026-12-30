"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from math import prod
def evaluate(r):
    items=r["items"]
    return {"reported_rows":len(items),"reported_sum_m3":sum(x["reported"] for x in items),"rectangular_sum_m3":sum(prod(x["d"]) for x in items),"residuals":[prod(x["d"])-x["reported"] for x in items],"actual_storage":None,"available_site_supply":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_na_pho_historical_named_storage_arithmetic_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
