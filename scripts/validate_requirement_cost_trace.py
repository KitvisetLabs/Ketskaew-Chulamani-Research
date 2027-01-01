"""Check traceability/completeness; no construction design, price or permission."""
import json
from pathlib import Path
from decimal import Decimal
ROOT=Path(__file__).resolve().parents[1]
def subtotal(lines):
    if any(x[k] is None for x in lines for k in ('quantity','unit','unit_rate_thb')):
        return None
    total=Decimal(0)
    for x in lines:
        q,r=(Decimal(str(x[k])) for k in ('quantity','unit_rate_thb'))
        if not q.is_finite() or not r.is_finite() or min(q,r)<0 or not x['unit']:
            raise ValueError('invalid cost input')
        total+=q*r
    return total
def report(sheet, study):
    actual={x['id']:x['actual_value'] for x in sheet['inputs']}
    if len(actual)!=22:
        raise ValueError('input count')
    req=study['requirements']
    if {x['id'] for x in req}!={f'KC-REQ-{i:03}' for i in range(1,11)} or len(req)!=10:
        raise ValueError('requirements coverage')
    lanes=set()
    covered=set()
    blocked=[]
    for r in req:
        lanes.update(r['lanes'])
        covered.update(r['input_ids'])
        if not r['reviewed'] or any(actual[k] is None for k in r['input_ids']):
            blocked.append(r['id'])
    if lanes!={f'KC-{i:02}' for i in range(1,9)} or covered!=set(actual):
        raise ValueError('lane/input coverage')
    for b in study['cost_template']:
        if not set(b['requires'])<=set(actual):
            raise ValueError('unknown cost evidence')
    if subtotal(study['cost_template']) is not None or study['actual_total_thb'] is not None:
        raise ValueError('actual cost not established')
    synthetic=subtotal(study['synthetic_example']['lines'])
    if synthetic!=Decimal(str(study['synthetic_example']['expected_subtotal_thb'])):
        raise ValueError('synthetic arithmetic mismatch')
    if study['peace_gate']['reviewed'] or sheet['site']['exact_site_confirmed']:
        raise ValueError('scope exceeds this baseline')
    return {'requirements':len(req),'lanes':len(lanes),'inputs_covered':len(covered),
            'blocked_or_unreviewed':blocked,'cost_packages':len(study['cost_template']),
            'actual_subtotal_thb':None,'synthetic_subtotal_thb':str(synthetic),
            'construction_approved':False}
if __name__=='__main__':
    base=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(report(json.loads((base/'construction_sheet.json').read_text()),
        json.loads((base/'requirement_cost_trace.json').read_text())),indent=2))
