"""Compare vendor reference areal masses only. Not structural sizing or material selection."""
import json
from pathlib import Path
from decimal import Decimal
ROOT=Path(__file__).resolve().parents[1]
def converted(m,c):
    v=Decimal(str(m['reference_mass']))
    if not v.is_finite() or v<=0:raise ValueError('invalid mass')
    if m['unit']=='kg/m2':return v
    if m['unit']=='lb/ft2':return v*Decimal(c['lb_to_kg'])/(Decimal(c['ft_to_m'])**2)
    raise ValueError('unknown unit')
def analyze(d):
    if not d['not_a_design'] or any(d[k] is not None for k in ('actual_assembly_mass_kg','actual_selected_material','actual_design_thickness_mm','actual_boq')):
        raise ValueError('unverified design assertion')
    if len(d['materials'])!=2 or len(d['required_evidence'])!=7 or any(x['actual_evidence'] is not None for x in d['required_evidence']):
        raise ValueError('scope/evidence mismatch')
    a,b=d['materials']
    if a['reference_mm']!=b['reference_mm']:raise ValueError('reference thickness mismatch')
    g=converted(a,d['conversion'])
    pc=converted(b,d['conversion'])
    result={'glass':str(g),'pc':str(pc.quantize(Decimal('0.01')))}
    if result!=d['expected_display_mass_kg_m2']:raise ValueError('unit mismatch')
    return {'reference_kg_m2':result,'missing_assembly_evidence':len(d['required_evidence']),'actual_selected_material':None,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'transparent_material_reference.json').read_text())),indent=2))
