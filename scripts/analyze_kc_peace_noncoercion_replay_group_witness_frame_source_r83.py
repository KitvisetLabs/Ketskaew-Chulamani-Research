"""Synthetic independent group witness frame and exact source tuple."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"RESEARCH/kc_peace_noncoercion_replay_group_witness_frame_source_r83_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    prior=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    source=dict(repository="KitvisetLabs/Ketskaew-Chulamani-Research",commit="ee24f308763150336d84bd008e5995e83701c8c5",path="RESEARCH/kc_peace_noncoercion_replay_collision_group_witness_r82_fixture.json",blob="b69e2a15251e67b08758337f974a707668ec7a55")
    assert f["source_repository"]==source["repository"] and f["source_commit"]==source["commit"] and f["prior_path"]==source["path"] and f["prior_blob"]==source["blob"]
    frame=dict(frame_version="synthetic-group-frame-v1",encoding="utf8-json-canonical-v1",source=source,group_witness=prior["witness"])
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
    b=encode(frame); digest=hashlib.sha256(b).hexdigest()
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]
        match=set(x)=={"frame","length_bytes","frame_digest"} and type(x["length_bytes"]) is int and x["length_bytes"]==len(b) and encode(x["frame"])==b and x["frame_digest"]==digest
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,decisions=decisions,new_consent=0,protected_service=n,protected_appeal=n)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
