"""Historical selected district-qualified locality year rows including unknown cells."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_na_pho_prakhon_chai_locality_scope_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    labels={}
    for r in f["rows"]:
        y=str(r["fy"]); label=r["subdistrict"]+"|"+r["district"]; cell=labels.setdefault(label,{"64":None,"65":None,"66":None})
        assert cell[y] is None
        cell[y]=r["planned_ponds"]
    complete={k for k,v in labels.items() if all(q is not None for q in v.values())}
    stats={}
    for r in f["rows"]:
        if r["subdistrict"]+"|"+r["district"] in complete:
            y=str(r["fy"]); s=stats.setdefault(y,dict(quantity=0,budget_thb=0)); s["quantity"]+=r["planned_ponds"]; s["budget_thb"]+=r["budget_thb"]
    return dict(rows=len(f["rows"]),selected_common_label_stats=stats,locality_year_matrix=labels,complete_common_labels=len(complete),incomplete_selected_labels=len(labels)-len(complete))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
