# V3-RESEARCH-ARCH-001-R26 — Isolated Candidate C prototype and focused crash/concurrency tests

**Task ID:** V3-RESEARCH-ARCH-001-R26  
**Date issued:** 2026-12-23  
**Issued by:** ChatGPT (within the Owner's explicit approval in the current conversation and DL-016)  
**Priority:** P0  
**Owner authorization:** The Owner explicitly approved proceeding with the proposed Candidate C experiment (“добре нека я направим”). This authorizes only the isolated, synthetic, test-only Lab experiment described below. It does not select Candidate C as the architecture or authorize DDL, adapter, production journal, backup implementation, deployment or Production activity.

## Objective

Build a disposable proof-of-concept for Candidate C from R25 — immutable event candidates identified independently of commit sequence, a head-linked committed chain, and a rebuildable derived index — and test whether it resolves R24's orphan-blocking weakness without weakening integrity, idempotency, fencing or crash-consistency properties.

Reuse R24 as the A/B evidence baseline. Do not repeat its broad matrix without a new question.

## Context

- [DL-035](../../DECISION_LOG.md): the external append-only checkpoint journal is the logical authority outside the PostgreSQL Research State Store PITR boundary. Its physical location, format, failure domain and implementation remain unselected.
- [R24 report](../claude_to_chatgpt/V3-RESEARCH-ARCH-001-R24-REPORT.md) and [R24 independent review](../../reviews/V3-RESEARCH-ARCH-001-R24-INDEPENDENT-REVIEW.md): both A and B passed the reported 57-case process-crash test profile, with limitations. In particular, an orphan from a killed writer blocks a different operation; B's valid-JSON corruption case was not separately tested; SIGKILL does not prove power-loss durability.
- [R25 alternative comparison](../../reviews/V3-RESEARCH-ARCH-001-R25-ALTERNATIVE-JOURNAL-ARCHITECTURES.md): recommends investigating C first. C is a test candidate only, not an Owner-approved architecture.
- Target research host OS: Ubuntu 26.04 LTS. R24's test profile was a scratch directory on the system-volume ext4 filesystem. R26 must identify the current Lab environment read-only and report its actual filesystem/mount; do not assume it is unchanged.

## Candidate C test model

The prototype must make the following test semantics explicit before running tests:

1. **Immutable candidate identity:** a candidate is bound to an operation ID, canonical payload digest, current parent-head/event identity and journal epoch. It is not assigned a global committed sequence slot merely by being created.
2. **Candidate publication:** write a staging file, fsync it, publish the final candidate without overwrite using a tested primitive (prefer `renameat2(RENAME_NOREPLACE)` where available), then fsync the containing directory. A staging file is never a candidate/commit.
3. **Operation-scoped candidate slot:** for a given parent identity and operation ID, a second candidate with the same payload is an idempotent retry; a different payload is a conflict. A candidate under an old parent remains an orphan and must not reserve the operation slot under a newer parent.
4. **Commit predicate:** a candidate is committed only when the verified current head references it and its parent/sequence/epoch/digest links validate back through the committed chain to genesis. Candidate-file presence or directory enumeration is never sufficient.
5. **Head advance:** serialize the read/verify/advance operation with an explicit single-host lock/fencing mechanism. Reject a candidate whose expected parent or epoch is stale. Do not claim multi-host fencing or lock-free CAS.
6. **Orphan behavior:** a published candidate not referenced by the committed head remains immutable and uncommitted. A different operation must be able to proceed without deleting, truncating, overwriting or reassigning the orphan. If the original operation is still uncommitted after the head advances, it may create a new candidate bound to the new parent. Preserve the stale orphan as test evidence.
7. **Derived index:** the index is a rebuildable cache generated only from the verified committed chain. It is not a second authority. Rebuilding it from the chain must reproduce the same logical operation/sequence mapping. Corrupting or removing the test index must not alter committed truth.
8. **Integrity:** event identity/digest must cover all semantically relevant canonical fields. A valid-JSON edit that preserves parseability but changes a field must be rejected by digest/chain/head verification. This tests accidental corruption/integrity, not hostile tampering; no signing-key or cryptographic-authentication claim is requested.

If the prototype needs to alter one of these semantics to make the experiment coherent, stop and explain the exact issue in the report rather than silently changing the model.

## Scope

- Read-only identify Lab OS, kernel, Python version, filesystem/mount options and device identity before creating the test directory.
- Use Claude's existing Lab access. Create exactly one new disposable R26 scratch directory on the same host's system-volume filesystem profile used for the R24 scratch test, if that profile is still available. Capture the path in a shell variable; do not create a pointer/helper file outside the scratch directory.
- Use Python standard library and already installed system tools only. No package installation, sudo/root, network access or changes to system configuration.
- Create the Candidate C prototype and all test harnesses/results only inside that one R26 scratch directory.
- Run focused synthetic tests for:
  - multiple candidates created against one parent: at most one candidate can be committed from that parent; stale contenders remain uncommitted;
  - a killed writer leaves an orphan, after which a different operation can commit without deleting or reusing the orphan;
  - retry of the same operation and same payload against the still-current parent is idempotent/adoptable;
  - retry after the parent advances creates a new parent-bound candidate without duplicating a committed operation;
  - same operation with a different payload conflicts;
  - stale parent/head and stale epoch rejection;
  - committed-chain validation and derived-index rebuild equivalence;
  - index loss/corruption recovery without changing committed truth;
  - valid-JSON field alteration is rejected by digest/chain/head verification;
  - missing candidate, wrong parent, wrong epoch, wrong digest, sequence gap and duplicate operation fail closed;
  - process-kill boundaries around candidate publication and head advance leave only a valid prior/new committed head and no partial final candidate/head.
- Include a bounded concurrent race (at least 100 independent rounds, with at least four contenders per round) and report the exact winner/stale/retry counts.
- Reuse R24's reported head-publication primitive as the baseline. Add only the focused regression checks needed to show Candidate C integrates with it; do not rerun R24's entire A/B matrix.
- Keep the scratch directory and its sanitized test evidence for review. Do not copy test harnesses, JSON results or private paths into GitHub.

## Restrictions

- Do not read, modify, move, rename, delete, clean up or reuse any existing Lab file, directory, data, service, database, configuration, package, process or project evidence.
- Do not touch the R21/R24 scratch directories or their retained evidence.
- Do not write anything outside the single new R26 scratch directory. The one directory creation itself is allowed; do not create a pointer file, log, temp file or helper anywhere else.
- No sudo/root, package installation, network, existing PostgreSQL connection, service interaction, database/DDL, raw or guarded market data, exchange access, V2, bot host, runtime, Production or deployment.
- No power-loss, page-cache-loss, data-volume-device, independent-anchor or whole-device rollback claim. SIGKILL results are process-crash evidence only.
- No A/B/C/D/E architecture selection, no final orphan-retention/garbage-collection policy, no head-anchor failure-domain decision, and no cryptographic key/signature decision.
- No source-code changes in the repository and no adapter or production implementation.
- Do not delete/truncate/reassign an orphan during the experiment. Any recovery/cleanup must be limited to newly created R26 test data and must be described exactly.
- Preserve the R24 limitations: the R26 experiment does not repair or supersede the R24 results.

## Expected deliverables

1. A sanitized Channel B report:
   `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R26-REPORT.md`
2. No other repository file. All prototype code, harnesses and machine-readable results remain in the R26 scratch directory.

The report must include the exact commit SHA, changed paths, environment identity (sanitized), scratch containment proof, prototype commit predicate, operation/idempotency/fencing semantics, test invocation, per-test actual results, concurrent race counts, crash-point outcomes, index-rebuild comparison, valid-JSON corruption result, deviations, limitations and remaining risks.

## Acceptance criteria

- The Lab environment and filesystem are identified before any write; if the host/profile is not the expected target, stop before creating scratch data and report the mismatch.
- Exactly one new scratch directory is created for R26; every task write is contained within it.
- The prototype implements the Candidate C semantics above, or any mismatch is explicitly reported as BLOCKED rather than silently weakening the test.
- A different operation can commit after another writer leaves an orphan; the orphan remains unchanged and uncommitted.
- Same-operation/same-payload idempotency and same-operation/different-payload conflict are demonstrated.
- At most one candidate created against a given parent becomes committed from that parent in every race round; stale contenders do not corrupt the chain.
- Rebuilding the derived index from the verified chain reproduces the online index; index corruption/loss does not change committed truth.
- A valid-JSON semantic alteration is rejected.
- Crash tests show no partial final candidate or invalid committed head; every result is explicitly limited to SIGKILL/process-crash semantics.
- Tests and counts are reported from actual execution, not inferred.
- No writes occur outside the R26 scratch directory; no existing data/services/configuration/packages are touched.
- Privacy scan and complete staged diff are clean; only the named Channel B report is committed/pushed on the task branch.
- If any acceptance criterion fails, report the actual failure and use PARTIAL/BLOCKED/COMPLETE WITH DEVIATIONS accurately. Do not force a PASS.

## Required verification

- Record read-only host/filesystem checks and the exact sanitized test command.
- Confirm all candidate/head/staging/index paths are beneath the one R26 scratch root and share the intended filesystem/device where required.
- Report test counts and outcomes separately; do not collapse distinct checks into one PASS count.
- Record the 100-round concurrency race's exact totals and verify the committed chain after each round or at a justified equivalent checkpoint.
- Verify the orphan's bytes/digest remain unchanged after a different operation commits.
- Verify the rebuilt index equals the online index and that index deletion/corruption does not change the verified head/chain.
- Verify valid-JSON corruption remains parseable before checking that integrity validation rejects it.
- Report all SIGKILL points and whether the prior or new head is authoritative after each.
- Confirm no write outside scratch, no sudo, no package install, no network, no database/service access, and no interaction with previous R21/R24 retained evidence.
- Run a privacy scan and inspect the complete staged diff before committing.
