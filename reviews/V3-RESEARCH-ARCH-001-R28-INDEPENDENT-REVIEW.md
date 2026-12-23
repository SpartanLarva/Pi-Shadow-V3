# V3-RESEARCH-ARCH-001-R28 — Independent review

**Task:** V3-RESEARCH-ARCH-001-R28 — journal workload mapping  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R28-journal-workload-mapping`  
**Execution base:** `c507fd181f5f0c47ab68faaab3f552b758368de5`  
**Execution commit:** `be0c1e0de17684c519312128090af8d39638cca3`  
**Review date:** 2026-12-23  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Scope and repository verification

The execution branch was compared directly with its stated execution base:

`c507fd181f5f0c47ab68faaab3f552b758368de5...be0c1e0de17684c519312128090af8d39638cca3`

GitHub comparison reports one commit ahead, zero behind, and exactly one changed path:

- Added: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R28-REPORT.md` (181 lines).

The report was read in full. Its cited logical sources were independently checked against the execution branch: R22-R1, R20, R18, R16, Draft 09 and DL-032 through DL-036. R27 report and independent review were also considered.

The current branch list confirms:
- `main`: `44d82124b77f7e29da50e5b936c2f664dfe47c6e`
- `development/v3-build`: `53e63f9bfcfd5bea0061885a1238e953abba37ad`
- R28 execution branch: `be0c1e0de17684c519312128090af8d39638cca3`

The main and development refs match the values reported by the Owner. No project tests or runtime checks were run; R28 is a read-only documentary task and explicitly prohibited them. Claude's privacy-scan and hook results remain implementer-reported; they were not independently rerun.

## 2. Accepted findings

### R28-A01 — Four-event successful checkpoint baseline

**PASS.** R22-R1 §6 enumerates exactly four mandatory journal events for a successful checkpoint:
1. `CHECKPOINT_PREPARING`
2. `DATABASE_BACKUP_VERIFIED`
3. `ARTIFACT_BACKUP_VERIFIED`
4. `CHECKPOINT_RECOVERABLE`

The two backup-verification events may occur in either order. The final event is the only positive recoverability selector. Optional failure/abandonment events are explicitly not part of this successful baseline. R28 correctly labels the four-event model PROPOSED, not implemented or independently Owner-approved as a physical protocol.

### R28-A02 — Separation of journal, manifest and artifact payloads

**PASS.** R28 correctly distinguishes:
- compact journal events and checkpoint bindings;
- the immutable manifest, whose entries describe artifact generations referenced by finalized metadata at the checkpoint cut;
- artifact payloads and their backup/verification;
- PostgreSQL metadata and the bound recovery anchor.

The conclusion that manifest-entry count and artifact verification work are distinct from journal-event byte size is supported by R22-R1 §§4–6. R28 correctly avoids inventing event serialization size or manifest size.

### R28-A03 — Research lifecycle and artifact-generation cardinalities

**PASS WITH LIMITATIONS.** R28 correctly avoids equating CYCLE/CELL/SPEC/ATTEMPT/OUTCOME records with artifact generations or journal events. R16 defines research lifecycle records; R18 defines artifact identity and generation lifecycle; R22-R1 defines checkpoint journal events. The repository does not establish a one-to-one mapping between them.

The report accurately identifies the ATTEMPT scope/status mismatch between R16/Draft 09 and R18. It also correctly leaves unresolved which artifact generations are referenced by finalized metadata and therefore enter a checkpoint manifest.

### R28-A04 — Conditional conversion of R27 commits

**PASS.** The conversion 200/500/1,000 → 50/125/250 successful-checkpoint equivalents is explicitly conditional on one R27 head-advancing commit corresponding to one journal event, exactly four mandatory events per successful checkpoint, and no additional events or failed/abandoned checkpoint events. No calendar period, rate or capacity forecast is inferred. This is the correct way to present the arithmetic; it is not a V3 workload measurement.

### R28-A05 — Synthetic parameters and forecast boundary

**PASS.** The 5:1 stale-candidate/winner ratio, approximately 380-byte candidate payload and 4,096-byte allocation are correctly treated as R27 harness observations, not V3 workload characteristics. The report separates journal verification work from artifact-manifest verification work and concludes that the repository does not support a real capacity or performance forecast.

The listed missing inputs—cadence, failure/retry event counts, extra event types, writer contention, manifest entry counts, artifact lengths, event serialization, storage allocation and retention—are relevant to any future forecast. No numeric values or new infrastructure are proposed.

### R28-A06 — Governance and scope

**PASS.** The report leaves NEXT_ACTIONS item 63 untouched, does not select Candidate C, and does not modify prior evidence, architecture, decisions, code, Lab or Production. The three discrepancies are reported rather than silently resolved. R16's SQLite wording is correctly identified as stale against DL-033, which selects PostgreSQL.

## 3. Finding

### R28-R01 — Narrow the retry/idempotency statement

**Severity: MEDIUM — wording precision.**

In §1 the report states: “Same-operation retries add zero events: the same operation identity and identical payload return the already-committed event (§7).” The first clause is too broad when read as a statement about retrying a failed or abandoned checkpoint.

R22-R1 §7 specifies idempotency for retrying the same operation identity with the same canonical payload: it returns/references the already-committed event rather than creating a second logical transition. R22-R1 §6 separately says the final failure/abandonment event vocabulary and retry policy remain open. R28 itself correctly says that the number of events appended by a failed checkpoint and whether a retry reuses a checkpoint ID are NOT SPECIFIED.

The report should qualify the sentence to say that **a repeated append of the same already-committed event operation with the same identity and canonical payload adds no second logical event**. It must not imply that a failed/abandoned checkpoint retry necessarily adds zero events or reuses its checkpoint ID.

This is a documentation clarification only. No runtime or policy conclusion follows.

## 4. Discrepancies correctly left unresolved

1. **ATTEMPT scope:** R16/Draft 09 describe a research execution attempt against a frozen SPEC; R18 describes an artifact-production attempt with a distinct execution/publication lifecycle. The sources do not establish whether these are one entity or linked levels.
2. **Persistence wording:** R16 still names SQLite as its leading candidate, while DL-033 selects PostgreSQL. The stale text should be reconciled in a focused documentation task; R28 correctly did not edit it.
3. **Checkpoint lifecycle granularity:** R20 §18.2 describes preparation and final recoverability publication after both backup sides are verified. R22-R1 §6 explicitly names separate database and artifact verification journal events. R28 identifies this difference; R22-R1 is the more explicit proposed event vocabulary, but the documents should be reconciled before implementation.

These points should be handled as one bounded contract-consistency thread. This review does not choose the ATTEMPT mapping or approve a physical journal protocol.

## 5. Disposition

R28 is accepted as **PASS WITH LIMITATIONS**. Its core workload mapping and no-forecast conclusion are sound. R28-R01 is a wording correction to preserve the distinction between idempotent event-append retries and the still-open policy for failed checkpoint retries.

No code, schema, runtime, Lab or Production change is required or authorized by this review. Candidate C remains NOT SELECTED. NEXT_ACTIONS item 63 remains Owner-reserved and unchanged.

**Recommended next step:** a focused, read-only contract-consistency task should resolve the documentary relationship among research ATTEMPT and artifact-production ATTEMPT, reconcile R16's stale SQLite recommendation with DL-033, and align R20/R22-R1 checkpoint lifecycle wording. It should present any genuine Owner-reserved ambiguity without silently choosing it.
