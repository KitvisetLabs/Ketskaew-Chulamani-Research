"""Numerical cross-reference RFD community forest listings and SAO administration.
https://www.forest.go.th/ppd/network-30/
https://www.forest.go.th/ppd/network30/
https://www.tambolnaphu.go.th/index.php/basic-data/basic-information-general-condition
Not boundaries, tenure, legal status, actual land or permission.
"""
import json
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility/na_phu_community_forest_review.json'
def load(): return json.loads(FILE.read_text())
def compare(d):
    if any(d[k] is not None for k in ('actual_KC_parcel','actual_forest_area','actual_forest_boundary','actual_legal_status','actual_land_use_permission')):
        raise ValueError('unsupported spatial/legal claim')
    a,b,c=d['sources']
    ma,mb=[{e['moo'] for e in src['entries']} for src in (a,b)]
    if len(ma)!=len(a['entries']) or len(mb)!=len(b['entries']): raise ValueError('duplicate village')
    cd=set(c['village_numbers'])
    if not (ma|mb)<=cd: raise ValueError('wrong administrative scope')
    return {'shared_moo':sorted(ma&mb),'first_only':sorted(ma-mb),'second_only':sorted(mb-ma),
            'not_listed_either':sorted(cd-(ma|mb)),'counts':[len(ma),len(mb),len(cd)]}
if __name__=='__main__': print(compare(load()))
