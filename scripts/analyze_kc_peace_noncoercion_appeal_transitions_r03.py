import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_appeal_transitions_r03_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    assert json.loads(b)['expected']['strict']==1
    counts=Counter(dict(cases=0,allowed_trace=0,independence_known=0,confidential_known=0,appeal_known=0,voluntary_if_withdrawn=0,service_continues=0,strict=0))
    for c in f['cases']:
        trace=c['events']; valid=trace in (['received','independent-review','appeal-open'],['received','withdrawn'])
        ind=c.get('independent_reviewer') is True; conf=c.get('confidential_intake') is True; appeal=c.get('appeal_available') is True
        vol='withdrawn' not in trace or c.get('withdrawal_voluntary') is True; service=c.get('service_continues') is True
        counts['cases']+=1;counts['allowed_trace']+=valid;counts['independence_known']+=ind;counts['confidential_known']+=conf;counts['appeal_known']+=appeal;counts['voluntary_if_withdrawn']+=vol;counts['service_continues']+=service;counts['strict']+=valid and ind and conf and appeal and vol and service
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
