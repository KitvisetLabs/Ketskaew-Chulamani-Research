"""LDD Wetland inventory 02/05/2567, reported completeness not parcel coverage.
https://orgweb.ldd.go.th/sources/img/part_document/FILES_13244_690d9daab3686.pdf
Rights retained; selected facts from Tables 4-2 and 4-4.
"""
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility/wetland_catalog_missingness_review.json'
def load(): return json.loads(FILE.read_text())
def review(d):
    if any(d[k] is not None for k in ('actual_KC_parcel','actual_KC_wetland_absence','actual_KC_clearance')):
        raise ValueError('unsupported site claim')
    p=d['province']
    if p['located_retained']+p['unresolved']!=p['registered'] or sum(p['located_type_counts'])!=p['located_retained'] or sum(p['unresolved_type_counts'])!=p['unresolved']:
        raise ValueError('source count mismatch')
    def pct(n): return (Decimal(n)*100/p['registered']).quantize(Decimal('0.01'))
    located,unresolved=pct(p['located_retained']),pct(p['unresolved'])
    if located!=Decimal(p['reported_located_pct']) or unresolved!=Decimal(p['reported_unresolved_pct']):
        raise ValueError('source proportion mismatch')
    rows=d['district_unresolved']
    if len({x[0] for x in rows})!=len(rows): raise ValueError('duplicate ID')
    return {'located_pct':located,'unresolved_pct':unresolved,'district_unresolved_count':len(rows),'subdistrict_record_counts':dict(Counter(x[1] for x in rows))}
if __name__=='__main__': print(review(load()))
