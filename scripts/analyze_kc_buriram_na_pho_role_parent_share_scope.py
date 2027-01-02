"""Historical selected category denominators, no new-row credit."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_na_pho_role_parent_share_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]
    assert len({r["row_id"] for r in rows})==len(rows)
    groups={}
    for r in rows:
        key=f'{r["fy"]}:{r["role"]}'
        z=groups.setdefault(key,{"parent":r["parent_thb"],"total":0,"scopes":{}})
        assert z["parent"]==r["parent_thb"]
        z["total"]+=r["budget_thb"]
        scope=r["scope"]; z["scopes"][scope]=z["scopes"].get(scope,0)+r["budget_thb"]
    shares={k:{"total_share":str(Fraction(z["total"],z["parent"])),"scope_shares":{a:str(Fraction(b,z["parent"])) for a,b in z["scopes"].items()}} for k,z in groups.items()}
    return dict(rows=len(rows),places=sum(r["count"] for r in rows if r["unit"]=="place"),km=str(sum(Fraction(str(r["count"])) for r in rows if r["unit"]=="km")),category_groups=len(groups),shares=shares,new_row_credit=sum(r["prior_credit"]!="reconciliation only; no new-row credit" for r in rows))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
