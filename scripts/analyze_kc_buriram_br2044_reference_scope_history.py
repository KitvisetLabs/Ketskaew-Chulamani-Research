import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br2044_reference_scope_history_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b);assert ['BR5007',8000000] in old['source64']['rows'] and old['source64']['heading']==114500000
    a=f['records'];s=[r for r in a if r[0]=='BR2044'];ref=[r for r in a if r[0]!='BR2044' and r[1]=='BR2044']
    return dict(mentions=len(s)+len(ref),subject_rows=len(s),reference_rows=len(ref),subject_nominal=sum(r[4] for r in s),reference_nominal=sum(r[4] for r in ref),selected_remainders=[x['heading']-sum(r[4] for r in a if r[2]==x['role']) for x in f['sources']])
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
