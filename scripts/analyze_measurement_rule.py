"""Artificial quantity measurement arithmetic only. No real geometry, selection or order."""
import json
from decimal import Decimal as D
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def takeoff(c):
    vals=[c[k] for k in ('quantity','gross_per_m2','deduction_per_m2','allowance')]
    if None in vals:return None
    n,g,d,a=map(D,vals)
    if any(not x.is_finite() for x in (n,g,d,a)) or n<=0 or n!=n.to_integral_value() or g<0 or d<0 or d>g or a<0:
        return 'invalid'
    def fmt(v):return str(v.quantize(D('.01')))
    net=n*(g-d)
    return {'gross':fmt(n*g),'net':fmt(net),'adjusted':fmt(net*(1+a))}
def analyze(d,registry):
    if any(v is not None for v in d['actual'].values()):raise ValueError('actual data absent')
    if any(x['area_m2'] is not None or x['drawings_reviewed'] for x in registry['objects']):raise ValueError('actual drawing not available')
    results={}
    for c in d['cases']:
        result=takeoff(c)
        if result!=c['expected']:raise ValueError('arithmetic mismatch')
        results[c['id']]=result
    return {'toy_results':results,'actual_takeoff':None,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    def get(n):return json.loads((b/n).read_text())
    print(json.dumps(analyze(get('measurement_rule_fixture.json'),get('concept_object_register.json')),indent=2))
