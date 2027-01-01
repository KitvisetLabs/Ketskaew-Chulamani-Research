"""Validate research evidence request coverage and receipt metadata; no approval logic."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def metadata_complete(fields, record):
    return all(isinstance(record.get(k),str) and record[k].strip() for k in fields)
def analyze(sheet,dictionary,plan):
    ids={x['id'] for x in sheet['inputs']}
    ind={x['indicator_id'] for x in dictionary['indicators']}
    seen=[x['id'] for x in plan['requests']]
    if len(seen)!=22 or set(seen)!=ids or len(set(seen))!=len(seen):
        raise ValueError('input coverage')
    mapped=[v for x in plan['requests'] for v in x['indicator_ids']]
    if len(mapped)!=14 or set(mapped)!=ind:
        raise ValueError('indicator coverage')
    gates={}
    for row in plan['requests']:
        g=row['earliest_screening_gate']
        if g not in {'M1','M2','M3','M6','M7'}:
            raise ValueError('unknown milestone')
        gates[g]=gates.get(g,0)+1
        if row['actual_received'] or row['actual_document_ref'] is not None or row['public_release_reviewed']:
            raise ValueError('requests are not received or release-approved')
    return {'requests':len(seen),'indicators_linked':len(mapped),'requests_by_earliest_screen':dict(sorted(gates.items())), 'received':0,'public_release_approved':0,'site_confirmed':False,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'construction_sheet.json').read_text()),
      json.loads((ROOT/'datasets/m2-site-baseline/indicator_dictionary.json').read_text()),
      json.loads((b/'evidence_request_plan.json').read_text())),indent=2))
