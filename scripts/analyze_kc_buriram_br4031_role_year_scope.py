import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4031_role_year_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    y=Counter();u=Counter();d=set()
    for r in f['rows']:
        assert r['subject']=='BR4031' and r['reference']=='highway2061'
        y[str(r['fy'])]+=r['budget_thb'];u[r['unit']]+=r['quantity'];d.add(r['district_label'])
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),years=dict(y),places=u['place'],km=u['km'],district_labels=len(d))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
