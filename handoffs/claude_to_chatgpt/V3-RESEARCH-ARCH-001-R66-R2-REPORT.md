# V3-RESEARCH-ARCH-001-R66-R2 — Completion report (revised by R66-R2-C1)

**Revision R66-R2-C1 (2027-01-01, base `fdfa7677886d19c7b5bccbaa4f771adbdaa1befa`).** The independent review of R66-R2 found three material issues; the proposal was corrected in place and this report is updated accordingly (the original text below is kept where still true; statements that the corrections made false were replaced). Corrections: (1) the format-set-revision-plus-pin recommendation is **withdrawn** after tracing F1 source: a later revision cannot serve an unchanged `artifact_key`, and the accepted rules give one physical representation per key; (2) the catalog gate now separates runtime-capable principals, the `SECURITY DEFINER` function owner and unavoidable administrative powers; (3) validator identity is no longer described as verified per generation: no existing mechanism binds it to a generation, so the guarantee is narrowed and any stronger one is a separate reserved persistence decision. Nothing is decided, O-2 stays BLOCKED, and the proposal is PROPOSED. Commit and push checks for R66-R2-C1 are given in the Owner message; this report cannot contain its own commit SHA.

**Task ID:** V3-RESEARCH-ARCH-001-R66-R2
**Execution status:** COMPLETE
**Date:** 2027-01-01

## Interpretation notes
- Execution-start HEAD is the remote tip of the task branch, `924092e1670d7389a17bddefa7adaa54f155c8e7` (the task commit); its parent is the task base `484db2d4829f4f9888493c7a01021ea3c0e31fae`, as the task states.
- The Owner's delegation of routine technical analysis is taken only as the task text states it; the Owner's message is not stored in the repository (NOT VERIFIED here). It is not treated as a decision, a production approval or a bypass of reserved matters.
- Format evolution was analyzed against what the sources establish. The first version of the proposal (R66-R2) missed that F1 reuses the existing slot for the same canonical request and never revisits a value stored at slot insertion; the R66-R2-C1 trace of F1 (Steps 6–12), R18 §3/§4/§5, DL-044 and the one-finalized index shows that one semantic key has exactly one physical representation and that a later format revision cannot reach it.
- How the trusted canonicalizer composes the canonical request (whether it includes the kind contract version) is not verifiable from the sources and is recorded as NOT VERIFIED in the proposal.

## Changes made
Added, then corrected in place (R66-R2-C1), one successor proposal under `reviews/` and this report. The corrected proposal recommends: a dedicated publication role as the only runtime-capable application principal for both F2 and F3, with the function owner, membership paths, `PUBLIC`/default privileges/schema USAGE and administrative powers accounted for separately; one physical representation per semantic key (current accepted behavior, source-traced), with L1 held as one format pair plus definition digest on the immutable kind-contract row and F2 comparing it (no F1 change, no pin, no set relation) and a representation change being a new kind-contract version (an explicit Owner-reserved interpretation); an L1/L2/L3 digest chain; a precise validation boundary with read-back by digest and length; validator identity as a run-time requirement on the adapter only, with no per-generation binding; a DL-073 successor limited to the temporal clause; and an O-2 evidence gate with separate source, catalog, host and runtime classes plus reported-limitation rows. It lists seven reserved successor decisions (S-1…S-7), a non-production rollout order, ten unknowns and a findings disposition (§12). O-2 stays BLOCKED; no existing adapter or source is claimed. No other file was edited.

## Changed file paths
A reviews/V3-RESEARCH-ARCH-001-R66-R2-INTEGRATED-PUBLICATION-ARCHITECTURE-PROPOSAL.md
A handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-R2-REPORT.md

## Commit SHA
Not recorded here. A report cannot contain the SHA of the commit that contains it; the work and this report are in one task commit and its SHA is given in the Owner message.

## Tests and their actual results
No code, SQL, DDL, test, database, Lab, runtime, benchmark, host or filesystem step was run (none is authorized). Checks actually run:

| Check | Result |
|---|---|
| Read at the base: task file; DL-036, 044, 059, 063, 070, 072, 073, 074, 075, 076 rows; CONTRACT-5 §§1, 2.1, 4, 5, 7.2 headings, 8; R18 §§3, 4, 5, 13.1; R20 §§2.1, 2.2, 5.1, 6.2, 13, 18.1; fixture B kind-contract, slot and generation tables and immutability trigger list; F1 source identity-comparison block; grant files; R66 design §§3.1, 6A, 9 | Done (direct reads) |
| Not re-read: R64 §3 (searched only), R43 (reference only) | Stated in the proposal |
| Repository search for new facts | Only `GRANT EXECUTE` in `sql/` (three F4 grants to `rss_writer`); no other new search |
| Privacy scan of the staged added lines for internal addresses, host/account names and private paths | Run before commit; result in the Owner message |
| Full staged diff review and repository pre-commit hook | Run before commit; result in the Owner message |
| R66-R2-C1: F1 source re-read (Steps 6–12, lines 183–300), fixture B tables (kind contract, slot, production attempt, attempt transition, generation, generation transition, research execution attempt), R18 §3–§5 and §13.1, CONTRACT-5 F2-3/F2-6/F2-7/F2-13/F2-14/F2-15 and grep for `evidence_ref` | Done (direct reads and searches; no execution) |
| Not run | SQL parsing, PostgreSQL, tests, Lab, runtime, host inspection, link checker beyond the hook. PostgreSQL owner/membership behavior in §6.4 is stated as general knowledge and is NOT VERIFIED against a server here |

## Evidence
- Source-fact table B-1…B-18 in the proposal §2 with paths and line ranges (re-read at the base).
- DL-073 clause-by-clause disposition table in §3.2.
- Three-way format-set comparison in §5.2; trust-boundary table in §6.2; evidence-gate matrix in §8.

## Discovered defects
- **R66-R2 recommendation defect (found by the independent review, confirmed by source trace):** the format-set revision plus slot pin could not give evolution for an unchanged `artifact_key` because F1 reuses the slot and returns `REUSED_FINALIZED` for a finalized key; a different digest for the same key is a conflict (DL-044). Withdrawn.
- **R66-R2 ACL defect:** "exactly the publication role has EXECUTE" ignored the `SECURITY DEFINER` function owner, role paths, `PUBLIC`/default privileges and administrative powers. Corrected in §6.4 and §8.
- **R66-R2 provenance defect:** the validation definition claimed an exact validator identity while §4.4 and U-5 admitted nothing persists it per generation. Narrowed in §4.4, §7.1, §7.4, §8.
- The R66 (earlier) recommendation to extend the kind-contract row is, for different reasons, closer to the corrected L1 than the R66-R2 revision design; R66 itself is not edited.
- The repository still has no reviewed path that writes kind-contract rows (earlier R66 finding I-4).

## Outstanding risks
- The corrected proposal is PROPOSED only and needs independent re-review; O-2 stays BLOCKED.
- **Validator provenance (unresolved):** no auditable per-generation binding exists; a stronger guarantee needs a new persistence mechanism and a separate Owner decision (S-7, not proposed). Self-attestation is not independent proof.
- **Representation evolution for an unchanged semantic request is not available** under the accepted rules; the only path is a new kind-contract version (new identity and key), which is an Owner-reserved interpretation (S-2). Whether the trusted canonicalizer includes the kind version is NOT VERIFIED (U-1).
- Administrative powers (superusers, role administrators, schema/database owners) cannot be removed by a catalog gate; they are reported, not eliminated (C-1e). Deployed role state and PostgreSQL version are UNKNOWN (U-8).
- The handoff of attempt id and fence to the adapter, and the host/filesystem/credential mechanism, are UNKNOWN (U-2, U-7).

## Recommended next step
Independent re-review of the corrected proposal, then one Owner decision package on S-1…S-6 (S-1 and S-2 first, because every other item depends on them; S-7 only if a stronger provenance guarantee or a real multi-format need is wanted). No implementation before that.
