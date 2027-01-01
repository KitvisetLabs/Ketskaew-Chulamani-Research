"""Map catalog reference arithmetic and artificial metadata checks, no spatial transformation."""
import json
from decimal import Decimal as D
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def distance(scale,mm):
    if type(scale) is not int or scale<=0 or type(mm) is not int or mm<0:raise ValueError('invalid nominal scale')
    return str(D(scale)*D(mm)/1000)
def compare(c):
    if not c['left_datum'] or not c['right_datum']:return 'hold'
    if c['left_datum']!=c['right_datum'] and c['reviewed_transform'] is not True:return 'hold'
    return 'metadata_marked_only'
def analyze(d):
    if any(v is not None for v in d['actual'].values()):raise ValueError('actual site evidence not established')
    values={}
    for s in d['reference_scales']:
        v=distance(s['denominator'],s['nominal_mm'])
        if v!=s['expected_ground_m']:raise ValueError('nominal scale mismatch')
        values[s['label']]=v
    counts={'metadata_marked_only':0,'hold':0}
    for c in d['synthetic_cases']:
        o=compare(c)
        if o!=c['expected']:raise ValueError('fixture mismatch')
        counts[o]+=1
    return {'nominal_ground_m_per_mm':values,'fictional_metadata_review':counts,
            'actual_overlay':False,'site_confirmed':False,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'site_map_metadata_reference.json').read_text())),indent=2))
