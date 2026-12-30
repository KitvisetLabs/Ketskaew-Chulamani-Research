"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def signature(r):
    return tuple(r[k] for k in ("row","area","allocation","disbursed","capacity","benefit_rai","households","progress","pct"))
def evaluate(r):
    rows=r["items"]
    groups={signature(x):x["capacity"] for x in rows}
    return {"snapshots":len(rows),"candidate_match_groups":len(groups),"naive_capacity_sum":sum(x["capacity"] for x in rows),"naive_household_sum":sum(x["households"] for x in rows),"candidate_deduplicated_capacity_proxy":sum(groups.values()),"actual_distinct_assets":None,"actual_stock":None,"site_supply":None,"rights":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_rid_cross_date_completion_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
