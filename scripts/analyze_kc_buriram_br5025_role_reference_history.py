import json,hashlib
from pathlib import Path
from collections import Counter
from decimal import Decimal
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br5025_role_reference_history_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    subject=Counter();reference=Counter();units=Counter();n=Counter()
    for r in f['rows']:
        role=r['identity_role'];n[role]+=1
        if role=='subject':
            assert r['subject']=='BR5025';subject[str(r['fy'])]+=r['budget_thb'];units[r['unit']]+=Decimal(str(r['quantity']))
        else:
            assert role=='reference' and r['subject']=='BR5062';reference[str(r['fy'])]+=r['budget_thb']
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(subject_rows=n['subject'],reference_rows=n['reference'],subject_year_totals=dict(subject),reference_year_totals=dict(reference),subject_place_units=int(units['place']),subject_km_units=float(units['km']))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
