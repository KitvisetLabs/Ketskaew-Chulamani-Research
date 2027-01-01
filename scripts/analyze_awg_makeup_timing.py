"""Cross-repo comparison on original fictitious KC inputs only. No storage sizing."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sim(s,mode):
    cap=s['cap_l']; stock=s['initial_l']
    if type(cap) is not int or type(stock) is not int or not 0<=stock<=cap:raise ValueError('invalid toy capacity')
    total={'provided_l':0,'unmet_l':0,'overflow_l':0}
    total_in=0
    for r in s['daily']:
        vals=[r[k] for k in ('fresh_usable_l','other_usable_l','request_net_makeup_l','gross_loop_l')]
        if any(type(x) is not int or x<0 for x in vals):raise ValueError('invalid toy input')
        fresh,other,demand,_=vals
        incoming=fresh+other; total_in+=incoming
        if mode=='supply_before_demand':provided=min(stock+incoming,demand)
        elif mode=='demand_before_supply':provided=min(stock,demand)
        else:raise ValueError('unknown timing')
        left=stock+incoming-provided
        overflow=max(left-cap,0); stock=left-overflow
        total['provided_l']+=provided
        total['unmet_l']+=demand-provided
        total['overflow_l']+=overflow
    total['end_l']=stock
    if s['initial_l']+total_in!=stock+total['provided_l']+total['overflow_l']:
        raise ValueError('mass conservation')
    return total
def report(d):
    if any(v is not None for v in d['actual'].values()) or d['source_boundary']['actual_contract'] is not None:
        raise ValueError('actual evidence not available')
    s=d['scenario']
    result={mode:sim(s,mode) for mode in ('supply_before_demand','demand_before_supply')}
    if result!=s['expected']:raise ValueError('toy comparison mismatch')
    return {'timing_comparison':result,'actual_capacity_l':None,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(report(json.loads((b/'awg_makeup_interface_timing.json').read_text())),indent=2))
