import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_same_path_distinct_document_bytes_fixture.json"
def blob(x):return hashlib.sha1(b"blob "+str(len(x)).encode()+b"\0"+x).hexdigest()
def analyze(d,raw):
    a,b=d["observations"];old=raw[:a["byte_length"]];new=raw[:b["byte_length"]]
    return dict(old_blob_exact=blob(old)==a["blob"],new_blob_exact=blob(new)==b["blob"],distinct=blob(old)!=blob(new),prefix_exact=new==old+d["append_delta"].encode(),append_bytes=len(new)-len(old),actual_site_authority=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["path"]).read_bytes();r=analyze(d,raw);assert r==d["expected"],r
    print(r)
