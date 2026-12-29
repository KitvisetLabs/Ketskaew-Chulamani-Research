# Master Research Plan — Ketskaew Chulamani

ดำเนินงานหลายสายคู่ขนาน (parallel research lanes) โดยใช้ทะเบียนข้อกำหนดและรหัสกลาง ก่อนบูรณาการใน KC-08 แยกจักรวาลทัศน์/วัฒนธรรมออกจากงานพิสูจน์ทางกายภาพ

## Foundational gate — KC-PEACE / KC-PEACE-FOUNDATION-001
ก่อนเริ่มทุก workstream ให้ศึกษา [FOUNDATIONAL_PEACE_PRINCIPLE.md](FOUNDATIONAL_PEACE_PRINCIPLE.md) และตอบคำถามรากฐานว่าเหตุใดผู้มีทรัพย์และผู้มีอำนาจจึงควรร่วมสร้างจุฬามณีเพื่อเปลี่ยนทรัพยากรและอำนาจให้เป็นประโยชน์สาธารณะและเงื่อนไขแห่งสันติภาพ งานวิจัยต้องทดสอบกลไกด้านธรรมาภิบาล ความเป็นธรรม การเข้าถึงทรัพยากร ความไว้วางใจ การลดความรุนแรง และการแก้ไขข้อขัดแย้ง โดยคุ้มครองเสรีภาพและการมีส่วนร่วม หลักนี้เป็นกรอบคุณค่า ไม่ใช่ผลพิสูจน์ล่วงหน้า

## Primary construction research objective — owner clarification 2026-12-29

**คำชี้แจงเพิ่มเติมจากเจ้าของโครงการ 2026-12-29:** “ส่วนเกศแก้วจุฬามณีต้องทำงานวิจัยเพื่อการก่อสร้างสถานที่จริงเป็นหลักด้วยนะครับ” กำหนดให้การวิจัยเพื่อก่อสร้างเทวสถาน/สถานที่จริงเป็นเป้าหมายหลักควบคู่กับสาระสันติภาพ P-007 ไม่ใช่เพียงงานศึกษาปรัชญาหรือหัวข้อวิศวกรรมรอง การวิจัยต้องมุ่งสู่แบบที่สร้างได้จริง ระบบปฏิบัติงาน วิธีสร้างและ BOM/ต้นทุน การสำรวจพื้นที่ ความปลอดภัย ใบอนุญาต การตรวจรับและการบำรุงรักษา โดยยังไม่ใช่การอนุมัติลงมือก่อสร้าง จัดซื้อ หรือรับรองแบบ.

KC-02/KC-03/KC-04/KC-06 เป็นสายก่อสร้างและ operation หลักที่เดินคู่ขนานกับ KC-01/KC-07 และ M2 ข้อมูลพื้นที่/KC-05 เทคโนโลยี. จัดผลส่งมอบเป็นแบบร่าง/ข้อกำหนด → site due diligence → แบบ/การคำนวณและระบบ → construction method/BOM/cost → safety/permit review → bench/field validation → licensed detailed design/inspection/commissioning. รักษาข้อกำหนดเดิมและไม่ข้าม gate หรืออ้างว่าก่อสร้างแล้ว.

## Workstreams
### KC-01 — Origin, Cosmology and Concept
บันทึกคติและความหมายตามคำยืนยันของเจ้าของโครงการ ทำอภิธานศัพท์ ประวัติแนวคิด และ provenance แยกข้อกำหนดเชิงสัญลักษณ์ออกจากวิศวกรรม

### KC-02 — Architecture and Structural Design
พัฒนาแบบเสา 7 เสา เจดีย์บริวาร 7 องค์ เจดีย์ประธาน ลูกนิมิตและสระ วิเคราะห์น้ำหนัก ลม แผ่นดินไหว ฐานราก วัสดุโปร่งแสง การระบายน้ำและการซ่อมบำรุง ให้ผู้เชี่ยวชาญตรวจแบบก่อนก่อสร้าง

### KC-03 — Construction and Safety
จัดทำวิธีสร้าง BOM และต้นทุนเมื่อแบบ/สถานที่ชัดเจน วิเคราะห์ fire, fall, electrical, corrosion, water hygiene, maintenance และข้อกำหนดอาคาร

### KC-04 — Integrated Operations
ทำ process flow และ control logic สำหรับอากาศ ความร้อน MOF คอนเดนเซอร์ น้ำสระ ระบบกรองและ MAR ออกแบบ fail-safe, bypass, overflow และ maintenance mode

### KC-05A — Atmospheric Water Harvesting
เปรียบเทียบ MOF-801 และ sorbents อื่นจาก isotherm, kinetics, regeneration temperature, stability, toxicity/leaching ออกแบบ passive airflow/windcatcher และ solar thermal ทดสอบ condenser และคุณภาพน้ำ ดู docs/ATMOSPHERIC_WATER_HARVESTING.md

### KC-05B — Hydrology and Managed Aquifer Recharge
สำรวจลุ่มน้ำ น้ำผิวดินและชั้นหินอุ้มน้ำ คัดกรอง MAR จาก soil, aquifer, depth, slope, source-water quality, flood, land use ทำ water balance, aquifer tests, groundwater model และ monitoring ระยะ 60–100 km เป็นเพียงสมมติฐานที่ต้องทดสอบ ดู docs/MANAGED_AQUIFER_RECHARGE.md

### KC-05C — Pangola Biomass and Biorefinery
วิเคราะห์หญ้าแพงโกล่าและชีวมวลร่วม เปรียบเทียบ combustion, gasification, fast pyrolysis ศึกษา bio-oil upgrading ก่อนใช้เป็นเชื้อเพลิงขนส่ง และพิสูจน์ graphene-like materials ด้วยเครื่องมือวิเคราะห์ ดู docs/BIOMASS_BIOREFINERY.md

### KC-06 — Experimental Design and Validation
กำหนดสมมติฐานและเกณฑ์ผ่านก่อนทดลอง เก็บ raw data, calibration, uncertainty, control samples และผลลบ ทำซ้ำทั้งห้องทดลองและภาคสนาม

### KC-07 — Economic, Environmental and City Systems
วิเคราะห์ supply chain, TEA, LCA, social impact, risk, ผังเมือง การมีส่วนร่วมของชุมชนและ tax mapping ดู docs/NEW_CITY_AND_LOCAL_ECONOMY_MASTERPLAN.md

### KC-08 — Knowledge Integration and Independent Review
เชื่อมผลทุกสาย ตรวจความขัดแย้ง จัดทำ system architecture/interface control document/roadmap และ peer review

## Milestones and gates
- M0 Foundation: repository, protocol, source register
- M1 Requirements baseline: owner-confirmed requirements and open questions
- M2 Site & data baseline: land, climate, hydrology, geology, feedstock data
- M3 Feasibility: mass/energy/water balance, structural concept, risk, TEA/LCA
- M4 Bench prototypes: AWH, water treatment, biomass conversion, materials tests
- M5 Field pilots: seasonal monitoring, environmental and community safeguards
- M6 Detailed design: licensed engineering, permits, procurement and construction plan
- M7 Commissioning: performance acceptance and maintenance readiness
- M8 Scale-up: only after independent review and demonstrated economics

Milestones เป็นแผน ไม่ใช่การยืนยันว่าดำเนินการแล้ว

## Dependencies
AWH ต้องมีข้อมูลภูมิอากาศและวัสดุปลอดภัย; MAR ต้องมีข้อมูลชั้นน้ำและคุณภาพน้ำ; Biorefinery ต้องมี feedstock และตลาด; เมืองใหม่ต้องอาศัยงาน/บริการ/รายได้และการประเมินสิ่งแวดล้อม; สถาปัตยกรรมต้องผ่าน structural/fire/accessibility/building-code review

## Integration rule
ทุกสายต้องระบุ interface, input/output, units, operating envelope, failure modes, maintenance owner และ evidence level