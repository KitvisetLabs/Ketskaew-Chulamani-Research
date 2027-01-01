import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4013_category_scope_history_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    rows=json.loads(b)['records']; heading=[];subject=[];reference=[];remainder=[];selected=[]
    for s in f['sources']:
        subset=[r for r in rows if r[0]==s['year'] and r[3]==s['role']]
        a=sum(r[6] for r in subset if r[1]=='BR4013');c=sum(r[6] for r in subset if r[1]!='BR4013' and r[2]=='BR4013')
        heading.append(s['heading']);subject.append(a);reference.append(c);remainder.append(s['heading']-a-c);selected.append(len(subset))
    return dict(heading=heading,subject=subject,reference=reference,unselected_remainder=remainder,selected_rows=selected)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
