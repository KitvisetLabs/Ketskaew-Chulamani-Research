"""Published material coefficient unit normalization only, no joint clearance or structural sizing."""
import json
from decimal import Decimal as D
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def normalize(x):
    v=D(x['coefficient'])
    if not v.is_finite() or v<=0:raise ValueError('invalid coefficient')
    if x['unit']=='mm/mm/C':return v*1000
    if x['unit']=='mm/m/C':return v
    raise ValueError('unsupported unit')
def analyze(d):
    if any(v is not None for v in d['actual'].values()):raise ValueError('actual assembly unreviewed')
    g=normalize(d['references']['glass'])
    pc=normalize(d['references']['polycarbonate'])
    res={'glass_mm_m_C':str(g.quantize(D('.0001'))),'pc_mm_m_C':str(pc.quantize(D('.0001'))),
         'reference_coefficient_ratio':str((pc/g).quantize(D('.01')))}
    if res!=d['expected_normalized']:raise ValueError('unit/reference mismatch')
    return {'reference':res,'actual_joint_clearance':None,'material_selected':False,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'thermal_expansion_reference.json').read_text())),indent=2))
