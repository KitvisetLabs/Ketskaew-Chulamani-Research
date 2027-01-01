import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br3001_role_quantity_history_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b); rows=f['records']; d={(y,r):(n,a) for y,r,n,a in rows}
    for y,r,n,a in rows:
        if r=='bridge widening': assert ['BR3001',n,a] in old['source'+y]['rows']
    s5,s6=[d[(y,'shoulder')] for y in ('65','66')]; b5,b6=[d[(y,'bridge widening')] for y in ('65','66')]
    return dict(rows=len(rows),year_role_pairs=len(d),year_pairs=len({y for y,r in d}),shoulder65_66_nominal_equal=s5[1]==s6[1],shoulder65_66_planned_units=[s5[0],s6[0]],bridge65_66_planned_units=[b5[0],b6[0]],bridge65_66_nominal_delta=b6[1]-b5[1])
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
