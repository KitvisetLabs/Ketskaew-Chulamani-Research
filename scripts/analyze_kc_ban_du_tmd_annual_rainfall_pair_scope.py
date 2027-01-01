"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal as D
def evaluate(r):
    a=list(map(D,r["satuek"]))
    b=list(map(D,r["nangrong"]))
    gaps=[x-y for x,y in zip(a,b)]
    return {"pairs":len(gaps),"satuek_higher":sum(x>0 for x in gaps),"nangrong_higher":sum(x<0 for x in gaps),"min_gap_mm":str(min(gaps)),"max_gap_mm":str(max(gaps)),"last_gap_mm":str(gaps[-1]),"actual_station_code_match":None,"actual_na_pho_rain":None,"actual_site_water":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_tmd_annual_rainfall_pair_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
