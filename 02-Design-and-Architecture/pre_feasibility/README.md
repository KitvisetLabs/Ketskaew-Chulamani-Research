# KC-CF-R01 — Construction pre-feasibility / แบบตรวจความพร้อมก่อนศึกษาการก่อสร้างจริง

**Primary objective:** research toward actual real-world construction of Chulamani alongside the mandatory P-007 peace purpose. The 2026-12-29 owner clarification is recorded in separate [scope PR #1](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/pull/1), still pending review; this research PR does not merge or change that scope. **Status:** pre-feasibility evidence/requirements sheet and synthetic arithmetic fixture, NOT an approved design, permit, cost quote, procurement or authorization to build. Input: main `37e538e49c98311352248033b781d75cb5cc104b`, accessed 2026-12-29.

## Canonical requirements and construction basis

Read KitvisetLabs [P-007 WHY](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/RESEARCH/WHY_WEALTH_AND_POWER_MUST_BUILD_CHULAMANI.md) and [foundational peace principle](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/FOUNDATIONAL_PEACE_PRINCIPLE.md) first. The owner's normative thesis that wealth and power should become public benefit and moral responsibility through Chulamani is the purpose/value gate, not empirical proof of exclusive peace pathway. Real construction is a primary research goal, not merely symbolism or water research.

[Project Concept and Requirements KC-REQ-001–005](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/docs/PROJECT_CONCEPT_AND_REQUIREMENTS.md) records owner-confirmed concepts: celestial Tavatimsa temple (not a wat), human-world Maitreya temple representation distinct; symbolic signal across 16 heavenly/15 earthly levels and golden Suwannarat underworld; Eiffel-like form; **7 pillars and 7 inverted-bell subsidiary stupas around the central transparent stupa**, transparent stupas, black world-map globe finial, continuous sacred-water display to central pool. Preserve this source concept, but dimensions, material, structural behavior and water throughput remain unconfirmed. No design or engineering values may be inferred from symbolism. All original KitvisetLabs sources are pinned above, rights-cleared original material Apache-2.0; external rights remain separate.

## Site and approvals: explicit unresolved inputs

Proposed KC area is **Na Phu, Yang Si Surat, Maha Sarakham**, source [New City and Local Economy Masterplan](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/docs/NEW_CITY_AND_LOCAL_ECONOMY_MASTERPLAN.md), not an exact confirmed parcel or build approval. It must not be conflated with the separate KitvisetLabs [Agro-Atmospheric-Water Research README](https://github.com/KitvisetLabs/Agro-Atmospheric-Water-Research/blob/8bc1152b44d673d6f268c3001c4f3cfdb743f583/README.md) design context **Na Pho / Buri Ram** (pinned commit `8bc1152b44d673d6f268c3001c4f3cfdb743f583`, accessed 2026-12-29; root Apache-2.0 for rights-cleared original materials). Its weather records cannot substitute for KC site evidence. KC-M2 [source baseline](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/datasets/m2-site-baseline/README.md) still has 14/14 missing/null indicator values.

The Thai Department of Public Works and Town & Country Planning [land-use planning screening portal](https://townsquare.dpt.go.th/lup) and Department of Lands [LandsMaps guidance](https://www.dol.go.th/cco-bangpakong/press-release/news-1797480136/) are referenced at point of use, accessed 2026-12-29; live document version/date is the access date, agency page rights retained. They are preliminary screening references only, not parcel/title/boundary/permission determinations. No site query was submitted, no private records were acquired, no paid request or permit was filed. Competent local authority, verified rights/survey, qualified professional review and actual project-specific approvals are still required.

## Actual evidence-register output

[construction_sheet.json](construction_sheet.json) records 5 canonical requirement entries and **22 construction-specific actual inputs all unknown/null**. It adds structured next evidence requirements to M2 without changing that dataset or substituting zero. The [CSV view](requirements_sheet.csv) is a readable view of those same input rows (empty value + explicit unknown). Categories cover:

| Domain | Count | Required work |
|---|---:|---|
| Site/resource/legal | 6 | land/title, planning, survey, geotech and cross-lane resource data |
| Design | 6 | owner brief/occupancy, pillars, translucent materials, globe/condenser, structural actions |
| Operations | 5 | recirculation, losses/makeup, AWH quality-adjusted supply, reservoir and energy |
| Construction | 5 | sequence/temp works/QA, BOM, cost/roles, safety/permissions, commissioning |

Counts identify missing procurement/design inputs, not actual measured values. This is a source-grounded requirements traceability result, not architectural or structural sizing.

## Water feature arithmetic — not an AWH yield estimate

Source concept: KitvisetLabs [AWH night/day, condenser and continuous display](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/docs/ATMOSPHERIC_WATER_HARVESTING.md) and [Project requirements](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/docs/PROJECT_CONCEPT_AND_REQUIREMENTS.md). Proposed nighttime adsorption + daytime solar regeneration + condenser globe with heat rejection could collect water into buffer; visible continuous display may recirculate stored water. **Do not equate circulating liters with new water.** Water quality, actual measurement and source authorization are unresolved; no 1,000 L/day production assumption.

For a synthetic daily control volume, gross circulation = flow (L/min) × minutes/day. Fresh makeup requirement = evaporation + leakage + bleed/discharge + planned net storage increase (all L/day). Supply = usable AWH *after* collection/treatment losses + other allowed supply. Shortfall = max(0, makeup - supply); surplus = max(0, supply - makeup). This simplified arithmetic excludes unmeasured inputs or losses and is not a hydraulic, structural, water-quality or energy design; measure all actual flows before using in sizing. All quantities below are invented arithmetic fixtures, not project values.

| Fixture | Gross circulation L/day | Makeup demand L/day | Synthetic supply L/day | Shortfall | Surplus |
|---|---:|---:|---:|---:|---:|
| SYN-01 (10 L/min × 480 min, losses 100+20+15, no added reserve) | 4,800 | 135 | 50 | 85 | 0 |
| SYN-02 (5 L/min × 720 min, losses 80+10+10, 20 reserve increase) | 3,600 | 120 | 150 | 0 | 30 |

These demonstrate why a visible water feature can have a large gross circulation without matching fresh production, while makeup and quality/supply still need testing. No measurement, prediction or water production result is claimed. MAR needs actual hydrogeology; biomass and energy need their own controls and evidence.

## All eight research lanes: evidence and next action

The [machine-readable lane handoff](construction_sheet.json) uses KitvisetLabs [Master Research Plan](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/MASTER_RESEARCH_PLAN.md) and [status](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/RESEARCH_STATUS.md). KC01 canon/peace purpose; KC02 design; KC03 construction; KC04 operations; KC05 AWH/MAR/Pangola biorefinery; KC06 experiments; KC07 economy/environment/city; KC08 integration. Work each lane in parallel where possible, with architecture and construction methods/BOM/cost as primary work, physical/survey/operations only according to evidence, review, safety and permit gates. Do not replace P007 with engineering or treat engineering as secondary to philosophy alone.

## Reproduce and next work

Original project research code uses Python standard library (tested 3.12.16), no external code copied. From repository root:
```sh
python scripts/validate_construction_prefeasibility.py
python -m unittest discover -s scripts -p 'test_construction_prefeasibility.py' -v
```

Pre-commit in-memory validation with exact sheet and M2 file: **10/10 regression cases passed (including CSV/JSON consistency)**, canonical 5, construction 22 null, all 8 lanes, 14/14 M2 null, arithmetic checked, source attribution and site conflation/false actual values rejected. CI runs these same files. Future measured M2 data require versioning/reviewing this snapshot, not silently retaining obsolete nulls. This is a structural check and synthetic arithmetic only.

**KC-CF-R02 / OPEN:** obtain owner-confirmed use/size/shape design brief and a public-appropriate site scope; version the requirements and concept drawings; then field/official baseline, structural/water/power environmental design bases, reviewed drawings/methods/BOM/quantity and cost estimates, safety/access/permits and qualified review, bench/field validation, detailed design and commissioning in M1–M8 order. No real construction or procurement authorized by this document. Keep per-source creator/version/date/rights, evidence type, uncertainty, gate acceptance, negative results and next task in a scoped PR.

## KC-CF-R02 — Requirements-to-evidence and cost package trace

The [canonical KC-REQ-001–010 register](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/docs/PROJECT_CONCEPT_AND_REQUIREMENTS.md) and [master plan](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/MASTER_RESEARCH_PLAN.md) (KitvisetLabs, pinned commit 37e538e; Apache-2.0 authorized originals only, third-party terms separate; accessed 2026-12-29) are mapped to all 22 C-inputs and eight research lanes. The first five owner requirements are preserved, five engineering/research requirements added to trace, not changed in canon. Six construction cost packages are scaffolded with quantity, unit and THB unit-rate fields all unknown/null. No price estimates, structural sizes or BOQ inferred. P-007 as purpose and community review remains mandatory; exact parcel remains unconfirmed and 14 M2 indicators remain null. The validator checks completeness and demonstrates one unrelated synthetic subtotal (3×20 + 2×15 = 90 THB), not a price or construction estimate. Run `python scripts/validate_requirement_cost_trace.py` and `python -m unittest discover -s scripts -p 'test_requirement_cost_trace.py' -v`. Next: owner-confirmed dimensions/use and actual parcel boundaries; competent survey, site data, reviewed concept and alternatives before construction methodology, material takeoff, quotes and M6 approval. No capital commitment, procurement or build authorized.

## KC-CF-R03 — Evidence acquisition handoff (not outreach)

The [construction input sheet at 61f64d9](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/61f64d9951d824e055c4ec2f4e65a7dd9319155c/02-Design-and-Architecture/pre_feasibility/construction_sheet.json), [M2 indicator dictionary at 37e538e](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/37e538e49c98311352248033b781d75cb5cc104b/datasets/m2-site-baseline/indicator_dictionary.json) and master plan (KitvisetLabs, Apache-2.0 authorized originals only, external rights separate; accessed 2026-12-29) ground [22 evidence requests](evidence_request_plan.json). Each identifies proposed professional/owner role, deliverable, earliest screening milestone and all 14 associated baseline indicator links (via the dictionary's source-specific citations). Roles are unassigned; zero requests issued externally, zero receipts, no permits or public-data disclosure approved. Actual parcels and coordinates are sensitive; use restricted review and publish only authorized geographic scope. Owner can start with C06/C07 functional brief, then C01–C05 site scope, field evidence and relevant clearances; preserve Na Phu / Maha Sarakham versus Na Pho / Buri Ram distinction. Cost packages await reviewed drawings/quotes and formal M6 permits; parallel KC01–08 research continues. Peace purpose remains an independent community governance review, never assumed evidence of an effect. Validate via `python scripts/validate_evidence_request_plan.py` and `python -m unittest discover -s scripts -p 'test_evidence_request_plan.py' -v`. Next: approved owner brief and private study scope, source version/rights, uncertainty and independent qualified review before actual data entry; no contact, procurement, construction or survey authorized by template.
