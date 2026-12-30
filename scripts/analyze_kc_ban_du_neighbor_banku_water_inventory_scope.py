"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    entries=r["sections"]
    ponds={x["pond_count"] for x in entries}
    streams={s for x in entries for s in x["stream_names"]}
    same_inventory=len(ponds)==1 and all(set(x["stream_names"])==streams for x in entries)
    return {"section_count":len(entries),"naive_pond_sum":sum(x["pond_count"] for x in entries),"repeated_reported_pond_count":next(iter(ponds)) if same_inventory else None,"distinct_reported_stream_names":len(streams),"actual_unique_assets":None,"actual_storage":None,"actual_site_supply":None,"actual_site_quality":None,"permission":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_neighbor_banku_water_inventory_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
