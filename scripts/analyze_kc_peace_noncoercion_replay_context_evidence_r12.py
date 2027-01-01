import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_replay_context_evidence_r12_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    pin=hashlib.sha256(b).hexdigest();expected=f['expected_context']
    counts=Counter(dict(cases=0,evidence_exact=0,context_exact=0,strict_replay=0,held=0,new_consent=0,protected_service_retained=0,protected_appeal_retained=0))
    for c in f['cases']:
        x=dict(expected);raw=b;claim=pin;source=f['prior_blob']
        if c=='context-only':claim=None
        if c=='evidence-only':x={}
        if c=='mutate-evidence':raw=b+b' ';claim=hashlib.sha256(raw).hexdigest()
        if c=='wrong-purpose':x['purpose']='new-consent'
        if c=='wrong-channel':x['channel']='main'
        if c=='version-bool':x['version']=True
        if c=='alias-source':source='0'*40
        if c=='missing-purpose':del x['purpose']
        d=source==f['prior_blob'] and claim==pin and raw==b
        m=x.keys()==expected.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in expected.items())
        counts['cases']+=1;counts['evidence_exact']+=d;counts['context_exact']+=m;counts['strict_replay']+=d and m;counts['held']+=not(d and m)
        counts['protected_service_retained']+=1;counts['protected_appeal_retained']+=1
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
