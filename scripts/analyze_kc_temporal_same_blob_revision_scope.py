import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_same_blob_revision_scope_fixture.json"
def analyze(d,raw):
    e=d["expected_manifest"];actual=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest();assert actual==e["blob"]
    n=len(json.loads(raw)["expected_manifest"]["available"]);out=dict(claimed_blob=0,observed_tuple=0,strict=0,loose_count=[],strict_count=[])
    for c in d["cases"]:
        m=dict(e);t=c["change"]
        if t=="later":m["revision"]=d["observed_revisions"][1]
        elif t=="source":m["source"]="S9"
        elif t=="path":m["path"]="other.json"
        elif t=="blob":m["blob"]="0"*40
        observed=m["source"]==e["source"] and m["path"]==e["path"] and m["revision"] in d["observed_revisions"] and m["blob"]==actual
        strict=m==e
        out["claimed_blob"]+=m["blob"]==actual;out["observed_tuple"]+=observed;out["strict"]+=strict;out["loose_count"].append(n);out["strict_count"].append(n if strict else None)
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["expected_manifest"]["path"]).read_bytes();r=analyze(d,raw);assert r==d["expected"],r
    print(r)
