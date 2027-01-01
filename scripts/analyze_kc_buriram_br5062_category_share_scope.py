import json,hashlib
from fractions import Fraction
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br5062_category_share_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b);refs={(r['fy'],r['role'],r['budget_thb'],r['subject']) for r in old['rows'] if r['identity_role']=='reference'}
    shares=[];residuals=[];matched=0
    for r in f['rows']:
        assert r['subject']=='BR5062' and r['reference']=='BR5025'
        matched+=(r['fy'],r['role'],r['budget_thb'],r['subject']) in refs
        shares.append(str(Fraction(r['budget_thb'],r['parent_thb'])));residuals.append(r['parent_thb']-r['budget_thb'])
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=sum(r['planned_places'] for r in f['rows']),matched_prior_reference_rows=matched,shares=shares,category_residuals=residuals)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
