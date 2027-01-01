"""LDD 02/05/2567 point inventory vs ONWR 2566 basin evidence.
https://orgweb.ldd.go.th/sources/img/part_document/FILES_13244_690d9daab3686.pdf
https://division.dwr.go.th/wad/images/BookPDF/Plan-flood/05-flood-Mun.pdf
Rights retained; no coordinates transferred, no physical or legal inference.
"""
import json
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility/na_phu_wetland_catalog_review.json'
def load(): return json.loads(FILE.read_text())
def review(d):
    if any(d[k] is not None for k in ('actual_KC_parcel','actual_KC_water_supply','actual_KC_flood_hazard','actual_wetland_boundary','actual_KC_permissions')):
        raise ValueError('unsupported site inference')
    ids={r[0] for r in d['na_phu_records']}
    if len(ids)!=len(d['na_phu_records']): raise ValueError('duplicate catalog identifier')
    other=d['same_name_other_district']
    same_names=[r[0] for r in d['na_phu_records'] if r[1]==other['name']]
    return {'na_phu_catalog_entries':len(ids),'same_name_ids':same_names+[other['code']],
            'other_nong_yai_subdistrict':d['separate_nong_yai']['subdistrict'],
            'basin_code':d['basin_ref']['basin_code']}
if __name__=='__main__': print(review(load()))
