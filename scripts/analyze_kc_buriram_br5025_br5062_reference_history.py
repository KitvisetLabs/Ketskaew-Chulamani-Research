import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br5025_br5062_reference_history_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b);assert ['BR5062',10000000] in old['source66']['rows'] and old['source66']['heading']==25000000
    rows=f['records'];sub=[r for r in rows if r[1]=='BR5025'];ref=[r for r in rows if r[1]!='BR5025' and r[2]=='BR5025']
    return dict(mentions=len(sub)+len(ref),subject_matches=len(sub),reference_only=len(ref),subject_nominal=sum(r[5] for r in sub),reference_nominal=sum(r[5] for r in ref),selected_remainders=[s['heading']-sum(r[5] for r in rows if r[0]==s['year'] and r[3]==s['role']) for s in f['sources']],br5062_same_code_role_count=len({r[3] for r in rows if r[1]=='BR5062'}))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
