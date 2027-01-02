"""Historical selected locality-year planned pond rows, not asset identity."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_cross_year_place_scope_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    stats={}; labels={}; sadao={}
    for r in f["rows"]:
        y=str(r["fy"]); q=r["planned_ponds"]; v=r["budget_thb"]
        if r["subdistrict"]=="Sadao":
            assert r["fy"]==66; sadao[r["district"]]=q
        else:
            label=r["subdistrict"]+"|"+r["district"]; labels.setdefault(label,{})[y]=q
            s=stats.setdefault(y,dict(quantity=0,budget_thb=0)); s["quantity"]+=q; s["budget_thb"]+=v
    return dict(rows=len(f["rows"]),selected_common_label_stats=stats,common_labels=labels,sadao_fy66=sadao,sadao_distinct_label_count=len(sadao))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
