# V3-RESEARCH-ARCH-001-R17 — independent review

**Date:** 2026-12-23  
**Reviewer:** ChatGPT  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Scope and evidence

Reviewed the R17 Channel A task, Channel B report, sanitized evidence report, and governing DL-020, DL-027, DL-032 and DL-033.

Compared the R17 task branch against its stated execution base `402af0b21e5b4ce56aa5f34bf75a0337183df6bc`. The branch contains exactly two added files: the evidence report and the Channel B report.

The report consistently states that inspection was read-only, tests were NOT RUN, no business/market rows or secrets were read, privileged access was not bypassed, and no Lab/runtime/Production writes occurred. These are implementer-reported actions; this documentary review cannot independently attest to Lab command execution.

## 2. Findings

### R17-R01 — PASS: database versus artifact boundary
The report distinguishes PostgreSQL metadata, derived rows and version labels from file contents. It records that the catalog column-name scan found no artifact/hash/manifest columns and does not claim that V2 had a complete artifact catalog. A JSON path reference is correctly distinguished from stable content-addressed identity.

### R17-R02 — PASS: producer → artifact → consumer trace
The observation chain is traced from `build_symbol` through the Feather store file to `observation_worker`, including the time watermark and the transaction writing events, aggregates and progress. Conclusions are explicitly limited to this chain.

### R17-R03 — PASS: reuse and invalidation weaknesses
The report separates observed incremental reuse from missing compatibility guarantees. It identifies column-name-only rebuild detection, absent persisted builder identity, time-only consumer watermarking, no content hash and stale-result retention risk. Direct observations are distinguished from inferences.

### R17-R04 — PASS: V2 migration restrictions
No V2 reader, worker, feature builder or downstream runtime component is proposed for migration. The old implementation is treated as evidence and reusable design lessons only. DL-020 and DL-027 are preserved; PostgreSQL and separate artifact direction remain within DL-033; Ledger v3 remains unchanged under DL-032.

### R17-R05 — LIMITATION: Lab evidence not independently reproduced
The reviewer did not access Lab or the V2 runtime. PostgreSQL 18.7, table counts, file counts, catalog scan and source-code behavior are accepted as Claude's reported observations, not independently re-measured facts. The report names inspected surfaces and read-only methods sufficiently for a later authorized reproducibility check if needed.

### R17-R06 — LIMITATION: partial consumer coverage
Only the observation chain was traced end to end. Other consumers, legacy sidecar producer, fsync durability, concurrent builder/consumer behavior and `public` schema contents remain unknown or unverified. The report correctly preserves these limitations.

### R17-R07 — PASS: no overclaim that V2 solved artifact reuse
The report recognizes the useful incremental producer/consumer pattern while identifying incomplete artifact identity and compatibility controls. It does not recommend copying V2's time-only watermark or path-based JSON references as V3's contract.

## 3. Guardrails for the next design

- Do not use a file path, filename, last timestamp or row count as artifact identity.
- Do not treat producer version labels or schema/column equality alone as semantic compatibility.
- Do not silently accept same-key/different-content writes or preserve old results after input/spec/code identity changes.
- Do not infer reuse behavior of untraced V2 consumers.
- Hashes establish content identity/integrity, not scientific validity.
- Keep the logical contract neutral about file format, filesystem/object store, PostgreSQL schema and physical layout.

## 4. Review conclusion

**PASS WITH LIMITATIONS.** R17 meets its documentary acceptance criteria within the stated read-only scope. Its strongest result is not that V2 had a complete reusable-artifact system; it did not. V2 demonstrates an incremental producer/consumer pattern while exposing why V3 needs explicit artifact identity and compatibility semantics.

Next bounded action: define the logical artifact identity, compatibility, reuse and invalidation contract under R16/DL-033. The contract must be format- and storage-layout-neutral and must not implement or migrate V2 components.

## 5. Review limitations

No Lab or V2 runtime access; no PostgreSQL queries; no raw market data or artifact contents; no tests, benchmarks or runtime experiments; no changes to main, development/v3-build, V2, Lab or Production.