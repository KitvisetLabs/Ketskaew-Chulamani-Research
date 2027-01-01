import json,hashlib
from fractions import Fraction
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br3070_subject_reference_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    previous=json.loads(b);prior_refs=sum(r['reference']=='BR3070' and r['subject']=='BR5077' for r in previous['rows'])
    u=Counter();n=Counter();shares=[];ref=''
    for r in f['rows']:
        role=r['identity_role'];n[role]+=1;u[(role,r['unit'])]+=r['quantity'];share=str(Fraction(r['budget_thb'],r['parent_thb']))
        if role=='subject':assert r['subject']=='BR3070';shares.append(share)
        else:assert r['subject']=='unassigned-branch';ref=share
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(subject_rows=n['subject'],subject_place_units=u[('subject','place')],subject_km=u[('subject','km')],reference_rows=n['reference'],reference_km=u[('reference','km')],prior_reference_rows=prior_refs,subject_shares=shares,reference_share=ref)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
