import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_routine_maintenance_history_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); rows=d["rows"]
    qs=[Fraction(x["quantity"]) for x in rows]; budgets=[x["routine_thb"] for x in rows]
    rates=[Fraction(b)/q for b,q in zip(budgets,qs)]
    return dict(year_count=len(rows),quantity_deltas=[b-a for a,b in zip(qs,qs[1:])],
        budget_deltas=[b-a for a,b in zip(budgets,budgets[1:])],nominal_rates=rates,
        fy64_to_65_rate_ratio=rates[3]/rates[2],actual_network_length=d["actual_network_length"],actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
