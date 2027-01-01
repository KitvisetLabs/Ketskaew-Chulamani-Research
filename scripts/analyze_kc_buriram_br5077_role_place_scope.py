import json,hashlib
from fractions import Fraction
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br5077_role_place_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    shares=[];safety=0
    for r in f['rows']:
        assert r['subject']=='BR5077' and r['reference']=='BR3070'
        shares.append(str(Fraction(r['budget_thb'],r['parent_thb'])))
        if r['role']=='road-safety':safety=r['budget_thb']//r['places'];assert r['budget_thb']%r['places']==0
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=sum(r['places'] for r in f['rows']),nominal_thb=sum(r['budget_thb'] for r in f['rows']),shares=shares,safety_budget_arithmetic_per_planned_place=safety)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
