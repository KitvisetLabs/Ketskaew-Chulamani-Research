import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br5024_reference_scope_history_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return b
def run(f):
    old=json.loads(pin(f['prior_path'],f['prior_blob']));assert ['BR5024',10000000] in old['source64']['rows']
    pin(f['owner_note']['path'],f['owner_note']['blob'])
    rows=f['records']; subject=[r for r in rows if r[1]=='BR5024'];ref=[r for r in rows if r[1]!='BR5024' and r[2]=='BR5024']
    units=sorted({r[4] for r in subject})
    return dict(mentions=len(subject)+len(ref),subject_matches=len(subject),reference_only=len(ref),subject_nominal=sum(r[6] for r in subject),reference_nominal=sum(r[6] for r in ref),subject_unit_classes=units,mixed_denominator='hold' if len(units)>1 else 'single')
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
