"""Historical procurement award geometry and normalization; not a BOQ or current price.
Na Phu SAO, 19 Jan 2023, all rights reserved:
https://www.tambolnaphu.go.th/attachments/article/112/f1.pdf
"""
import json
from decimal import Decimal
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility/na_phu_road_award_reference.json'
def normalize(d):
    w,l,t,minimum,total,shoulder=(Decimal(d[k]) for k in ('width_m','length_m','thickness_m','minimum_area_m2','award_total_thb','shoulder_width_each_m'))
    if min(w,l,t,minimum,total,shoulder)<=0 or w*l!=minimum:
        raise ValueError('nominal rectangular area mismatch/invalid input')
    return {'nominal_area_m2':w*l,'nominal_geometric_slab_m3':w*l*t,
            'nominal_shoulders_plan_area_m2':2*shoulder*l,
            'award_per_minimum_m2':(total/minimum).quantize(Decimal('0.01')),
            'award_per_nominal_length_m':(total/l).quantize(Decimal('0.01'))}
def load():
    d=json.loads(FILE.read_text())
    assert all(d[k] is None for k in ('actual_KC_route','actual_as_built','actual_payment','actual_KC_cost','actual_KC_access'))
    return d
if __name__=='__main__':
    for k,v in normalize(load()).items(): print(k,v)
