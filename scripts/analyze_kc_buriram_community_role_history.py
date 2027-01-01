import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_community_role_history_fixture.json"
def analyze(d,raw):
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==d["source66"]["prior_blob"]
    a,b=d["source64"],d["source65"];c=json.loads(raw);rows=[r for r in c["rows"] if r["role"]=="community"]
    x={r[0] for r in a["rows"]};y={r[0] for r in b["rows"]};z={r["road"].replace(".","") for r in rows}
    return dict(residuals=[a["heading"]-sum(r[1] for r in a["rows"]),b["heading"]-sum(r[1] for r in b["rows"]),c["reported_activity_totals"]["community"]-sum(r["budget_thb"] for r in rows)],rows=[len(a["rows"]),len(b["rows"]),len(rows)],planned_units=[len(a["rows"]),len(b["rows"]),sum(r["quantity_place"] for r in rows)],common64_65=sorted(x&y),common64_66=sorted(x&z),common65_66=sorted(y&z))
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source66"]["prior_path"]).read_bytes();r=analyze(d,raw);assert r==d["expected"],r
    print(r)
