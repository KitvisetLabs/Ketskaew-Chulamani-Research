import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load(): return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br3061_role_category_history_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    years=Counter();units=Counter();roles=set()
    for r in f['rows']:
        assert r['unit'] in ('place','km') and (r['parent_budget_thb'] is None or r['parent_budget_thb']>=r['budget_thb'])
        years[str(r['fy'])]+=r['budget_thb'];units[r['unit']]+=r['quantity'];roles.add(r['role'])
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),year_totals=dict(years),planned_place_units=units['place'],planned_km_units=units['km'],distinct_roles=len(roles))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
