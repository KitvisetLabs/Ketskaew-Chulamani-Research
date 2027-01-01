import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br5045_role_year_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    y=Counter();roles=set()
    for r in f['rows']:
        assert r['subject']=='BR5045' and r['reference']=='BR5024'
        y[str(r['fy'])]+=r['budget_thb'];roles.add(r['role'])
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=sum(r['planned_places'] for r in f['rows']),years=dict(y),distinct_roles=len(roles))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
