#!/usr/bin/env python3
"""Validate KC-RD-001 JSONL records using only the Python standard library."""
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datasets" / "records.jsonl"
REQUIRED = {
    "record_id", "dataset_id", "version", "title", "language", "workstream",
    "record_type", "epistemic_status", "statement", "attribution",
    "source_refs", "limitations", "tags", "updated_at",
}
STATUSES = {
    "owner_confirmed", "belief_framework", "hypothesis_unverified",
    "proposal", "literature_summary", "research_policy", "unknown",
    "empirically_observed", "independently_verified", "retracted",
    "owner_directed_research_principle",  # Declared in datasets/dataset.schema.json; not empirical evidence.
}
ERRORS = []
SEEN = set()
COUNT = 0

def fail(line, message):
    ERRORS.append(f"line {line}: {message}")

for line_no, raw in enumerate(DATA.read_text(encoding="utf-8").splitlines(), 1):
    if not raw.strip():
        fail(line_no, "blank lines are not allowed in JSONL")
        continue
    try:
        item = json.loads(raw)
    except json.JSONDecodeError as exc:
        fail(line_no, f"invalid JSON: {exc}")
        continue
    COUNT += 1
    if not isinstance(item, dict):
        fail(line_no, "record must be a JSON object")
        continue
    missing = REQUIRED - item.keys()
    if missing:
        fail(line_no, "missing required fields: " + ", ".join(sorted(missing)))
    rid = item.get("record_id")
    if not isinstance(rid, str) or not re.fullmatch(r"KC-[A-Z0-9-]+", rid):
        fail(line_no, "record_id must match KC-[A-Z0-9-]+")
    elif rid in SEEN:
        fail(line_no, f"duplicate record_id: {rid}")
    else:
        SEEN.add(rid)
    if item.get("dataset_id") != "KC-RD-001":
        fail(line_no, "dataset_id must be KC-RD-001")
    if item.get("epistemic_status") not in STATUSES:
        fail(line_no, f"unknown epistemic_status: {item.get('epistemic_status')}")
    for key in ("language", "workstream", "source_refs", "limitations", "tags"):
        if key in item and (not isinstance(item[key], list) or not all(isinstance(v, str) for v in item[key])):
            fail(line_no, f"{key} must be an array of strings")
    if "updated_at" in item:
        try:
            date.fromisoformat(item["updated_at"])
        except (TypeError, ValueError):
            fail(line_no, "updated_at must be an ISO 8601 date (YYYY-MM-DD)")
    for key in ("title", "statement", "attribution", "version"):
        if key in item and (not isinstance(item[key], str) or not item[key].strip()):
            fail(line_no, f"{key} must be a non-empty string")

if ERRORS:
    print(f"FAILED: {len(ERRORS)} issue(s), {COUNT} parsed record(s)")
    print("\n".join(ERRORS))
    sys.exit(1)

print(f"OK: {COUNT} records; unique IDs; required fields and controlled statuses valid.")
