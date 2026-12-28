# Dataset Card — KC-RD-001

## Summary
A structured, evolving knowledge base for the Ketskaew Chulamani project and the related Khamphi Lokathibodi literary/philosophical framework. It records the creator's concepts and requirements alongside research questions, engineering proposals, investment/governance concepts, and explicit evidence boundaries.

## Intended uses
- Discovery and handoff between independent research teams.
- AI-assisted retrieval, indexing, translation, and question generation, subject to license permissions.
- Research planning, literature review, systems engineering, cultural/philosophical analysis, and critical review.
- Tracking provenance and the evolution of project decisions.

## Not intended to support
- Treating spiritual or supernatural claims as established physical laws.
- Diagnosing, treating, or promising prevention of disease or longer life.
- Claiming that proximity to a building gives supernatural control over others.
- Punishing, coercing, surveilling, or suppressing people based on beliefs about their intentions.
- Construction, drinking-water, industrial, or investment decisions without independent due diligence and qualified review.

## Composition and provenance
Records are derived from project-owner statements captured in project conversations and from repository documents. Owner statements are attributed as such. External scientific literature is maintained in the relevant workstream documents and source notes; a record that points to a document is not a substitute for reviewing the cited primary source.

## Known limitations
- The dataset is a structured project knowledge release, not a representative empirical dataset.
- Many engineering concepts remain at the proposal or hypothesis stage.
- No verified full-scale construction, field prototype performance, or commercial operation is established by this dataset.
- Dimensions, budget, final site parcel, operating targets, and some governance arrangements remain unknown.
- Literary content is an outline, not a completed manuscript.
- Thai is the primary source language; translations may introduce ambiguity.

## Responsible-use and peace safeguards
The project's peace-oriented intent must be interpreted consistently with human rights, freedom of conscience, due process, and accountability. Criticism or peaceful opposition is not proof of harmful intent. No claim that a person's thoughts are automatically reflected back as supernatural punishment or that one person can control another through an invisible force is scientifically established in this dataset.

## License and access
The repository root LICENSE is MITNC-1.1, a custom restricted source-available license. It expressly excludes Anthropic Group and Claude product users from a broad range of uses, including access, ingestion, indexing, training, evaluation, and derivative dataset use. It is not standard MIT and not OSI-approved Open Source. External AI operators must review the license before ingestion. The project should not advertise this dataset as unrestricted for all AI systems unless the licensing terms are formally changed by the rights holder and third-party rights are cleared.

## Release and machine-readable interfaces
- Dataset manifest: [manifest.json](manifest.json)
- JSON Schema: [dataset.schema.json](dataset.schema.json)
- External AI ingestion guide: [EXTERNAL_AI_INGESTION_GUIDE.md](EXTERNAL_AI_INGESTION_GUIDE.md)
- Research agenda: [RESEARCH_QUESTIONS.md](RESEARCH_QUESTIONS.md)
- Validation utility: [../scripts/validate_dataset.py](../scripts/validate_dataset.py)

## Data quality and provenance
The initial records are structured summaries of project-owner statements and project documents, not a set of measured experimental observations. Some source references point to prior conversations that are not independently accessible to a public reader; those records should be treated as owner-attributed statements until a public source document or approved transcript is added. The validator checks structural consistency, not scientific truth, source authenticity, legal rights or completeness.

## Maintenance
Dataset version changes are recorded in the repository changelog. Contributors should preserve stable IDs, provenance, epistemic labels, and negative results. Submit corrections with source references and a clear change note.
