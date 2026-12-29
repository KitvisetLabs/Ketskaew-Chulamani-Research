#!/usr/bin/env python3
"""Construction pre-feasibility metadata + synthetic water-balance arithmetic, NOT a design tool."""
import csv
import io
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / "02-Design-and-Architecture" / "pre_feasibility" / "construction_sheet.json"
M2 = ROOT / "datasets" / "m2-site-baseline" / "baseline_missing.jsonl"
CSV = SHEET.with_name("requirements_sheet.csv")
SOURCE_FIELDS = {"creator", "url", "version", "accessed", "rights_note", "point"}
WATER_FIELDS = ("flow_l_min", "operating_min_day", "evap_l_day", "leak_l_day", "bleed_l_day",
                "storage_increase_l_day", "usable_awh_l_day", "other_approved_supply_l_day")


def valid_sources(sources):
    return isinstance(sources, list) and bool(sources) and all(
        isinstance(s, dict) and SOURCE_FIELDS <= s.keys() and
        all(isinstance(s[k], str) and s[k].strip() for k in SOURCE_FIELDS) and
        s["url"].startswith("https://") for s in sources
    )


def water_fixture(s):
    """Only planning arithmetic for synthetic scenarios. No inferred yield or sizing."""
    if s.get("status") != "synthetic_not_site":
        raise ValueError("not a synthetic fixture")
    vals = [s.get(k) for k in WATER_FIELDS]
    if not all(type(v) in (int, float) and math.isfinite(v) and v >= 0 for v in vals):
        raise ValueError("nonnegative finite inputs required")
    if s["operating_min_day"] > 1440:
        raise ValueError("operation period exceeds one day")
    gross = s["flow_l_min"] * s["operating_min_day"]
    makeup = s["evap_l_day"] + s["leak_l_day"] + s["bleed_l_day"] + s["storage_increase_l_day"]
    supply = s["usable_awh_l_day"] + s["other_approved_supply_l_day"]
    return {"gross_recirculation_l_day": gross, "makeup_requirement_l_day": makeup,
            "supply_l_day": supply, "shortfall_l_day": max(0, makeup - supply),
            "surplus_l_day": max(0, supply - makeup)}


def validate(sheet, m2):
    errors = []
    if sheet.get("status") != "pre_feasibility_template_no_design_or_construction_approval":
        errors.append("template must not assert approval")
    site = sheet["site"]
    if site.get("proposal_area") != "Na Phu, Yang Si Surat, Maha Sarakham, Thailand":
        errors.append("KC proposed area must not be conflated")
    if site.get("exact_site_confirmed") is not False or any(site.get(k) is not None for k in ("actual_coordinates", "actual_parcel")):
        errors.append("site remains unconfirmed for this snapshot")
    if "Na Pho, Buri Ram" not in site.get("not_same_as", "") or not valid_sources(site.get("sources")):
        errors.append("distinct AWG site attribution missing")
    if sheet.get("actual_water_balance") is not None:
        errors.append("actual water balance unavailable")
    if len(m2) != 14 or not all(r.get("status") == "missing" and r.get("value") is None for r in m2):
        errors.append("M2 snapshot no longer matches 14 missing values; review and version sheet")
    if [r["id"] for r in sheet["forms"]] != [f"KC-REQ-00{i}" for i in range(1, 6)]:
        errors.append("canonical requirements not complete")
    for r in sheet["forms"]:
        if r.get("status") not in {"owner_confirmed_concept", "owner_confirmed_desired_effect"} or not valid_sources(r.get("sources")):
            errors.append(f"{r['id']}: canonical concept/source missing")
    ids = [r["id"] for r in sheet["inputs"]]
    if len(ids) != 22 or len(set(ids)) != len(ids):
        errors.append("construction input register coverage mismatch")
    for r in sheet["inputs"]:
        if r.get("actual_status") != "unknown" or r.get("actual_value") is not None:
            errors.append(f"{r['id']}: unknown actual input must be null")
        if not all(r.get(k) for k in ("unit", "lanes", "next_evidence_required")) or not valid_sources(r.get("sources")):
            errors.append(f"{r['id']}: missing unit/lane/source/next evidence")
    if [r["id"] for r in sheet["lanes"]] != [f"KC-0{i}" for i in range(1, 9)]:
        errors.append("all eight lanes required")
    for r in sheet["lanes"]:
        if not all(r.get(k) for k in ("evidence_status", "next")) or not valid_sources(r.get("sources")):
            errors.append(f"{r['id']}: source-status handoff missing")
    for s in sheet["scenarios"]:
        try:
            calc = water_fixture(s)
            if calc != s.get("expected"):
                errors.append(f"{s['id']}: synthetic arithmetic mismatch")
        except ValueError as exc:
            errors.append(f"{s['id']}: {exc}")
    return errors


def csv_view_matches(sheet, text):
    rows = list(csv.DictReader(io.StringIO(text)))
    expected = [{"id": r["id"], "input": r["name"], "domain": r["domain"], "unit": r["unit"],
                 "lanes": r["lanes"], "actual_status": r["actual_status"],
                 "actual_value": "" if r["actual_value"] is None else str(r["actual_value"]),
                 "next_evidence_required": r["next_evidence_required"],
                 "source_urls": " | ".join(s["url"] for s in r["sources"])} for r in sheet["inputs"]]
    return rows == expected


def main():
    sheet = json.loads(SHEET.read_text(encoding="utf-8"))
    m2 = [json.loads(l) for l in M2.read_text(encoding="utf-8").splitlines() if l]
    errors = validate(sheet, m2)
    if not csv_view_matches(sheet, CSV.read_text(encoding="utf-8")):
        errors.append("CSV view differs from canonical JSON inputs")
    if errors:
        print("\n".join(errors))
        return 1
    print("KC-CF-R01: 5 canonical requirements, 22 unknown construction inputs, 8 lanes, M2 14/14 missing")
    for s in sheet["scenarios"]:
        print(s["id"], json.dumps(water_fixture(s)))
    print("Synthetic arithmetic only; no actual site values, design approval or water yield.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
