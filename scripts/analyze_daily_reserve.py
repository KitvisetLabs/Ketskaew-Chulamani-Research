"""Conservation on a fictitious daily inventory. Not a tank or water-system design."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def nonnegative(x):
    if type(x) is not int or x<0:raise ValueError('invalid scenario quantity')
    return x
def analyze(d):
    if any(v is not None for v in d['actual'].values()):raise ValueError('actual evidence unavailable')
    s=d['scenario']
    cap=nonnegative(s['capacity_l'])
    stock=nonnegative(s['initial_l'])
    initial=stock
    if stock>cap:raise ValueError('initial stock exceeds capacity')
    total={k:0 for k in ('awh_l','other_supply_l','requested_makeup_l','provided_l','unmet_l','overflow_accounting_l','gross_recirculation_l')}
    days=[]
    for day in s['days']:
        supply=sum(nonnegative(day[k]) for k in ('awh_l','other_supply_l'))
        demand=nonnegative(day['requested_makeup_l'])
        nonnegative(day['gross_recirculation_l'])
        available=stock+supply
        provided=min(available,demand)
        unmet=demand-provided
        overflow=max(available-provided-cap,0)
        end=available-provided-overflow
        out={'provided_l':provided,'unmet_l':unmet,'overflow_accounting_l':overflow,'end_l':end}
        if out!=day['expected']:raise ValueError('daily fixture mismatch')
        if not 0<=end<=cap or stock+supply!=provided+overflow+end:
            raise ValueError('daily balance')
        for k in total:total[k]+=out[k] if k in out else day[k]
        days.append(out)
        stock=end
    total['end_l']=stock
    if initial+total['awh_l']+total['other_supply_l']!=stock+total['provided_l']+total['overflow_accounting_l']:
        raise ValueError('whole balance')
    if total!=s['expected_totals']:raise ValueError('totals mismatch')
    return {'daily':days,'totals':total,'actual_storage_capacity_l':None,'design_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'daily_reserve_fixture.json').read_text())),indent=2))
