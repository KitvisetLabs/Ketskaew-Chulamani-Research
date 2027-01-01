"""Owner-form traceability only; no structural design or IFC export."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def analyze(d,sheet,trace):
    by={x['id']:x for x in d['objects']}
    if len(by)!=17 or len(by)!=len(d['objects']):raise ValueError('object identity/count')
    inputs={x['id'] for x in sheet['inputs']}
    costs={x['id'] for x in trace['cost_template']}
    req={x['id'] for x in trace['requirements']}
    counts={}
    for x in by.values():
        kind=x['type']
        counts[kind]=counts.get(kind,0)+1
        if not set(x['requires'])<=inputs or x['cost_package'] not in costs or not set(x['requirements'])<=req:
            raise ValueError('unmapped requirement/input/package')
        if x['drawings_reviewed'] or any(x[k] is not None for k in ('geometry_ref','area_m2','volume_m3','net_material_mass_kg','actual_quantity','actual_rate_thb')):
            raise ValueError('actual takeoff not available')
        if kind in ('pillar','subsidiary_stupa'):
            pair=by.get(x['symbolic_pair'])
            expected='subsidiary_stupa' if kind=='pillar' else 'pillar'
            if not pair or pair['type']!=expected or pair['symbolic_pair']!=x['id']:
                raise ValueError('concept pairing')
    if counts!=d['expected_concept_counts']:raise ValueError('concept count')
    if d['actual_site_confirmed'] or d['actual_boq_total_thb'] is not None or d['physical_floor_count'] is not None:
        raise ValueError('unverified site or floor/cost')
    return {'concept_object_counts':counts,'concept_objects':len(by),'actual_takeoff_rows':0,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    def get(name):return json.loads((b/name).read_text())
    print(json.dumps(analyze(get('concept_object_register.json'),get('construction_sheet.json'),get('requirement_cost_trace.json')),indent=2))
