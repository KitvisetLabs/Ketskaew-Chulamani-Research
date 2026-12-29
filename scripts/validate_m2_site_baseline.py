#!/usr/bin/env python3
"""Structural, unit and provenance checks for KC-M2 baseline fields, not validation of effects."""
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "datasets" / "m2-site-baseline"
SOURCES = {"creator", "direct_url", "document_version_or_date", "accessed_at", "rights_note", "field_mapping"}
ROW_FIELDS = {"indicator_id", "status", "value", "unit", "evidence_kind", "data_source", "source_version",
              "observation_period", "spatial_scope", "uncertainty", "missing_reason"}
EVIDENCE = {"field_measurement", "official_record", "model_output", "survey_aggregate", "scenario"}
RANGES = {"[-90,90]": (-90, 90), "[-180,180]": (-180, 180), "[0,100]": (0, 100),
          "nonnegative": (0, math.inf), "finite": (-math.inf, math.inf)}


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def source_valid(source):
    return isinstance(source, dict) and SOURCES <= source.keys() and all(filled(source[k]) for k in SOURCES) and source["direct_url"].startswith("https://")


def assess(dictionary, rows, project_record_ids):
    errors = []
    definitions = {}
    for indicator in dictionary["indicators"]:
        key = indicator["indicator_id"]
        if key in definitions:
            errors.append(f"{key}: duplicate definition")
        definitions[key] = indicator
        if not all(filled(indicator.get(k)) for k in ("indicator_id", "label_en", "label_th", "domain", "unit", "expected_granularity", "interpretation_limit")):
            errors.append(f"{key}: blank field definition")
        if indicator.get("range") not in RANGES:
            errors.append(f"{key}: invalid range")
        refs = indicator.get("project_record_ids", [])
        if not refs or not set(refs) <= project_record_ids:
            errors.append(f"{key}: unknown project record ID")
        sources = indicator.get("source_candidates", [])
        if not sources or not all(source_valid(s) for s in sources):
            errors.append(f"{key}: incomplete candidate source attribution")
    seen = set()
    counts = {"missing": 0, "available": 0, "scenario": 0, "rejected": 0}
    for row in rows:
        if not isinstance(row, dict) or not ROW_FIELDS <= row.keys():
            errors.append("row missing fields")
            continue
        key, status = row["indicator_id"], row["status"]
        if key not in definitions or key in seen:
            errors.append(f"{key}: unknown or duplicate row")
            continue
        seen.add(key)
        if status not in counts:
            errors.append(f"{key}: invalid status")
            continue
        counts[status] += 1
        definition = definitions[key]
        if row["unit"] != definition["unit"]:
            errors.append(f"{key}: wrong normalized unit")
        value = row["value"]
        if status in {"missing", "rejected"}:
            if value is not None or not filled(row["missing_reason"]):
                errors.append(f"{key}: missing/rejected values must be null with reason")
            if status == "missing" and row["evidence_kind"] != "missing":
                errors.append(f"{key}: missing value must not claim evidence")
            continue
        if type(value) not in (int, float) or not math.isfinite(value):
            errors.append(f"{key}: available/scenario value must be finite numeric")
        elif definition["range"] in RANGES:
            low, high = RANGES[definition["range"]]
            if not low <= value <= high:
                errors.append(f"{key}: value out of declared range")
        if row["evidence_kind"] not in EVIDENCE or (status == "scenario") != (row["evidence_kind"] == "scenario"):
            errors.append(f"{key}: scenario must be separately identified")
        if not source_valid(row["data_source"]) or not all(filled(row[k]) for k in ("source_version", "observation_period", "spatial_scope", "uncertainty")):
            errors.append(f"{key}: missing value provenance, scope or uncertainty")
    if set(definitions) != seen:
        errors.append("indicator coverage mismatch")
    return errors, counts


def main():
    dictionary = json.loads((DIR / "indicator_dictionary.json").read_text(encoding="utf-8"))
    rows = [json.loads(line) for line in (DIR / "baseline_missing.jsonl").read_text(encoding="utf-8").splitlines() if line]
    project = [json.loads(line) for line in (ROOT / "datasets" / "records.jsonl").read_text(encoding="utf-8").splitlines() if line]
    errors, counts = assess(dictionary, rows, {x["record_id"] for x in project})
    if errors:
        print("\n".join(errors))
        return 1
    print(f"KC-M2 baseline structural check passed: {len(dictionary['indicators'])} indicator definitions, {len(rows)} rows; {counts}")
    print("This check validates metadata and missingness only; it does not establish a measured baseline or prove a project outcome.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
