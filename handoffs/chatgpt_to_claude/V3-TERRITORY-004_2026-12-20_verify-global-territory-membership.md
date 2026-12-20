# V3-TERRITORY-004 — Verify the 910-symbol global-territory candidate

**Task ID:** V3-TERRITORY-004  
**Date issued:** 2026-12-20  
**Issued by:** ChatGPT (following Owner decision DL-019)  
**Priority:** P0

## Objective

Verify whether the 910-symbol S5 classified universe is a defensible initial global V3 observation-territory membership set, while preserving the distinction between global observation territory and the 655-symbol `family_v1` multiple-testing family.

## Context

- DL-018 establishes one global V3-owned observation-territory manifest and the invariant `loaded_symbols ⊆ global_observation_territory`.
- DL-019 records the Owner's direction to use the broader 910-symbol S5 universe as the global-membership candidate, subject to evidence verification; `family_v1` (655) remains a protocol/statistical subset, not the global boundary.
- The independent review of V3-TERRITORY-003 found that the 910-row S5 classification and 655-member `family_v1` projection are present in the repository, but the 255 non-family members and the upstream exchangeInfo snapshot lineage were not sufficiently established to finalize membership.
- The exact V3-TERRITORY-003 evidence and review remain authoritative inputs. Do not repeat their already-reproduced counts or read paths unless a concrete discrepancy requires it.

## Scope

1. Use only the published `SpartanLarva/Pi-Shadow-V3` repository on `development/v3-build`.
2. Inspect the existing S5 classification source, its builder, adjacent specifications/protocol references and the 255 rows outside `family_v1`.
3. Classify those 255 symbols by the source's own documented categories and evidence. Identify any ambiguous, malformed, unsupported or out-of-scope members.
4. Trace the provenance of the classification input as far as repository evidence permits. Determine whether the missing exchangeInfo snapshot or its content hash can be recovered from permitted repository files/history. Do not infer the contents of an absent source.
5. Verify whether S5 is intended to be a complete V3 observation universe or only a broader classification inventory. Distinguish documented fact, inference and unresolved evidence.
6. Recommend one of: accept all 910 as the initial global territory; accept a clearly evidenced subset with exact membership and rationale; or keep membership blocked pending a specifically identified source artifact or Owner decision.
7. Provide a reproducible script/command and exact row/symbol counts for the 255-member analysis, including any duplicates, invalid values and category totals.
8. Separately summarize the repository evidence about V2-era feature-store readers only if it is necessary to distinguish data lineage; do not decide whether they are active or retired. That remains an Owner-reserved question.

## Restrictions

- Evidence/design only: **no code, tests, configuration, manifest or runtime changes**.
- Do not access Lab, raw market data, holdout data, feature-store volumes, access logs, services, databases, Production, private/external trees or V2 sources.
- Do not add symbols by assumption, silently normalize membership, or mutate any historical universe/result files.
- Do not use web/external sources to fill missing private or runtime provenance.
- Preserve all files and history. No deletion, overwrite, force-push or history rewrite.
- Apply public-repository restrictions in `PISHADOW_V3.md` §6 and `CLAUDE.md`.

## Expected deliverables

- A unique Channel B report: `handoffs/claude_to_chatgpt/V3-TERRITORY-004-REPORT.md`.
- Exact evidence table for all non-`family_v1` members, grouped by source-defined category.
- Provenance findings, reproducible analysis, explicit uncertainties and a recommendation against the acceptance options above.
- Changed paths, commit SHA, verification actually performed, and any remaining blocker.

## Acceptance criteria

1. Every one of the 255 non-family rows is accounted for exactly once, or duplicates/invalid rows are explicitly reported.
2. Category meanings are grounded in the repository's own source/specification, not inferred from symbol names alone.
3. The classification builder and its input lineage are traced to the furthest permitted evidence; missing provenance is stated plainly.
4. The report distinguishes global observation territory from the 655-member statistical family.
5. No manifest or code change is made and no unverified membership is approved.
6. A clear recommendation and exact remaining blocker (if any) are provided.

## Required verification

- Recheck the branch head before starting and report its exact SHA.
- Recompute the 910/655/255 projection from the committed source and provide exact category totals and a reproducible command.
- Check all 255 entries for duplicates, blanks, malformed symbols and unsupported categories.
- Review the full report diff for public-repository compliance.
- Run no tests; state `NOT RUN — evidence/design-only task`.
