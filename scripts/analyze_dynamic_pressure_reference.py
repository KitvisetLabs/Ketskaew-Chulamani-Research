"""Basic dynamic-pressure reference sensitivity on invented values only. Not building loads."""
import json
from decimal import Decimal as D
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def q(v,rho):
    if v is None or rho is None:return None
    v,rho=D(str(v)),D(str(rho))
    if not v.is_finite() or not rho.is_finite() or v<0 or rho<=0:raise ValueError('invalid physics input')
    return str((rho*v*v/2).quantize(D('.1')))
def analyze(d):
    if any(x is not None for x in d['actual'].values()):raise ValueError('actual design inputs unverified')
    values=[]
    for c in d['scenario']['cases']:
        x=q(c['speed_m_s'],c['density_kg_m3'])
        if x!=c['expected_q_pa']:raise ValueError('reference arithmetic mismatch')
        values.append(x)
    return {'synthetic_q_pa':values,'actual_building_pressure':None,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'dynamic_pressure_reference.json').read_text())),indent=2))
