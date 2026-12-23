# V3-RESEARCH-ARCH-001-R17 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R17
**Execution status:** COMPLETE WITH DEVIATIONS (see Interpretation notes: only the observation chain was traced end to end)
**Date:** 2026-12-23

## Interpretation notes

- Owner message gave the task title/summary; the task text was read from Channel A on the branch `review/V3-RESEARCH-ARCH-001-R17-postgres-artifact-reuse`. Execution base and HEAD before writing: `402af0b21e5b4ce56aa5f34bf75a0337183df6bc`. The task names no task branch; the work is published on `task/V3-RESEARCH-ARCH-001-R17-postgres-artifact-reuse`, created from that HEAD.
- Acceptance criterion 3 asks for at least one traced path: done for the observation chain (feature-store producer → Feather artifact → observation consumer → database progress and events). The other store consumers were identified by file name only; their reuse behavior was **not traced**.
- The task asks for catalog metadata and sanitized row counts "only if cheaply available and explicitly safe". Only planner estimates were taken (no COUNT). They are reported as estimates; many are 0, which is not evidence of emptiness.
- Withheld under PISHADOW_V3.md §6: hosts, addresses, account names, absolute paths, connection details. The bulk data area is labelled `<DATA_ROOT>`. The platform tree is not published.
- The V3 recommendation is unchanged in direction: separate Research State Store (PostgreSQL, DL-033) plus separately managed derived artifacts; Ledger v3 unchanged.

## Changes made

Two new files, documentation only:
- `reviews/V3-RESEARCH-ARCH-001-R17-V2-POSTGRES-ARTIFACT-REUSE.md` — sanitized evidence report and V2-to-V3 reuse map.
- this report.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R17-V2-POSTGRES-ARTIFACT-REUSE.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R17-REPORT.md
```

## Commit SHA

A report cannot contain the SHA of the commit that contains it. Both files are in one commit; the SHA is given in the Owner message and by `git log -1`.

## Key findings (detail in the evidence report)

1. Engine: PostgreSQL 18.7 (server version setting). Schemas `main` and `evidence`; 39 base tables and 4 views.
2. **PostgreSQL stores metadata, derived rows and version labels only. No column anywhere is a content hash, checksum, artifact reference or manifest.** File links are at most a path string inside a JSON field.
3. Bulk artifacts: one Feather file per symbol (375) in a flat store; raw Parquet per primitive/month/symbol; JSON backfill manifests. The store file header carries no version, spec or input identity.
4. Producer/consumer trace: the feature builder extends a store file incrementally by last persisted date, rebuilds on column-name change or resumed trading, writes via temporary file and rename. The observation worker skips a symbol when the store's last bar is not after its database watermark, keyed by (symbol, detector version, parameters version); events, aggregates and watermark are written in one transaction.
5. Real content-derived identities exist in two places only: `parameters_version` (SHA-256 prefix of canonical parameters) and `appearance_key` (SHA-256 of phenomenon and periods, statistics excluded).
6. Gaps against R16: no artifact content hash, no producer-version record inside the artifact, no read-time compatibility check against producer version or spec, time-only watermark, `ON CONFLICT DO NOTHING` that keeps results from an older producer, artifact generations kept as sibling directories only.
7. DL-020 and DL-027 are preserved: no V2 reader, worker or runtime component is proposed for migration; collectors remain eligible only when a concrete V3 dependency exists.

## Tests and their actual results

**NOT RUN.** No metadata query is treated as a test.

## Evidence (actually performed, all read-only)

- Verified git base/HEAD, remote refs of `development/v3-build` and `main` unchanged (see Owner message for values).
- On Lab, via the bridge as an unprivileged user: `show server_version`; catalog queries on schemas, tables (with planner estimates), columns, constraints, indexes, and trigger names of one table; `ls`, `wc -l`, `grep`, `sed -n` and `find` on code and directory names; a header-only Arrow schema read of one store file; key-name reads of one JSON sidecar and one JSON contract file. Privileged database access was refused by the system (no password-less elevation) and was not worked around. No INSERT, UPDATE, DELETE, DDL, process start or file write was issued on Lab.
- Local: privacy scan of both new files (clean), `git diff --cached` review.

## Discovered defects

(V2 observations, not V3 changes; no V2 action proposed.)
- D1: the observation consumer does not detect a rewritten store (time-only watermark; event key excludes producer versions).
- D2: the builder's version constant is not persisted with the artifact.
- D3: a value-semantics change without a column change relies on an operator-triggered rebuild (per a code comment; no enforcement found in `build_symbol`).
- Not new, out of scope: hook `maxsplit` warning, DL-029 absent from the decision log.

## Outstanding risks

- Reuse behavior of the other store consumers is unverified; conclusions are limited to the traced chain.
- Contents of JSON reference columns and true row counts were not examined; the legacy sidecar's producer is unknown.
- Copying the V2 pattern as-is would carry stale-reuse and non-portable-reference risks listed in the evidence report §9.

## Recommended next step

Draft, for Owner review, a logical artifact-identity and compatibility contract under R16/DL-033 (identity fields, exact-match reuse rule, invalidation rules), as logical records only: no schema, storage layout or code.

*Execution statement: read-only. No write to Lab, PostgreSQL, filesystem, services, queues or caches; no market, trade, position or account data read; no credentials or connection strings read; no external retrieval; no code, schema or test created or run.*
