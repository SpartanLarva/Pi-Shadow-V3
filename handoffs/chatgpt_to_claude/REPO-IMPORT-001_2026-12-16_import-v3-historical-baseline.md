# REPO-IMPORT-001 — Import V3 Historical Baseline

**Task ID:** REPO-IMPORT-001  
**Project:** Pi Shadow V3  
**Priority:** High  
**Type:** Documentation-only  
**Status:** READY FOR IMPLEMENTATION  
**Assigned to:** Claude  
**Reviewer:** ChatGPT  
**Authority:** Owner

## 1. Owner Decision

The Owner has approved the following repository policy:

- The GitHub repository remains **public**.
- Project architecture, technical decisions, historical documentation, reports and handoff records may be imported at this stage.
- Public availability of this project documentation is accepted for the current development phase.
- A separate security and publication review will be performed before real system deployment and production operation.
- Original historical source records must retain their identity and provenance.

This approval does not authorize publishing credentials, passwords, API keys, private keys, access tokens or other actual authentication secrets.

## 2. Objective

Import the relevant historical V3 project records into the public Pi-Shadow-V3 repository to establish a traceable historical baseline.

The import must preserve the distinction between:

1. Original historical evidence.
2. Transcribed or summarized architectural decisions.
3. Current repository documentation.
4. Current runtime and production state.

The import must not imply that historical decisions or records have been independently validated against a live system.

## 3. Scope

### Included

- Identify the available historical V3 continuity records and supporting documentation.
- Identify the authoritative source versions and their identifiers.
- Import the approved historical documentation into an appropriate repository structure.
- Preserve original source IDs, dates, decision references and lineage.
- Add a provenance register.
- Update repository navigation and relevant documentation references.
- Report any missing, conflicting, incomplete or unverifiable source material.

### Excluded

- No source-code implementation.
- No configuration changes.
- No database or registry modifications.
- No runtime or service operations.
- No production actions.
- No changes to previously accepted architectural decisions.
- No changes to approval gates or authorization status.
- No deletion or overwriting of original historical records.

## 4. Provenance Register

Create a provenance table containing at least these fields:

| Field | Description |
|---|---|
| Source ID | Original record identifier |
| Source filename | Original filename |
| Source version/date | Version or date stated by the source |
| SHA-256 | Hash of the original source file, when available |
| Import date | Date imported into the repository |
| Destination path | Imported repository location |
| Transformation | Original, formatted, summarized or transcribed |
| Changes/notes | Any formatting, omissions or editorial changes |
| Verification status | Verified, partially verified or not verified |

Calculate hashes from the actual source files. Never invent or copy a hash from an unrelated record.

## 5. Import Rules

1. Preserve original source documents unchanged.
2. Do not silently rewrite historical records.
3. Clearly label summaries and transcriptions as such.
4. Keep source references and decision identifiers intact.
5. Where two sources conflict, preserve both and report the conflict. Do not resolve it independently.
6. Do not convert an unverified historical statement into a verified current-state claim.
7. Do not claim that a record was imported if its source was unavailable.
8. Keep the existing BOOTSTRAP-001 reports and commit history intact.
9. Do not modify implementation or production authorization status.

## 6. Repository Policy

The repository remains public under the Owner's current decision.

The current phase permits publication of project documentation and technical architecture records.

Actual credentials, passwords, API keys, private keys, access tokens and authentication secrets must never be committed.

A broader security and publication review is deferred until the project approaches real deployment.

## 7. Required Verification

Before completing the task:

- Verify that every imported record has a provenance entry.
- Recalculate available source hashes.
- Check internal Markdown links.
- Check for duplicate or conflicting records.
- Review the Git diff for unintended changes.
- Confirm that no implementation, configuration or runtime files were modified.
- Confirm that existing handoff records were not overwritten.
- Report all checks actually performed and their results.

Do not claim a test or verification was completed unless it was actually performed.

## 8. Required Deliverables

- Imported historical documentation.
- Provenance register.
- Updated repository navigation where necessary.
- `REPO-IMPORT-001-REPORT.md` in `handoffs/claude_to_chatgpt/`.

The report must include:

- Source records examined.
- Records imported.
- Records not imported and reasons.
- Provenance and hash verification results.
- Conflicts or uncertainties discovered.
- Files added or modified.
- Commit hash.
- Verification results.
- Any decisions requiring Owner review.

## 9. Git Authorization

Claude is authorized to:

- Make the documentation changes within this task.
- Create a dedicated commit for REPO-IMPORT-001.
- Provide the commit hash and full report.

**Push authorization is NOT included.**

Do not push to GitHub until the Owner explicitly authorizes the push.

## 10. Completion Criteria

The task is complete when the documentation import is committed locally, the provenance register is present, verification is reported, and ChatGPT has enough information to perform an independent review.

No production approval or implementation authorization is implied by completion of this task.

---

**Owner approval:** Confirmed  
**ChatGPT review:** Pending  
**Claude execution:** Authorized within the scope above  
**Git push:** Requires separate Owner authorization