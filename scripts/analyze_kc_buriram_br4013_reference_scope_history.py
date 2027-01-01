import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4013_reference_scope_history_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    p=[pin(x['path'],x['blob']) for x in f['prior_pins']]
    rows=f['records']; subject=[r for r in rows if r[1]=='BR4013']; ref=[r for r in rows if r[1]!='BR4013' and r[2]=='BR4013']
    assert [[y,r,u,n,a] for y,c,other,r,u,n,a in subject]==p[0]['records']
    assert ['64','bridge widening',1,5000000] in p[1]['records'] and ['66','shoulder',1,10000000] in p[1]['records']
    return dict(mentions=len(subject)+len(ref),subject_rows=len(subject),reference_rows=len(ref),subject_nominal=sum(r[6] for r in subject),reference_nominal=sum(r[6] for r in ref),reference_subjects=sorted({r[1] for r in ref}),mixed_denominator='hold' if len({r[4] for r in subject})>1 else 'single')
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
