import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_replay_policy_revision_r16_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    p=json.loads(b);assert p['allowed_pairs']==f['allowed_pairs']
    expected={**f['expected_context'],'policy_blob':f['prior_blob']}
    r=Counter(dict(cases=0,pair_exact=0,scope_exact=0,strict_replay=0,held=0,new_consent=0,protected_service_retained=0,protected_appeal_retained=0))
    for c in f['cases']:
        x=dict(expected);rv,ev=2,1
        if c=='second-pair':rv,ev=3,2
        elif c=='wrong-policy-revision':x['policy_revision']='R14'
        elif c=='wrong-policy-blob':x['policy_blob']='0'*40
        elif c=='schema-bool':x['schema_version']=True
        elif c=='unlisted-pair':rv,ev=2,2
        elif c=='pair-bool':ev=True
        elif c=='missing-policy-revision':del x['policy_revision']
        elif c=='wrong-purpose':x['purpose']='consent'
        elif c=='extra-claim':x['new_consent']=True
        pair=type(rv) is int and type(ev) is int and [rv,ev] in p['allowed_pairs']
        scope=x.keys()==expected.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in expected.items())
        r['cases']+=1;r['pair_exact']+=pair;r['scope_exact']+=scope;r['strict_replay']+=pair and scope;r['held']+=not(pair and scope)
        r['protected_service_retained']+=1;r['protected_appeal_retained']+=1
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
