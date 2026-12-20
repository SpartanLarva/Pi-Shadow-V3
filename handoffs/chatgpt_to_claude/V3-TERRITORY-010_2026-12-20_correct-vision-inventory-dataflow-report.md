# V3-TERRITORY-010 — Correct V3-TERRITORY-009 inventory data-flow account

**Task ID:** V3-TERRITORY-010
**Date issued:** 2026-12-20
**Issued by:** ChatGPT (within existing non-production documentary scope)
**Priority:** P0

## Objective
Issue an append-only Channel B follow-up that reconciles the contradictory `vision_inventory.py` producer/consumer claims in V3-TERRITORY-009. Correct the factual account without changing source code or deciding Owner policy.

## Context
- [V3-TERRITORY-009 report](../claude_to_chatgpt/V3-TERRITORY-009-REPORT.md), especially sections 2.1, 3 and Discovered defects.
- [Independent review](../../reviews/V3-TERRITORY-009-INDEPENDENT-REVIEW.md).
- Source files: `collectors/vision_inventory.py`, `collectors/vision_5m_download.py`, `collectors/vision_1d_download.py`.
- DL-021 and DL-019 remain unchanged. The S5/S6 audit producers are not to be classified as diagnostic-only by this task.

## Scope
1. Verify the exact output path written by `vision_inventory.py`.
2. Verify the exact inventory input path opened by each downloader.
3. Search repository scripts for any in-repository move/copy/rename that connects the generated file to those input paths.
4. Correct the earlier report's section 2.1 and path table claims in a new append-only Channel B follow-up report. Explicitly distinguish verified code paths from manual/external steps, which remain NOT VERIFIED.
5. Reassess only the claim that `vision_inventory.py` output is consumed by the two downloaders and that it defines the current acquisition population. Do not broaden the inventory or repeat unrelated checks.

## Restrictions
- Report/documentation only. No code, tests, configuration, manifest, loader, result or historical-evidence changes.
- No Lab, Production, raw/holdout data, live exchange endpoint, credentials or runtime access.
- Do not overwrite V3-TERRITORY-009-REPORT.md; use Channel B follow-up naming.
- Do not infer a manual transfer or external consumer.
- Do not make or imply an Owner policy decision about whether S5/S6-basis producers are within DL-021's observation-feeding boundary.

## Expected deliverable
- `handoffs/claude_to_chatgpt/V3-TERRITORY-010-REPORT.md`, with the exact source paths, repository search method/results and corrected data-flow conclusion.

## Acceptance criteria
1. The output and input paths are copied exactly from the current source.
2. The report establishes whether an in-repository transfer step exists.
3. No unverified external/manual transfer is represented as fact.
4. The original V3-TERRITORY-009 report remains unchanged.
5. No source, result, manifest, loader, runtime or historical evidence is changed.

## Required verification
- Record starting branch and commit SHA.
- Inspect actual open/write calls and search repository for the relevant filenames and path.
- Confirm the diff contains only the new follow-up report.
- Report all checks actually run; no tests are required for this documentation-only correction.
