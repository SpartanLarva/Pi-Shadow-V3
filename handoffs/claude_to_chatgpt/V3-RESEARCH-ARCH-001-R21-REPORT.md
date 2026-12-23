# V3-RESEARCH-ARCH-001-R21 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R21
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-23

## Interpretation notes

- Task text read from Channel A on `task/V3-RESEARCH-ARCH-001-R21-physical-backend-tests`; execution HEAD before editing: `7cd4833969c4aec8885674989deb06264aef295d` (R20 review `e580d1ec5ed52ecedf1bf77fb87d75baf5e7a642` is an ancestor).
- **Deviation 1 — test location.** Lab is Ubuntu 26.04 LTS (direct OS evidence), but the only directory the test user can write on the data-volume device is the existing research data directory, which the task forbids writing into. Tests ran in a new scratch directory on the OS volume: same filesystem type (ext4), identical mount options (`rw,relatime`) and identical effective ext4 options (`data=ordered`, barrier, journal_checksum, delalloc). Results are evidence for this ext4 configuration, host and kernel; the data-volume device itself was **not** tested (NOT VERIFIED). The temporary-files mount is tmpfs and was deliberately not used.
- **Deviation 2 — durability scope.** No power-loss or device-cache test was possible without privileges or hardware control; interruption tests are process `SIGKILL` only and are labelled as such.
- Scripts were test-only and are retained on the test host, not published; reproduction is by pseudocode plus script identity in the evidence document.
- Two harness bugs (Python 3.14 default start method; database role name) caused two aborted runs before the reported runs; their scratch material was removed. The reported results are from the clean runs.

## Changes made

- New `reviews/V3-RESEARCH-ARCH-001-R21-POSIX-AND-CHECKPOINT-EVIDENCE.md` (sanitized evidence, test matrix, limits, reproduction).
- This report.
- **State documents NOT updated (BLOCKED, reported).** The task asks for `CURRENT_STATE.md` / `NEXT_ACTIONS.md` updates, but the repository pre-commit hook blocks any commit that stages either file because of 7 pre-existing broken relative links (CURRENT_STATE lines 16, 217, 226; NEXT_ACTIONS lines 10-12, pointing at review files that exist only on other branches). Fixing them is out of scope and bypassing the hook is not authorized, so the edits were not committed; proposed text is in the appendix. `DECISION_LOG.md` unchanged.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R21-POSIX-AND-CHECKPOINT-EVIDENCE.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R21-REPORT.md
```

## Commit SHA

A report cannot contain the SHA of the commit that contains it; it is given in the Owner message and by `git log -1`.

## Test matrix (details and observed numbers in the evidence document)

| Acceptance item | Result |
|---|---|
| Host identity from direct OS evidence matched to Ubuntu 26.04 LTS | PASS |
| Filesystem/mount characteristics identified without assuming ext4 | PASS (ext4 `rw,relatime`, `data=ordered`; local NVMe; no virtualization) |
| Tests on the data-volume device itself | NOT VERIFIED (deviation 1) |
| Staging and final on the same device | PASS |
| `renameat2(RENAME_NOREPLACE)` no-overwrite; ordinary `rename(2)` not accepted | PASS (EEXIST; plain rename shown to overwrite) |
| Concurrent publishers: exactly one winner, EEXIST losers, winner bytes unchanged | PASS (300 rounds x 8) |
| Reader atomic visibility | PASS (0 partial of ~33.9k reads; negative control detects partial writes) |
| Ordering: write, file fsync, no-replace publish, directory fsync, read-back | PASS (observed by syscall trace) |
| Controlled interruption at four boundaries; restart digest/length | PASS (process kill only) |
| Power-loss durability | NOT VERIFIED |
| Disposable PostgreSQL + artifact checkpoint PoC | PASS (PostgreSQL 18.7, isolated, no TCP) |
| Manifest-before-PREPARING, RECOVERABLE last; 5 injected failures not selectable | PASS |
| Successful checkpoint restored; all references reconciled; missing/corrupt -> QUARANTINED | PASS |
| No existing Lab/Production/V2/database/config state changed | PASS (see Evidence) |

## Tests and their actual results

Executed on Lab: `posix_tests.py` (15 checks, all PASS) and `checkpoint_poc.py` (12 checks, all PASS), as listed in the evidence document. No project tests, no production code, no market data.

## Evidence

- Read-only identification commands: OS release, kernel, `systemd-detect-virt`, `findmnt`/`stat -f`/`lsblk`, ext4 option files, tool presence/versions, `df`, listening-port check.
- Writes on Lab, all inside new scratch directories created for this task: test files and scripts; a disposable PostgreSQL cluster (isolated socket/port, TCP off) and one restore cluster, both stopped by the harness; then bulk scratch removed; a small directory with two scripts and two result JSON files is retained on the host (about 44 KB).
- Afterwards: none of this task's processes running; the two test ports not listening; the pre-existing PostgreSQL service reported accepting connections (never connected to by the harness).
- No privilege escalation used (a privileged DB path was never attempted); no package installed; no configuration changed.
- Privacy scan of changed files and `git diff --cached` review before commit; remote refs of `development/v3-build` and `main` verified unchanged after push (values in the Owner message).

## Discovered defects / findings

- F1: the checkpoint register cannot be certified solely by the PITR-recovered database, because `PREPARING`/`RECOVERABLE` are written after the restore point. It must live (or be re-derivable) outside the recovered state.
- F2: the barrier blocks finalizations while the anchor and finalized set are taken; acceptable barrier duration/alternative snapshot protocol is undecided.
- F3: an interruption before publication leaves a staging file whose cleanup/adoption must be defined by the adapter (cf. R20 §2).
- F4: the pre-commit link check fails on 7 pre-existing broken links in the two state documents, so any state update is blocked until a separate task fixes them (or the Owner changes the hook scope).
- Observation: `main` on the remote had moved to `895eed68b3d69eebfd0769af6507bb5e9f4e1db9` when checked at push time (it was `33539df` earlier in this series); not changed by this task.
- Out of scope, not new: hook `maxsplit` warning; DL-029 absent.

## Outstanding risks

- Power-loss/device-cache durability untested; data-volume device not tested; single machine, small synthetic data, one backup method.
- Results hold only for this ext4 configuration and kernel; a changed mount, filesystem, kernel or storage layer needs re-testing.

## Recommended next step

Independent ChatGPT review of the R21 evidence; then, if the Owner wants target-device-specific proof, authorize (or provide) a dedicated empty test directory on the data-volume device so Phase 1 can be repeated there, and decide how to treat power-loss durability (accepted limitation vs. a separate hardware-level test).

*Execution statement: no Production, V2, existing database, service, configuration or package change; no market, guarded, credential or secret data accessed; no external retrieval; no Research State Store DDL or production code written.*

## Appendix — proposed state-document text (not committed; see Changes made)

Proposed new `CURRENT_STATE.md` section "20L. R21 — Ubuntu POSIX and checkpoint test evidence returned (2026-12-23)":
- Lab identified as Ubuntu 26.04 LTS (matches the Owner-confirmed target OS), bare metal, local NVMe, ext4 `rw,relatime`, `data=ordered` on both the data volume and the OS volume (source: R21 evidence document).
- Deviation: tests ran in a new scratch directory on the OS volume (same filesystem type and options), not on the data-volume device; target-device-specific proof is NOT VERIFIED.
- Phase 1 VERIFIED for this ext4 configuration and kernel: `renameat2(RENAME_NOREPLACE)` no-overwrite with `EEXIST`; 300 rounds x 8 concurrent publishers gave exactly one winner with unchanged bytes; no partial final object seen by readers; write, file fsync, no-replace publish, directory fsync, read-back ordering observed; interruption states recorded. Power-loss durability NOT VERIFIED (process kill only).
- Phase 2 VERIFIED for one disposable-cluster method: manifest-before-PREPARING and RECOVERABLE-last ordering with five injected failure points (none selectable); complete checkpoint restored, all references reconciled; missing/corrupt restored objects moved to QUARANTINED in the disposable database. Finding: the checkpoint register cannot be certified solely by the PITR-recovered database. No backup product, WAL/PITR architecture, RPO/RTO or schema selected.
- No existing Lab data, service, configuration or package changed; `DECISION_LOG.md` unchanged; R20 gate status is for ChatGPT/Owner to change after independent review.

Proposed `NEXT_ACTIONS.md` change: item 61 status becomes "EXECUTED — Claude evidence returned on the R21 task branch; awaiting independent review. Power-loss durability and data-volume-device-specific proof remain NOT VERIFIED."
