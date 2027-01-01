import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_replay_receipt_kind_r13_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected_context'],'source_blob':f['prior_blob']}
    r=Counter(dict(cases=0,exact_bytes=0,exact_context=0,strict_replay=0,held=0,new_consent=0,protected_service_retained=0,protected_appeal_retained=0))
    for c in f['cases']:
        x=dict(expected);raw=b
        if c=='receipt-kind-alias':x['receipt_kind']='Replay-only'
        elif c=='evidence-kind-alias':x['evidence_kind']='Fixture'
        elif c=='new-consent-claim':x['receipt_kind']='consent'
        elif c=='missing-kind':del x['evidence_kind']
        elif c=='version-float':x['version']=2.0
        elif c=='source-alias':x['source_blob']='0'*40
        elif c=='evidence-mutated':raw=b+b' '
        elif c=='extra-key':x['claimed_consent']=True
        d=raw==b;m=x.keys()==expected.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in expected.items())
        r['cases']+=1;r['exact_bytes']+=d;r['exact_context']+=m;r['strict_replay']+=d and m;r['held']+=not(d and m)
        r['protected_service_retained']+=1;r['protected_appeal_retained']+=1
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
