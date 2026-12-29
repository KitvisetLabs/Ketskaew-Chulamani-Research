"""Normalize factual published experimental values only, never estimate KC equipment or yield."""
import json
from decimal import Decimal as D
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def analyze(d):
    if any(v is not None for v in d['actual'].values()):raise ValueError('actual data unavailable')
    x=d['mof801']; mass=D(x['sorbent_mass_kg']); lab=D(x['laboratory_water_g']); field=D(x['arizona_water_g'])
    if not all(v.is_finite() and v>0 for v in (mass,lab,field)):raise ValueError('invalid reported value')
    fmt=lambda v:str(v.quantize(D('.1')))
    result=(fmt(lab/mass),fmt(field/mass),fmt(field/lab*100))
    expected=(x['expected_lab_g_kg_cycle'],x['expected_field_g_kg_cycle'],x['expected_field_to_lab_percent'])
    if result!=expected:raise ValueError('normalization mismatch')
    if d['mof303']['unit']!='liters per kg MOF per day' or x['unit']!='grams per day-night cycle':
        raise ValueError('study unit boundaries changed')
    return {'MOF801_lab_g_kg_cycle':result[0],'MOF801_field_g_kg_cycle':result[1],
            'field_to_lab_pct_for_reported_example':result[2],'actual_KC_yield':None,'design_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'mof_water_evidence_reference.json').read_text())),indent=2))
