import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_consent_revision_r05_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    assert json.loads(b)['expected']['strict']==2
    counts=Counter(dict(cases=0,revision_exact=0,known_change=0,explicit_known=0,service_continues=0,appeal_known=0,strict=0))
    for c in f['cases']:
        a,b=c.get('prior_revision'),c.get('new_revision')
        rev=type(a) is int and type(b) is int and (a,b)==(1,2)
        known=(c.get('old_choice'),c.get('new_choice')) in (('opt-in','decline'),('decline','opt-in'))
        explicit=c.get('explicit_change') is True;service=c.get('service_continues') is True;appeal=c.get('independent_appeal') is True
        counts['cases']+=1;counts['revision_exact']+=rev;counts['known_change']+=known;counts['explicit_known']+=explicit;counts['service_continues']+=service;counts['appeal_known']+=appeal;counts['strict']+=rev and known and explicit and service and appeal
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
