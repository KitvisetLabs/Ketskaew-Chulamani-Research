"""Rice register denominators; hypothetical area normalization only."""
import json
from decimal import Decimal
from pathlib import Path
def fixture():
    path=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_du_doae_rice_registration_scope_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))

def evaluate(f):
    a,b,c,d=f["rows"]
    def area(r): return Decimal(r["registered_rai"])
    def normalized(r): return int(area(r)*1600)
    return {"ban_du_registered_change_rai":str(area(b)-area(a)),"moo6_registered_change_rai":str(area(d)-area(c)),"ban_du_old_conditional_1mm_l":normalized(a),"ban_du_new_conditional_1mm_l":normalized(b),"moo6_new_conditional_1mm_l":normalized(d),"old_baac_above_registration_rai":str(Decimal(a["baac_sent_rai"])-area(a)),"current_baac_zero_not_zero_registered":Decimal(b["baac_sent_rai"])==0 and area(b)>0,"actual_water_demand":None}

if __name__=="__main__":
    f=fixture()
    result=evaluate(f)
    assert result==f["expected"],result
    print(result)
