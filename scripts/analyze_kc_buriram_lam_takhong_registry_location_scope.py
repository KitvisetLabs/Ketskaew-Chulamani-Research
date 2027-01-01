"""Documentary place-name and nominal capacity check only."""
import json
from pathlib import Path
def fixture():
    path=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_lam_takhong_registry_location_scope_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))
def evaluate(f):
    rows=f["rows"]
    return {"unique_district_labels":len({r["district"] for r in rows}),"exact_name_count":sum(r["name_th"]=="ลำตะโคง" for r in rows),"catalog_capacity_minus_dof_m3":rows[0]["capacity_m3"]-rows[1]["capacity_m3"],"owner_district_label_matches":sum(r["district"]=="Na Pho" for r in rows),"actual_asset_id":None,"site_service":None}
if __name__=="__main__":
    f=fixture()
    result=evaluate(f)
    assert result==f["expected"],result
    print(result)
