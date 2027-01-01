import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_predecessor_revision_r06_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b);prior=next(c for c in old['cases'] if c['id']=='withdraw')
    counts=Counter(dict(cases=0,predecessor_exact=0,adjacency_exact=0,explicit_known=0,service_continues=0,appeal_known=0,strict=0))
    for c in f['cases']:
        rev=c.get('prior_revision'); nxt=c.get('new_revision')
        pred=c.get('prior_id')==prior['id'] and type(rev) is int and rev==prior['new_revision'] and c.get('prior_choice')==prior['new_choice']
        adjacent=type(rev) is int and type(nxt) is int and nxt==rev+1
        explicit=c.get('explicit_change') is True;service=c.get('service_continues') is True;appeal=c.get('independent_appeal') is True
        counts['cases']+=1;counts['predecessor_exact']+=pred;counts['adjacency_exact']+=adjacent;counts['explicit_known']+=explicit;counts['service_continues']+=service;counts['appeal_known']+=appeal;counts['strict']+=pred and adjacent and c.get('new_choice')=='opt-in' and explicit and service and appeal
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
