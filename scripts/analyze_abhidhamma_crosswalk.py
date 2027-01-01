"""Research crosswalk and abstract access arithmetic; no building or operating decision."""
from pathlib import Path
from decimal import Decimal
import json
ROOT=Path(__file__).resolve().parents[1]
def compare(s):
    demand=[x['demand'] for x in s['groups']]
    allocation=[x['allocated'] for x in s['groups']]
    if type(s['available']) is not int or s['available']<0 or any(type(x) is not int or x<=0 for x in demand) or any(type(x) is not int or x<0 for x in allocation):
        raise ValueError('invalid synthetic count')
    if any(a>d for a,d in zip(allocation,demand)):
        return 'invalid_exceeds_demand'
    if sum(allocation)>s['available']:
        return 'invalid_exceeds_capacity'
    rates=[Decimal(d-a)*100/Decimal(d) for a,d in zip(allocation,demand)]
    return {'used':sum(allocation),'unmet':sum(demand)-sum(allocation),
            'max_shortfall_rate_minus_min':str((max(rates)-min(rates)).quantize(Decimal('0.1')))}
def analyze(sheet,study):
    expected={x['id'] for x in sheet['lanes']}
    seen=set()
    actual_lanes=set()
    for r in study['lanes']:
        lid=r['lane_id']
        if lid in seen:
            raise ValueError('duplicate lane')
        seen.add(lid)
        actual_lanes.add(r['parent_lane_id'])
        if r['gate_approved'] or r['empirical_result'] is not None:
            raise ValueError('unverified evidence or gate')
        src=r['canon_source']
        if src not in study['sources'] or not all(src.get(k) for k in ('creator','url','locator','version','license','accessed')):
            raise ValueError('canonical source attribution')
        if not all(r.get(k) for k in ('question','ethical_or_dependency_use','proposed_observable_test','technical_gate_not_replaced')):
            raise ValueError('missing research crosswalk')
    if actual_lanes!=expected or seen!=(expected-{'KC-05'})|{'KC-05A','KC-05B','KC-05C'}:
        raise ValueError('lane coverage')
    if study['actual_site_confirmed'] or study['actual_design_capacity'] is not None or study['actual_peace_effect'] is not None:
        raise ValueError('unverified actual site or effect')
    results={}
    for s in study['synthetic_access']['scenarios']:
        result=compare(s)
        if result!=s['expected']:
            raise ValueError('synthetic result mismatch')
        results[s['id']]=result
    return {'parent_lanes':len(actual_lanes),'lane_and_sublane_records':len(seen),
            'synthetic_access':results,'actual_site_confirmed':False,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'construction_sheet.json').read_text()),
      json.loads((b/'abhidhamma_research_crosswalk.json').read_text())),indent=2))
