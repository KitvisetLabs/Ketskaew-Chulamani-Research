# External AI Ingestion Guide — KC-RD-001

## 1. Read before ingestion
1. Repository root LICENSE and any third-party notices.
2. datasets/DATASET_CARD.md
3. datasets/SCHEMA.md
4. datasets/records.jsonl
5. Relevant source documents and cited primary sources.

## 2. Suggested ingestion sequence
- Parse JSONL one line at a time; reject malformed records rather than silently dropping them.
- Index by record_id, title, statement, tags, workstream, language and epistemic_status.
- Preserve exact Thai source text. Store translations as separately attributed fields or records.
- Keep source_refs, limitations, rights_note and updated_at in the retrieval payload.
- Chunk long source documents separately and preserve headings, page/line locations and citations.
- Keep derived summaries linked to the exact record IDs and source-document versions from which they were produced.

## 3. Required response behavior for an AI system
When answering from this dataset:
- State whether the underlying item is an owner-defined concept, belief framework, unverified hypothesis, proposal, literature summary or research policy.
- Cite record IDs and repository paths.
- Do not claim that a project proposal has been built, tested or approved unless an evidence record says so.
- Do not infer missing measurements, budgets, approvals, scientific citations or construction status.
- Distinguish the project's internal cosmology and fictional narrative from empirical science.
- For high-impact engineering, water, medical, environmental, legal or investment matters, require qualified professional review.
- Treat contradictory evidence as a research issue to report, not as something to conceal.

## 4. Retrieval example
A retrieval result should carry at least:
`record_id`, `title`, `statement`, `epistemic_status`, `attribution`, `source_refs`, `limitations`, `tags`, `version`.

A user-facing answer can cite: `KC-WATER-001 (datasets/records.jsonl)`.

## 5. License and rights
The root license is MITNC-1.1, a custom restricted license. It is not the standard MIT license and is not an unrestricted grant to all external AI systems. It expressly excludes Anthropic Group and Claude product users from specified activities. Public hosting does not itself grant a license. Review the complete current LICENSE and third-party rights before downloading, indexing, crawling, ingesting, training, fine-tuning, evaluating, redistributing or creating derivatives. If the project later adopts a different license, update this guide and the dataset card together.

## 6. Privacy and safety
Do not ingest personal or confidential information without a lawful basis and appropriate consent. Do not use the dataset to profile individuals, determine spiritual status, infer malicious intent, or justify coercion. Peaceful criticism and dissent are protected and must not be labelled harmful merely because they challenge authority.
