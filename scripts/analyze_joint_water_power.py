"""Independent fictional joint condition comparison; no actual system reliability or sizing."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def joint(w,p):
    if not len(w) or len(w)!=len(p):raise ValueError('unpaired intervals')
    if any(x is not None and type(x) is not bool for x in w+p):raise ValueError('unknown flag type')
    if any(x is None for x in w+p):return None
    return {'paired_intervals':len(w),'water_marked':sum(w),'power_marked':sum(p),'joint_marked':sum(a and b for a,b in zip(w,p))}
def analyze(d):
    if any(v is not None for v in d['actual'].values()):raise ValueError('no actual evidence')
    result={}
    for c in d['scenario']['cases']:
        r=joint(c['water'],c['power'])
        if r!=c['expected']:raise ValueError('fictional result mismatch')
        result[c['id']]=r
    return {'synthetic':result,'actual_joint_reliability':None,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'joint_water_power_availability.json').read_text())),indent=2))
