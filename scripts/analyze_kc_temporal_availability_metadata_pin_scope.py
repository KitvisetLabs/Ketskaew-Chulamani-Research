import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_availability_metadata_pin_scope_fixture.json"
def analyze(d,raw):
    e=d["expected_manifest"];actual=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    content=json.loads(raw);n=len(set(content["expected_manifest"]["available"]))
    out=dict(source_match=0,path_match=0,revision_match=0,claimed_blob_match=0,actual_pinned_blob=0,strict=0,loose_available_count=[],strict_available_count=[])
    for c in d["cases"]:
        m=c["manifest"];valid=m==e and actual==e["git_blob"]
        out["source_match"]+=m.get("source")==e["source"];out["path_match"]+=m.get("path")==e["path"];out["revision_match"]+=m.get("revision")==e["revision"];out["claimed_blob_match"]+=m.get("git_blob")==e["git_blob"]
        out["actual_pinned_blob"]+=actual==e["git_blob"];out["strict"]+=valid;out["loose_available_count"].append(n);out["strict_available_count"].append(n if valid else None)
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["expected_manifest"]["path"]).read_bytes();r=analyze(d,raw);assert r==d["expected"],r
    print(r)
