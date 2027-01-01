import json,hashlib
from fractions import Fraction
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4058_role_year_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    y=Counter();shares=[];maintenance={}
    for r in f['rows']:
        assert r['subject']=='BR4058' and r['reference']=='highway2445'
        y[str(r['fy'])]+=r['budget_thb'];share=Fraction(r['budget_thb'],r['parent_thb']);shares.append(str(share))
        if r['role']=='maintenance':maintenance[r['fy']]=(r['budget_thb'],share)
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=sum(r['planned_places'] for r in f['rows']),years=dict(y),shares=shares,maintenance_nominal_ratio=str(Fraction(maintenance[66][0],maintenance[65][0])),maintenance_share_ratio=str(maintenance[66][1]/maintenance[65][1]))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
