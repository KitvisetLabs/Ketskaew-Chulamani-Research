import json,hashlib
from fractions import Fraction
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br5028_role_year_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    y=Counter();d=set();shares=[];unknown=0
    for r in f['rows']:
        assert r['subject']=='BR5028' and r['reference']=='BR4013'
        y[str(r['fy'])]+=r['budget_thb'];d.add(r['district_label'])
        if r['parent_thb'] is None:unknown+=1
        else:shares.append(str(Fraction(r['budget_thb'],r['parent_thb'])))
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=sum(r['planned_places'] for r in f['rows']),years=dict(y),district_labels=len(d),known_shares=shares,unknown_parent=unknown)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
