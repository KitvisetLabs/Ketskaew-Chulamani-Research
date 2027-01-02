"""Historical Agri-Map planned rai denominators only."""
import json,hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_agri_map_planned_rai_denominator_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    assert f["rows"] and all(r["budget_thb"]==next(z["budget_thb"] for z in old["rows"] if z["fy"]==r["fy"] and z["role"]=="Agri-Map") for r in f["rows"])
    rai={str(r["fy"]):r["planned_rai"] for r in f["rows"]}
    thb={str(r["fy"]):r["budget_thb"] for r in f["rows"]}
    unit={k:Fraction(thb[k],v) for k,v in rai.items()}
    return dict(rows=len(f["rows"]),year_rai=rai,year_thb=thb,year_planned_thb_per_rai={k:str(v) for k,v in unit.items()},rai_ratio_65_64=str(Fraction(rai["65"],rai["64"])),rai_ratio_66_65=str(Fraction(rai["66"],rai["65"])),unit_ratio_65_64=str(unit["65"]/unit["64"]),pooled_planned_rai_sum=sum(rai.values()),pooled_planned_thb_sum=sum(thb.values()),pooled_planned_thb_per_rai=str(Fraction(sum(thb.values()),sum(rai.values()))))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
