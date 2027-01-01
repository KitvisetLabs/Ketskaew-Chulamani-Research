"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    items=r["items"]
    return {"distinct_rows":len(items),"budget_cells":sum(len(x["budgets"]) for x in items),"plan_budget_cell_sum":sum(sum(x["budgets"]) for x in items),"named_length_sum":sum(x["meters"] or 0 for x in items),"duplicated_length_proxy":sum((x["meters"] or 0)*len(x["budgets"]) for x in items),"actual_spend":None,"actual_built_length":None,"owner_site_supply":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_na_pho_historical_water_plan_repeated_budget_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
