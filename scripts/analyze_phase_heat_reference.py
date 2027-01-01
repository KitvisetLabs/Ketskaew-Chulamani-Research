"""Reference-state phase enthalpy bookkeeping only. Not system sizing or energy draw."""
import json
from decimal import Decimal as D
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def heat(mass, h):
    mass=D(mass)
    if not mass.is_finite() or mass<0:raise ValueError('invalid nominal mass')
    return mass*h/D('3600')
def analyze(d):
    if any(v is not None for v in d['actual'].values()):
        raise ValueError('actual data not measured')
    r=d['reference']
    if r['temperature_k']!='298.15':raise ValueError('invalid reference state')
    h=D(r['gas_formation_kj_mol'])-D(r['liquid_formation_kj_mol'])
    kg=h/(D(r['molar_mass_g_mol'])/1000)
    if str(h)!=r['expected_kj_mol'] or str(kg.quantize(D('.001')))!=r['expected_kj_kg']:
        raise ValueError('reference mismatch')
    out={}
    for s in d['scenarios']:
        x=str(heat(s['mass_kg'],kg).quantize(D('.001')))
        if x!=s['expected_phase_heat_kwh']:raise ValueError('scenario mismatch')
        out[s['mass_kg']]=x
    return {'reference_heat_kj_mol':str(h),'phase_heat_kwh_for_nominal_kg':out,'actual_process_energy':None,'design_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'phase_heat_reference.json').read_text())),indent=2))
