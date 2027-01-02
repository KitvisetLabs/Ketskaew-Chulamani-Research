"""Historical selected-source integration with exact documentary-role deduplication."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_selected_source_role_dedup_scope_fixture.json").read_text())
    pins=[{"round":306,"path":"02-Design-and-Architecture/pre_feasibility/kc_buriram_farm_pond_planned_unit_scope_fixture.json","blob":"a7f9d667f6d155cc69e929dd97a99fdd42c8ea7d","commit":"e094842759727b4c3c35f1a8d990856c3ad3e190"},{"round":307,"path":"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_cross_year_place_scope_fixture.json","blob":"bf96fc7083dd338244841890d0b83788aec0c6c6","commit":"dd113de522609166aa7eb89808156f11033c566f"},{"round":308,"path":"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_chani_locality_year_scope_fixture.json","blob":"538762a4f90dcb66672fcb32b1cd9a19d7d38a2e","commit":"7f382ba71147b23be3bcfc7300f1c94a710c2c1f"},{"round":309,"path":"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_lam_plai_mat_lahan_sai_scope_fixture.json","blob":"c04b44da4cafbc9cf9651d610cfc6788952c9479","commit":"eba969d45acdea94d7f7f58b316b1d50e2e02564"},{"round":310,"path":"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_pakham_locality_year_scope_fixture.json","blob":"20ab31a2183ddcb5d8fec9b7bfd4253a089e1c0e","commit":"ee24f308763150336d84bd008e5995e83701c8c5"},{"round":311,"path":"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_krasang_satuek_locality_year_scope_fixture.json","blob":"6a8e7549f92aeec2a06a3352391b10358947ab0a","commit":"25b3a538d8afe6dcede28a96ad3bfd8b83c6856d"},{"round":312,"path":"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_satuek_khu_mueang_locality_scope_fixture.json","blob":"8e664b784380eaf169678386f49fdd0db1c0b8c6","commit":"e078ef795181c16092555e8816b3df41fa98d311"},{"round":313,"path":"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_na_pho_prakhon_chai_locality_scope_fixture.json","blob":"23c3a43b5b2132d090feda168b2f8b740d582229","commit":"66fd332ddb6d90a5691f320f22d0e67c4cfc92d3"},{"round":314,"path":"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_mueang_prakhon_locality_scope_fixture.json","blob":"93ab49def2e9ee89f9db66863cc93b25c408bb9f","commit":"a34f3ff19fc440a2226528878f035c6e20726d71"},{"round":315,"path":"02-Design-and-Architecture/pre_feasibility/kc_buriram_pond_nang_rong_krasang_overlap_scope_fixture.json","blob":"d811e924d5741fcc671883b5948599210c9b99ea","commit":"4732635bb4d10c255d51a7c1d13b4b5ea02f30d8"}]
    assert f["source_pins"]==pins
    groups={}; n=0
    for pin in pins:
        raw=(ROOT/pin["path"]).read_bytes()
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==pin["blob"]
        old=json.loads(raw)
        assert old["owner_site"]==f["owner_site"]
        for r in old["rows"]:
            n+=1
            if pin["round"]==306:
                label=r["place"]; district="Nang Rong"
            else: label=r["subdistrict"]; district=r["district"]
            key="|".join((str(r["fy"]),label,district,"farm-pond-planned"))
            groups.setdefault(key,[]).append(dict(q=r["planned_ponds"],v=r["budget_thb"],id=pin["round"],url=r["url"]))
    duplicate_details=[]; dup_rows=0; mat={}; year={}
    for key,rows in groups.items():
        fy,l,d,role=key.split("|")
        z=rows[0]
        if len(rows)>1:
            # Same documentary role, exact location/year AND identical quantities and URL.
            # Conflicts are not deduplicated or silently reconciled.
            assert all((q["q"],q["v"],q["url"])==(z["q"],z["v"],z["url"]) for q in rows), "held conflicting source"
            duplicate_details.append([key,rows]); dup_rows+=len(rows)-1
        mat.setdefault(l+"|"+d,{"64":None,"65":None,"66":None})[fy]=z["q"]
        a=year.setdefault(fy,dict(rows=0,quantity=0,budget_thb=0))
        a["rows"]+=1; a["quantity"]+=z["q"]; a["budget_thb"]+=z["v"]
    complete=[v for v in mat.values() if all(q is not None for q in v.values())]
    totals={y:sum(v[y] for v in complete) for y in ("64","65","66")}
    return dict(source_rows=n,unique_rows=len(groups),duplicate_keys=len(duplicate_details),duplicate_rows=dup_rows,duplicate_details=duplicate_details,selected_year_stats=year,locality_labels=len(mat),complete_labels=len(complete),incomplete_labels=len(mat)-len(complete),complete_selected_quantities=totals)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
