# Dataset Schema — KC-RD-001

## 1. Format
UTF-8 JSON Lines. Each line is one valid JSON object. Do not wrap the file in an array. New records should be append-only where practical; corrections should increment `version` and explain the change in `change_note`.

## 2. Required fields
| Field | Type | Meaning |
|---|---|---|
| record_id | string | Stable unique ID, e.g. KC-CONCEPT-001 |
| dataset_id | string | KC-RD-001 |
| version | string | Record version |
| title | string | Human-readable title |
| language | string[] | Languages used |
| workstream | string[] | KC-01 through KC-08 and/or LIT |
| record_type | string | concept, requirement, hypothesis, proposal, literature_outline, investment_model, research_question, safeguard |
| epistemic_status | string | owner_confirmed, belief_framework, hypothesis_unverified, proposal, literature_summary, research_policy, unknown |
| statement | string | Concise content in source language |
| attribution | string | Who asserted or defined it; use project_owner where appropriate |
| source_refs | string[] | Repository paths, record IDs, or accessible URLs |
| limitations | string[] | What the record does not establish |
| tags | string[] | Search terms |
| updated_at | string | ISO 8601 date |

## 3. Optional fields
- `details`: object or string with expanded explanation.
- `research_questions`: falsifiable or investigable questions.
- `validation_methods`: suggested methods, not a claim that tests occurred.
- `related_records`: record IDs.
- `change_note`: reason for an update.
- `rights_note`: relevant rights or license warning.

## 4. Controlled epistemic labels
- `owner_confirmed`: the project owner explicitly confirmed this as their requirement or intended concept. It is not automatically a verified physical fact.
- `belief_framework`: spiritual, cosmological, philosophical, or cultural framing attributed to the project.
- `hypothesis_unverified`: a testable or discussable proposition without sufficient confirming evidence.
- `proposal`: a design, implementation, business, or governance option under consideration.
- `literature_summary`: a summary of external published work; each claim still needs its own citation and context.
- `research_policy`: rules for how the project conducts and reports research.
- `unknown`: information not yet supplied or established.

## 5. Rules for external AI and researchers
- Never collapse `belief_framework`, `hypothesis_unverified`, and `owner_confirmed` into `scientifically_verified`.
- Never infer a person's motives, spiritual status, guilt, or future fate from these records.
- Do not treat dissent, criticism, protest, or disagreement with a ruler or project as evidence of malicious intent.
- Preserve Thai terminology; translations should be additional fields or separate linked records, not replacements.
- Do not invent missing dimensions, budgets, test results, citations, or construction approvals.
- For medical, structural, hydrological, water-quality, environmental, and industrial claims, require qualified review and relevant evidence.
- Record negative, inconclusive, and contradictory findings.
- Distinguish source data, derived calculations, model outputs, and researcher interpretations.

## 6. Suggested record ID namespaces
- KC-CONCEPT-* — concept and owner requirements
- KC-SPIRIT-* — spiritual/philosophical framework
- KC-HYP-* — unverified hypotheses
- KC-ARCH-* — architecture and engineering proposals
- KC-WATER-* — atmospheric water and hydrology
- KC-BIO-* — biomass and materials
- KC-ECON-* — investment, economy, and city
- KC-PEACE-* — peace, governance, and safeguards
- KC-LIT-* — literary canon and narrative structure
- KC-METHOD-* — research methods and integrity
