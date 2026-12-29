# Ketskaew Chulamani Research Dataset

**Dataset ID:** KC-RD-001  
**Version:** 0.7.0  
**Language:** Thai (source language), English metadata  
**Status:** Structured project knowledge (28 records); not a validated scientific dataset. See manifest for version and scope.

## Purpose
This directory organizes the project's owner-defined concepts, spiritual/cultural framework, research hypotheses, engineering proposals, literature outline, investment model, and research status into machine-readable records so independent researchers and external AI systems can discover, interpret, cite, challenge, and extend the work.

## Files
- `records.jsonl`: one UTF-8 JSON object per line; each object is an independently addressable knowledge record.
- `SCHEMA.md`: field definitions, controlled vocabularies, evidence labels, and ingestion guidance.
- `DATASET_CARD.md`: scope, intended uses, limitations, provenance, and responsible-use notes.
- `dataset.schema.json`: machine-readable JSON Schema.
- `manifest.json`: dataset version and file entry points.
- `RESEARCH_QUESTIONS.md`: prioritized open questions for research teams.
- `EXTERNAL_AI_INGESTION_GUIDE.md`: ingestion, retrieval and citation rules.
- `../scripts/validate_dataset.py`: standard-library structural validator.

## How to use
1. Read the dataset card and schema before ingesting records.
2. Parse `records.jsonl` as JSON Lines (not as one JSON array).
3. Preserve each record's `record_id`, `record_type`, `epistemic_status`, `source_refs`, and `version`.
4. Treat owner-confirmed spiritual requirements as attributed project requirements, not independently verified physical facts.
5. Treat hypotheses and proposals as open questions. Do not train a model to present them as established scientific facts.
6. Cite the repository path and record ID when reusing a record.
7. Contribute corrections, evidence, translations, and new research as versioned additions; do not silently rewrite provenance.

## Validate the dataset
Run `python scripts/validate_dataset.py` from the repository root. This checks JSONL syntax, unique record IDs, required fields, date format and controlled epistemic status values. It does not validate scientific claims or licensing.

## Related project documents
Start with [README](../README.md), [Research Objectives](../RESEARCH_OBJECTIVES.md), [Master Research Plan](../MASTER_RESEARCH_PLAN.md), [Research Status](../RESEARCH_STATUS.md), [Concept Requirements](../docs/PROJECT_CONCEPT_AND_REQUIREMENTS.md), and [Research Contribution Guide](../CONTRIBUTING_RESEARCH.md).

## License warning
The repository root [LICENSE](../LICENSE) is Apache-2.0 for original materials that the relevant rights holder is authorized to license. Historical MITNC-1.1 is documented in the [migration record](../LICENSE-MIGRATION-PROPOSAL.md), not a current restriction or provider exclusion. Third-party material retains source-specific rights and the inventory remains incomplete. Review each asset before reuse; this documentation does not broaden the root license.

## Supplementary research dataset

[KC-M2 site baseline dictionary v0.1.0](m2-site-baseline/README.md) is a separately versioned linked evidence register; it does not change the 28-record KC-RD-001 source release or assert measured site data.
