import json
from fractions import Fraction
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_du_school_enrollment_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    n=[r["n"] for r in data["source"]["counts"]]
    return {"annual_snapshots":len(n),"changes":[b-a for a,b in zip(n,n[1:])],
            "endpoint_change":n[-1]-n[0],"endpoint_percent":Fraction(100*(n[-1]-n[0]),n[0]),
            "actual_capacity":None,"actual_site_access":None}

if __name__=="__main__":
    print(analyze(load()))
