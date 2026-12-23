# V3-RESEARCH-ARCH-001-R27 — Independent Review

**Review date:** 2026-12-23  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R27-candidate-c-minimal-hardening`  
**Execution commit:** `2b9066a6967586b5bb988d3a41ab667e04f2595b`  
**Execution base:** `5189202c44cdb0a2fa34fb21ed2173a9b199fe70`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R27-independent-review`

## 1. Verdict

**PASS WITH LIMITATIONS.**

R27 satisfies the bounded task at report level. The repository comparison from the stated execution base to the execution commit shows exactly one added path: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R27-REPORT.md` (94 lines). No existing repository source, state or decision file was changed by the execution commit.

The report's results are accepted **as reported**, not independently rerun. The scratch harness and raw machine-readable outputs were intentionally not published and were not available for independent code-level or raw-result inspection.

R27 provides evidence for the narrow filename-identity correction and descriptive synthetic scaling measurements. It does **not** select Candidate C, approve a physical journal, establish a storage capacity, or resolve Owner-reserved policy/risk questions.

## 2. Scope and repository verification

- The task required one new scratch directory, a synthetic re-authored Candidate C harness, full SHA-256 operation-ID digest filenames, bounded regression tests, and measurements at 200/500/1,000 commits.
- GitHub comparison `5189202c44cdb0a2fa34fb21ed2173a9b199fe70...2b9066a6967586b5bb988d3a41ab667e04f2595b` reports one commit ahead, zero behind, and exactly one added file: the 94-line Channel B report.
- The report states that the R26 scratch prototype was not read or reused and that only the report was published. These Lab containment and non-reuse statements are Claude's declarations; they were not independently observed.
- No tests were rerun by this review. No access to Lab, scratch files, raw outputs, databases, runtime or Production was used.

## 3. Group A — filename identity

**PASS AS REPORTED.**

The report describes candidate filenames as `<parent64>.<opdigest64>.cand`, with the complete 64-hex SHA-256(operation ID) digest. A deterministic fixture with two distinct digests sharing the first 16 hex characters reportedly produced distinct candidate filenames and independent publication/adoption behavior. The shortened 16-hex demonstration reportedly collided as expected.

The conclusion is appropriately narrow: the implementation no longer truncates the operation digest in filename construction. It does not claim cryptographic collision impossibility. Same-operation idempotency and different-payload conflict behavior are reported preserved.

Limitation: without the harness, this reviewer cannot inspect whether every path that constructs or resolves candidate names consistently uses the full digest, or independently reproduce the fixture.

## 4. Group B — Candidate C regression

**PASS AS REPORTED.**

Reported results:
- 20 rounds × 6 contenders: exactly one winner per parent in all 20 rounds;
- 100 stale rejections and 100 retained stale orphan candidates, with no reported byte changes;
- a published orphan did not block a different operation;
- stale parent and stale epoch inputs were rejected;
- the derived index was rebuilt byte-for-byte from the verified chain and did not control commit decisions.

These results meet the bounded R27 regression criteria as reported. They do not independently establish multi-host fencing, power-loss durability, or behavior beyond the tested single-host `flock` model.

## 5. Group C — storage and verification measurements

**PASS AS REPORTED; DESCRIPTIVE ONLY.**

The report's arithmetic is internally consistent:

| Commits | Committed | Orphans | Total candidates | Allocated bytes |
|---:|---:|---:|---:|---:|
| 200 | 200 | 1,000 | 1,200 | 4,915,200 |
| 500 | 500 | 2,500 | 3,000 | 12,288,000 |
| 1,000 | 1,000 | 5,000 | 6,000 | 24,576,000 |

Allocated bytes equal 4,096 bytes per candidate at each checkpoint. Apparent file bytes and index bytes are reported separately in the Channel B report. This distinction is important: allocated space is dominated by one filesystem block per small synthetic candidate and is not a forecast for actual research artifacts.

At 1,000 commits, reported median full verification including orphan inventory is 216.5 ms; chain-only verification is 38.5 ms, a ratio of approximately **5.62×**. The report states that each verification timing is the median of five repetitions with a warm page cache. Commit latency is measured separately, with one sample per commit; cumulative median/p95 through 1,000 commits is 126.72/232.53 ms. The rolling-window statistics are also disclosed.

The measurements support only this observation: in this harness, scanning retained orphans adds measurable work, and full verification/commit latency grows with retained file count. They do not establish an operational capacity limit, a required cleanup threshold, or a retention period.

No comparison with R24/R26 is made, correctly, because the harness/workload differ. Cold-cache, larger payload, more than 1,000 commits, device-level durability and multi-host behavior remain unmeasured.

## 6. Findings and limitations

1. **No technical deviation identified in the report.** All 14 reported cases passed, and the repository diff matches the task's one-report deliverable.
2. **Evidence provenance limitation.** Lab environment, scratch containment, privacy scan, command execution and test outcomes are accepted from Claude's report; raw artifacts were not available to independently verify.
3. **Scaling limitation.** The workload is synthetic, uses small payloads, one host, warm cache and one run. Its byte counts must not be used as a real storage-capacity estimate.
4. **Verification cost.** The current prototype's full commit path scans the retained orphan inventory as well as the committed chain. The measured 5.62× full-vs-chain verification difference at 1,000 commits is a useful diagnostic, not yet proof that an optimization layer is required.
5. **Policy remains open.** No orphan retention/collection policy, retry fairness/liveness policy, head-anchor failure domain, capacity threshold or RPO/RTO was selected.
6. **Architecture remains open.** Candidate C remains NOT SELECTED. No DDL, adapter, production journal writer, deployment or Production activity is approved.

## 7. Disposition and next step

R27 is accepted as **PASS WITH LIMITATIONS**. The narrow full-digest filename correction is justified and should be retained if Candidate C is later taken forward. No extra registry, garbage collector, fairness mechanism, cache, segment or snapshot layer is justified by this report alone.

The next useful step is not to add a performance layer. First, compare the measured synthetic workload with the actual expected checkpoint-journal event volume and artifact-generation patterns in the existing V3 design. Use existing architecture and task records; do not invent a new workload model or new persistent mechanism. If no concrete operational pressure is established, preserve the simple Candidate C shape and leave the orphan inventory behavior unchanged for now.

Owner-reserved questions under DL-035 and the R26 review remain unresolved. Candidate C is still a test candidate, not an accepted physical architecture.
