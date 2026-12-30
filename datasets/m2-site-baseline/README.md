# KC-M2-R01 — Site-baseline indicator dictionary (2026-12-29)

> **อัปเดตเจตนารมณ์เจ้าของโครงการ (30 ธันวาคม 2026):** เจ้าของโครงการ Kanutsanan Pongpanna กำหนด/วิกัป **สวนสาระธรรมวาสนาบารมี** เป็นสถานที่แห่งแรกบนโลกมนุษย์ที่ตั้งใจให้ก่อสร้างเกศแก้วจุฬามณีจริง: [ลิงก์แผนที่ที่เจ้าของระบุ](https://maps.app.goo.gl/uof8z2L8Yu5VcW9c8) โดยสันติภาพของโลกยังคงเป็นเป้าหมายสูงสุด (P-007) และการก่อสร้างจริงเป็นงานวิจัยที่จำเป็นเพื่อรองรับวิสัยทัศน์นั้น การวิกัปและความหมายทางจิตวิญญาณเป็นข้อเสนอของเจ้าของ มิใช่หลักฐานเชิงประจักษ์ของกลไกเหนือธรรมชาติหรือผลด้านสันติภาพ; ตรวจสอบการเปิดลิงก์แล้ว วันที่ 30 ธันวาคม 2026 Google Maps แสดงชื่อสถานที่ สวนสาระธรรมวาสนาบารมี ศรัทธาสตาร์ทอัพ (เทวสถานพระศรีอริยเมตไตรย) ตำบลบ้านดู่ อำเภอนาโพธิ์ จังหวัดบุรีรัมย์ 31230; เป็นป้ายชื่อ/ที่ตั้งตามแผนที่; **หมุดสถานที่สาธารณะ Google Maps (WGS84): ละติจูด 15.6882795° N, ลองจิจูด 102.9898702° E** ([เปิดพิกัด](https://www.google.com/maps?q=15.6882795,102.9898702), Plus Code MXQQ+8W บ้านดู่ นาโพธิ์ บุรีรัมย์) ตรวจสอบ 30 ธันวาคม 2026 จากข้อมูลสถานที่ที่ตรงกับ place ID เดิม ไม่ใช่พิกัดสำรวจภาคสนามหรือแนวเขตแปลง ขอบเขตแปลง สิทธิในที่ดิน ผลสำรวจ การอนุญาตก่อสร้างหรือการรับรองแบบยังไม่ยืนยัน ข้อมูล M2 ทั้ง 14 ตัวชี้วัดยังเป็น null. [ทะเบียนสถานที่และขั้นตอนส่งต่องาน](OWNER_DESIGNATED_FIRST_SITE_2026-12-30.md)
> บริบท Na Phu / Yang Si Surat / Maha Sarakham ในเนื้อหาเดิมคงไว้เป็นประวัติแหล่งข้อมูล ไม่ใช่การยืนยันที่ตั้งแห่งแรกตามระเบียนใหม่. ไม่โอนข้อมูลจากพื้นที่เดิมหรือ AWG ไปยังสวนสาระธรรมวาสนาบารมีโดยอัตโนมัติ.


**Research result / ผลงานวิจัย:** Created a versioned machine-readable evidence dictionary and explicit missing-data register for the proposed Na Phu / Yang Si Surat study area. **M2 remains incomplete**: no site measurements, confirmed parcel, engineering design, water-quality certification, human survey or causal peace outcome was obtained. This package is original project research metadata, not a copy of outside datasets.

## Baseline evidence gap

The project input is KC-RD-001 v0.7.0, 28 conceptual records, at Git commit `2050bee551848ed23525765bb7e79af42fed1ba1`; see [manifest](../manifest.json) and [records](../records.jsonl). In particular, KC-WATER-001 and KC-WATER-002 propose water harvesting and recharge with no local validation; KC-ECON-002 proposes a location without a verified parcel; KC-BIO-001 and KC-ECON-004 identify biomass pathways without site supply measurements; KC-PEACE-FOUNDATION-001 and KC-PEACE-WHY-CHULAMANI-001 express ethical/project theses, not empirical causal results. Project creator: KitvisetLabs and attributed project owner; direct pinned paths appear in each dictionary entry. Project-owned portions use Apache-2.0, third-party materials retain their original rights.

| Research domain | Defined indicators | Available site/period values | Missing values |
|---|---:|---:|---:|
| Site | 2 | 0 | 2 |
| Climate | 4 | 0 | 4 |
| Hydrology | 3 | 0 | 3 |
| Public service | 2 | 0 | 2 |
| Governance | 2 | 0 | 2 |
| Resource | 1 | 0 | 1 |
| Total | 14 | 0 | 14 |

All 14 rows are explicitly null and marked missing; 24 field-level source references (including repeated references across fields) are catalogued. This is a count of the project's current missing site inputs, not a finding of zero real water availability, zero population, or zero public benefits.

## Point-of-use official source guidance

- Temperature, humidity, rainfall and solar fields: NASA Langley Research Center POWER Project, [Hourly API](https://power.larc.nasa.gov/docs/services/api/temporal/hourly/) and [parameter dictionary](https://power.larc.nasa.gov/parameters/), accessed 2026-12-29; service version pending a real retrieval. Follow [NASA POWER citation guide](https://power.larc.nasa.gov/docs/referencing/) with actual product/service version and date; no NASA data was downloaded or redistributed for this increment. NASA POWER gridded satellite/model products are context, not site measurements. Keep source grid, UTC/local time standard, original unit, missing codes and transformations. The [Thai Meteorological Department service page](https://tmd.go.th/service/tmdData), accessed 2026-12-29, identifies station-data availability and terms including possible charges for historical records. No paid request was made; record station, instrument interval and rights before using.
- Groundwater: Department of Groundwater Resources, Thailand, [DGR data catalog](https://www.dgr.go.th/th/th/public-service/329), accessed 2026-12-29; specific dataset/product version and rights pending. Well observation, depth datum, quality sample and hydrogeological model are separate inputs; electrical conductivity cannot certify potability or establish recharge.
- Drinking-water access: WHO and UNICEF, [UN SDG 6.1.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-06-01-01.pdf), revised 2024-09-27, accessed 2026-12-29; referenced methodology only. Define safe service, accessibility and availability criteria, plus sample denominator. Local proxy is not an official national SDG estimate.
- Public-service satisfaction and inclusive decision-making: UNDP Oslo Governance Centre / UN Statistics Division, [SDG 16.6.2 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-16-06-02.pdf) and [SDG 16.7.2 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-16-07-02.pdf), both revised 2023-03-31, accessed 2026-12-29. Use these for concept definitions only: actual survey methods and population scope must be approved and clearly distinguished before comparing with official indicators. No questionnaires, data or external source code were copied. External document/data rights are not changed by linking; verify exact terms before redistribution.
- Water demand and feedstock quantities: project [Master Research Plan](../../MASTER_RESEARCH_PLAN.md) and [biomass research](../../docs/BIOMASS_BIOREFINERY.md), pinned in field records at input commit, original project materials Apache-2.0. Site-specific inventory, units, time period, competing uses and uncertainty still required.

## Files and reproduction

- [indicator_dictionary.json](indicator_dictionary.json): 14 bilingual field definitions, normalized units, expected granularity, plausible validation ranges, project record IDs, source candidate creator/direct URL/version-date/rights and interpretation limits.
- [baseline_missing.jsonl](baseline_missing.jsonl): one record per required field. Use missing/null with explanation rather than infer a numeric zero. When a source is actually obtained, record creator, product version, location/coverage, date/period, units, uncertainty and rights. Keep proposed scenarios separate from available observations; available does not imply independent scientific verification.
- [validator](../../scripts/validate_m2_site_baseline.py) and [regression tests](../../scripts/test_m2_site_baseline.py). Run from repository root:

```sh
python scripts/validate_dataset.py
python scripts/validate_m2_site_baseline.py
python -m unittest discover -s scripts -p 'test_m2_site_baseline.py' -v
```

Pre-commit Python 3.12.16 in-memory validation passed with 14 definitions/14 rows, all missing, and 7/7 regression tests passed (read-only sandbox supplied exact metadata in memory; project IDs derived from the pinned corpus). The parent corpus check initially exposed two stale-validator failures for existing schema-approved owner-directed research-principle labels; the validator was aligned to datasets/dataset.schema.json and all 28 parent records passed in memory without changing the dataset. The repository workflow runs the same validator/tests using committed files. Check actual commit CI. The tests check structure, coverage, declared units and missingness/provenance, not the scientific validity of source data or a complete licensing audit.

## Next handoff — KC-M2-R02 / OPEN

1. Confirm public-appropriate study extent and coordinates before obtaining gridded data; do not publish sensitive parcel/well details without authorization.
2. Obtain one bounded, historical, separately versioned public climate time series from NASA POWER once study scope is confirmed; inspect actual service version and response units, preserve query URL, retrieval time, source rights, original response checksum and data coverage. Compare with permissible TMD ground observations and record differences, not presumed equivalence. Do not order paid data without approval.
3. Populate only supported indicator rows; retain missing values for all others. Add station/grid distance and uncertainty; report negative and inconclusive results. Keep raw and transformed data separately.
4. Before any governance survey or physical trial: appropriate ethics/safety review, informed voluntary participation, aggregate privacy-safe reporting, small-cell suppression and explicit permission. Never use owner beliefs or metaphysical concepts as observed effects or infer individuals' motives.
5. Update the dictionary version and research status, include raw source and transformation metadata, validation result, limitations and next task in the commit. M3 feasibility remains dependent on adequate site, demand, hydrology and governance baselines.
