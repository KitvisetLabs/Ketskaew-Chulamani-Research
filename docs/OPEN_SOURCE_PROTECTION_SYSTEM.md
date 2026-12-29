# Open Source Protection System — Technical Blueprint

**Status:** implementation plan plus repository-level baseline checks. This document does not claim that every control below is already deployed.

## 1. Goals and boundaries
Protect authorship, provenance, license compliance, contributor safety, project integrity, and the ability to audit public development. Controls must be proportionate and based on verifiable actions, not beliefs, identity, employer, nationality, choice of AI tool, or criticism of open source.

This system cannot technically prevent every public clone or guarantee that a person will not read public source code. It can improve traceability, deter misrepresentation, detect certain policy violations, protect privileged infrastructure, and support lawful enforcement.

## 2. Threat model
| Threat | Evidence | Proportionate response |
|---|---|---|
| Copyright/license notice removal | Diff, release artifact, source comparison | Preserve evidence; request correction; legal review |
| False authorship or provenance claim | Commit history, signed statements, timestamps | Attribution correction and documented dispute |
| Unlicensed third-party dependency | Dependency inventory, upstream license | Block release pending review or replace dependency |
| Secret/key leakage | Secret-scanning alert | Revoke/rotate credentials; incident response |
| Malicious dependency or workflow change | PR diff, lockfile, workflow audit | Require review; pin dependencies; revert if confirmed |
| Unauthorized infrastructure/API use | Access logs and authorization records | Revoke only affected credentials/scopes; investigate |
| Harassment, retaliation, or contributor impersonation | Reports and platform evidence | Safety process, moderation, appeal |

## 3. Repository controls
Recommended baseline for each GitHub repository:
1. Protect the default branch; require pull requests and at least one independent review for sensitive changes.
2. Require status checks before merge; prohibit force-push and deletion of the default branch.
3. Add CODEOWNERS for LICENSE, security workflows, release configuration, dependency manifests, and provenance records.
4. Enable secret scanning and push protection where available; rotate exposed credentials immediately.
5. Enable Dependabot alerts and review dependency updates before merging.
6. Pin third-party GitHub Actions to full commit SHAs for production workflows; review upgrades.
7. Sign release tags and publish checksums for release artifacts where practical.
8. Generate an SBOM for distributable software and retain build/release provenance.
9. Preserve upstream notices and maintain THIRD_PARTY_NOTICES.md and PROVENANCE.yml.
10. Keep a public, documented correction and appeal path for attribution or license disputes.

These settings require repository-owner configuration in GitHub; adding this document alone does not switch them on.

## 4. Provenance and attribution
For every imported or vendored component, record component name, version, source URL, retrieval date, copyright and author notices, exact license identifier and license text/link, local modifications, and redistribution obligations.

For original project contributions, retain pull requests, commit history, contributor identity as voluntarily supplied, and applicable contribution terms. Never infer authorship from an AI detector.

## 5. Automated repository guard
The workflow in .github/workflows/open-source-records.yml runs deterministic local checks for core policy, current license, historical migration, and provenance records. Check the run for the specific commit before relying on its result. It is not a legal opinion, a complete license scanner, an AI-user detector, or proof of misconduct.

## 6. Incident workflow
1. Receive reports privately where personal or security-sensitive data is involved.
2. Preserve relevant public URLs, commit IDs, release hashes, timestamps, and exact license clauses.
3. Separate confirmed facts, allegations, and unknowns.
4. Check ownership and third-party rights before asserting infringement.
5. Notify affected parties when appropriate and allow a reasonable response.
6. Choose the narrowest effective remedy supported by the applicable rights and law.
7. Record the decision, rationale, evidence retention period, and appeal route.
8. Publish a redacted incident summary when doing so does not expose reporters, secrets, or private data.

## 7. Privacy and anti-abuse safeguards
Do not scrape private accounts, collect sensitive personal data, fingerprint users, infer beliefs, or monitor AI-tool usage to decide whether someone deserves access to publicly licensed code. Do not automatically deny access based on opinions. Infrastructure access may be controlled by explicit service terms, least-privilege permissions, rate limits, and abuse evidence.

## 8. Licensing reality
The root LICENSE is the standard Apache License 2.0 (SPDX: Apache-2.0), an OSI-approved open-source license. It provides broad rights subject to its conditions, including patent provisions. It does not grant trademark rights. Third-party materials retain their own licenses; a root license cannot relicense rights the project does not own or control. The repository's rights inventory remains incomplete until a file-by-file audit is completed.

## 9. Rollout checklist
- [ ] Confirm ownership and licensing authority for every file and contribution.
- [ ] Complete THIRD_PARTY_NOTICES.md and PROVENANCE.yml.
- [ ] Review all subdirectory license notices and asset-specific terms.
- [ ] Configure branch protection, CODEOWNERS, secret scanning, and dependency alerts.
- [ ] Review workflow permissions and pin external actions.
- [ ] Test compliance workflows.
- [ ] Publish reporting and appeal contacts.
- [ ] Review controls at least every six months and after a material incident.
