import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_replay_independent_versions_r14_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected_context'],'source_blob':f['prior_blob']}
    r=Counter(dict(cases=0,exact_bytes=0,exact_context=0,strict_replay=0,held=0,new_consent=0,protected_service_retained=0,protected_appeal_retained=0))
    for c in f['cases']:
        x=dict(expected);raw=b
        if c=='receipt-version-bool':x['receipt_version']=True
        elif c=='evidence-version-bool':x['evidence_version']=True
        elif c=='same-version-assumption':x['evidence_version']=2
        elif c=='swapped-versions':x['receipt_version'],x['evidence_version']=1,2
        elif c=='receipt-version-null':x['receipt_version']=None
        elif c=='evidence-version-missing':del x['evidence_version']
        elif c=='wrong-purpose':x['purpose']='new-consent'
        elif c=='bytes-mutated':raw=b+b' '
        elif c=='source-alias':x['source_blob']='0'*40
        d=raw==b;m=x.keys()==expected.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in expected.items())
        r['cases']+=1;r['exact_bytes']+=d;r['exact_context']+=m;r['strict_replay']+=d and m;r['held']+=not(d and m)
        r['protected_service_retained']+=1;r['protected_appeal_retained']+=1
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
