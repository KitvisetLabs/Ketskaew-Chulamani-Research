import json
from fractions import Fraction
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_public_program_roster_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    rows=data["source"]["rows"]
    roster={r["name"] for r in rows}
    a,b=(set(x["names"]) for x in data["comparisons"])
    local=sum(r["tambon"]=="Ban Du" for r in rows)
    return {"roster_rows":len(rows),"local_rows":local,"local_row_share":Fraction(local,len(rows)),
            "overlap_2022":len(roster&a),"overlap_2025":len(roster&b),"three_roster_overlap":len(roster&a&b),
            "actual_delivery":None,"actual_outcomes":None}

if __name__=="__main__":
    print(analyze(load()))
