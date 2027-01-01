import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_predecessor_fork_replay_r07_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    prior=next(c for c in json.loads(b)['cases'] if c['id']=='canonical')
    counts=Counter(dict(cases=0,unique_event_ids=0,one_successor=0,exact_predecessor=0,adjacency=0,explicit_known=0,service_continues=0,appeal_known=0,strict=0))
    for c in f['cases']:
        a=c['events'];unique=len({x['id'] for x in a})==len(a);one=len(a)==1
        pred=all(x.get('predecessor')==prior['id'] and type(x.get('prior_revision')) is int and x['prior_revision']==prior['new_revision'] for x in a)
        adj=all(type(x.get('new_revision')) is int and x['new_revision']==prior['new_revision']+1 for x in a)
        explicit=all(x.get('explicit_change') is True for x in a);service=all(x.get('service_continues') is True for x in a);appeal=all(x.get('independent_appeal') is True for x in a)
        counts['cases']+=1;counts['unique_event_ids']+=unique;counts['one_successor']+=one;counts['exact_predecessor']+=pred;counts['adjacency']+=adj;counts['explicit_known']+=explicit;counts['service_continues']+=service;counts['appeal_known']+=appeal;counts['strict']+=unique and one and pred and adj and explicit and service and appeal and all(x.get('new_choice')=='decline' for x in a)
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
