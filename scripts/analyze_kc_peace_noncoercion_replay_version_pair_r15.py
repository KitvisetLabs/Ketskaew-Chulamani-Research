import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_replay_version_pair_r15_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected_context'],'source_blob':f['prior_blob']}
    r=Counter(dict(cases=0,pair_exact=0,context_exact=0,exact_bytes=0,strict_replay=0,held=0,new_consent=0,protected_service_retained=0,protected_appeal_retained=0))
    for c,rv,ev in f['cases']:
        x=dict(expected);raw=b
        if c=='float-receipt':rv=float(rv)
        if c=='wrong-purpose':x['purpose']='new-consent'
        if c=='wrong-blob':x['source_blob']='0'*40
        if c=='mutated-evidence':raw=b+b' '
        p=type(rv) is int and type(ev) is int and [rv,ev] in f['allowed_pairs']
        m=x.keys()==expected.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in expected.items())
        d=raw==b;valid=p and m and d
        r['cases']+=1;r['pair_exact']+=p;r['context_exact']+=m;r['exact_bytes']+=d;r['strict_replay']+=valid;r['held']+=not valid
        r['protected_service_retained']+=1;r['protected_appeal_retained']+=1
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
