# Ketskaew Chulamani Research Dataset

**Dataset ID:** KC-RD-001  
**Version:** 0.1.0  
**Language:** Thai (source language), English metadata  
**Status:** Initial structured knowledge release; not a validated scientific dataset.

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
The repository root [LICENSE](../LICENSE) is a custom restricted license (MITNC-1.1), not the standard MIT License and not an OSI-approved Open Source license. It contains an express exclusion affecting Anthropic/Claude entities and users. Public visibility does not grant every external AI system permission to ingest or use the material. Any external system must review the actual license and third-party rights before use. This dataset documentation does not override or broaden the root license.
