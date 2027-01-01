"""Historical administrative and project scope only."""
import json
from pathlib import Path
def fixture(): return json.loads((Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_du_dla_doae_admin_scope_fixture.json").read_text())
def evaluate(f):
    admin={r["name"]:r for r in f["admin_rows"]}
    def density(n): return round(admin[n]["population"]/admin[n]["area_km2"],4)
    overlap=sorted(set(f["fisheries_ban_du_moo"]) & {r["moo"] for r in f["farm_rows"] if r["name"]=="Ban Du"})
    return {"ban_du_density_2011":density("Ban Du"),"ban_khu_density_2011":density("Ban Khu"),"selected_farm_records":len(f["farm_rows"]),"matched_ban_du_moo":overlap,"actual_shared_asset":None}
if __name__=="__main__":
    f=fixture()
    result=evaluate(f)
    assert result==f["expected"],result
    print(result)
