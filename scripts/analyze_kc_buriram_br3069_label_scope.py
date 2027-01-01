import json,hashlib
from fractions import Fraction
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br3069_label_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    n=Counter();u=Counter();shares=[];unknown='';district=set()
    for r in f['rows']:
        role=r['identity_scope'];n[role]+=1;u[(role,r['unit'])]+=r['quantity'];district.add(r['district_label'])
        share=str(Fraction(r['budget_thb'],r['parent_thb']))
        if role=='coded-BR3069':shares.append(share)
        else:assert role=='uncoded-candidate';unknown=share
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(coded_rows=n['coded-BR3069'],coded_places=u[('coded-BR3069','place')],coded_km=u[('coded-BR3069','km')],uncoded_rows=n['uncoded-candidate'],uncoded_km=u[('uncoded-candidate','km')],coded_shares=shares,uncoded_share=unknown,districts=len(district))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
