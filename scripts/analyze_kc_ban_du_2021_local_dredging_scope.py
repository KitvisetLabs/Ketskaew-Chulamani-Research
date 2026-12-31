"""Public historical index scope only, no service claim."""
from datetime import date
import json
from pathlib import Path

def fixture():
    path=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_du_2021_local_dredging_scope_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))

def evaluate(f):
    rows=f["observed"]
    pairs=[r for r in rows if r["invitation"] and r["winner_notice"]]
    intervals=[(date.fromisoformat(r["winner_notice"])-date.fromisoformat(r["invitation"])).days for r in pairs]
    return {"candidate_projects":len(rows),"dated_notice_pairs":len(pairs),"interval_days":intervals,"same_name_candidates":sum(r["asset"]==r["historical_fisheries_name"] for r in rows),"verified_asset_matches":0,"verified_completion":sum(r["completed"] is True for r in rows)}

if __name__=="__main__":
    f=fixture()
    result=evaluate(f)
    assert result==f["expected"],result
    print(result)
