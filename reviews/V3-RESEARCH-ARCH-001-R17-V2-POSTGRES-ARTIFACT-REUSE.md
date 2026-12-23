# V3-RESEARCH-ARCH-001-R17 — V2 PostgreSQL and reusable artifact flow: sanitized evidence report and V2-to-V3 reuse map

**Date:** 2026-12-23
**Status:** evidence report (read-only inspection). It is not a design approval, not a schema, and does not change any Owner decision.
**Governing decisions (unchanged):** DL-020, DL-027, DL-032, DL-033, DL-030, DL-031.

## 1. Method, scope and redaction

- Evidence source: the V2 platform on the Lab machine, inspected **read-only**: source text of the V2 workers, the PostgreSQL system catalog (names, types, constraints, indexes, planner row estimates), and file-store metadata (directory listings, file counts, Arrow schema header of one store file, key names of small JSON sidecars). GitHub text and memory were not used as proof of Lab state.
- Not done: no SELECT of any business or market row; no table contents, no file contents, no connection string, credential or account name read or published; no collector, worker, job, replay or scan run; no write of any kind to the database, filesystem, services or configuration.
- Redaction (PISHADOW_V3.md §6): host names, addresses, account names, absolute paths and connection details are withheld. Logical labels are used: `<DATA_ROOT>` for the bulk data area, `<V2_PLATFORM>` for the V2 code tree. Table, column, schema, class and function names are published because they are code/catalog identifiers; the V2 code is not published, and no code is copied beyond the short names quoted.
- Database engine and version (directly verified by the server's own version setting): **PostgreSQL 18.7**.
- Evidence class labels: **VERIFIED** (observed in this inspection, with the surface named), **NOT VERIFIED**, **UNKNOWN**, **INFERENCE** (reasoning from verified facts).

## 2. Inspected surfaces

1. PostgreSQL catalog of the single V2 research database: schemas, tables/views, columns, constraints, indexes, triggers on one table, planner row estimates (`reltuples`, an estimate, not a count).
2. V2 code symbols (read as text): `v2_feature_builder` (`build_symbol`, `_atomic_write`, `_store_columns`, `_truncate_store`, `symbol_freshness`, `select_symbols`, `run_all`, `FEATURE_BUILDER_VERSION`), `feature_contract`, `frozen_tail`, `observation_worker` (`scan_symbol_observations`, `write_detection`, `_processed_through`, `STORE_VERSION`, `DETECTOR_VERSION`), `observation_detectors` (parameters version), `phenomenon_appearance` (`appearance_key`, `record_appearance`), and the SQL migration files at the platform root (38 files).
3. File stores under `<DATA_ROOT>`: directory structure and counts; the Arrow schema header (column names, metadata keys) of one feature-store file; key names (not values) of one legacy JSON sidecar and of the split-contract file.

## 3. What PostgreSQL holds (VERIFIED, catalog)

- Schemas: `main` (operational) and `evidence`; `public` also exists (its objects were not enumerated). In `main` and `evidence` together: **39 base tables and 4 views** (`v_pipeline_funnel`, `v_research_space`, `v_factory_feedback`, `v_knowledge_convergence`).
- Logical responsibilities, from table and column names plus the code read for two of them (others are INFERENCE from names only):

| Responsibility | Tables (logical) | Basis |
|---|---|---|
| Collection state | `collector_checkpoint` (unique per primitive and symbol: last data timestamp, last aggregate id, error count) | catalog |
| Observation layer | `market_observation` (events with `measurements` and `source_ref` JSON, detector/parameters/store version columns), `observation_aggregate`, `observation_progress` | catalog + code |
| Phenomenon and discovery | `market_phenomenon`, `market_phenomenon_version` (definition JSON per version), `phenomenon_appearance`, `phenomenon_queue`, `phenomenon_validation` | catalog |
| Research workflow | `research_question`, `research_question_queue`, `hypothesis`, `hypothesis_queue`, `relationship_status`, `strategy`, `strategy_queue`, `strategy_version_snapshot`, `exit_research`, `position_behavior*` | catalog (names) |
| Evaluation | `calibration_queue/result`, `historical_trade`, `historical_trade_leg`, `shadow_trade`, `monetization_result`, `evidence_triage`, `triage_queue` | catalog (names) |
| Immutable evidence | `evidence.evidence`, `evidence.live_result`, `evidence.verdict_v3`, `evidence.verdict_family_v3` | catalog; two triggers on `evidence.evidence` named for blocking update and delete |
| Candidates and recommendations | `bot_candidate`, `bot_candidate_queue`, `lab_recommendation`, `pipeline_snapshot` | catalog (names) |
| Liveness | `worker_heartbeat` (executor version); queue tables carry `attempt_count` and `completed_at` | catalog |

- Scale (planner estimates only, not counts): about 11.3 million estimated rows for `market_observation`, about 3.8 thousand for `collector_checkpoint`, a few thousand for phenomenon, appearance, validation and shadow tables; **many tables estimate 0**. The estimate is 0 for tables never analyzed as well as for empty ones, and a reset run identifier column exists on some tables, so **whether those tables are empty is NOT VERIFIED** and no conclusion is drawn.

## 4. What PostgreSQL does NOT hold (VERIFIED, catalog scan of column names)

A scan of all columns in both schemas for names matching hash, sha, digest, checksum, fingerprint, path, uri, file, artifact, manifest, version, config, git and status returned **no hash, checksum, digest, artifact or manifest column anywhere**. File-related fields are:
- `phenomenon_validation.source_file` (text) and `source_commit` (text): provenance notes for a document/commit, not a reference to a computed artifact (the code that sets `source_file` was not found in the worker sources searched; **its use is NOT VERIFIED**);
- `market_observation.source_ref` (JSON): per code, an object carrying the Feather file path used (an absolute path in V2) and the feature name; the JSON contents in the database were not read;
- `evidence.evidence.raw_data_ref` (JSON) and `method` (JSON): contents NOT inspected.

Consequence (VERIFIED for the catalog): **PostgreSQL in V2 stores metadata, derived result rows and version labels; it stores neither file contents nor content hashes of file artifacts nor an artifact catalog.** The link from a row to a file is, at best, a path string inside a JSON field.

## 5. File artifacts (VERIFIED, metadata only)

- **Feature store (derived artifact).** One Feather (Arrow IPC) file per symbol in a flat directory (375 files at inspection). The one file whose header was read had 156 columns, one record batch, and a single schema-metadata key written by the dataframe library; **no version, builder identity, input hash or spec identifier is stored in the file header**. The active store directory has no sidecar or manifest files (listing).
- **Raw primitives (source artifacts).** Parquet files laid out per primitive, month and symbol (`raw/<primitive>/<YYYY-MM>/<SYMBOL>.parquet`); separate subdirectories hold backfill manifests (JSON files named by operation and epoch time) and coverage directories. Their contents were not opened.
- **Legacy sidecar.** A pre-reset snapshot directory of an earlier store generation holds per-symbol JSON sidecars with the keys `base_hash`, `enrichment_hash`, `n_rows`, `last_updated`. A search of the V2 source (Python and shell) found **no code that writes or reads them**; **their producer is UNKNOWN** and they are not part of the active store.
- **Split contract.** A small JSON file with keys `contract`, `train_end_ts`, `test_start_ts`, `embargo`, `basis`, `locked_at`, `decision`, `note` (values not read).
- **Copies by directory naming.** At least nine sibling directories next to the active store carry names of backups, pilots, pre-reset or pre-migration snapshots of the feature store. No registry of these in PostgreSQL was found. **INFERENCE:** artifact versioning in V2 was done by copying and renaming directories.

## 6. Traced path: producer → persisted artifact → consumer (VERIFIED from code)

**Producer — `v2_feature_builder.build_symbol` (builder version label `feature_builder_v2.5`):**
1. Reads the symbol's OHLCV Feather and the per-month Parquet primitives; applies a frozen-tail policy (`frozen_tail_v1`, a pure function that trims a trailing run of at least 96 zero-volume bars).
2. Determines the last persisted timestamp of the existing store file (reads only the date column).
3. **Reuse rule:** features are causal, so only rows after the last persisted bar are computed and appended (duplicates dropped on date). Otherwise recompute is triggered by exactly three conditions: (a) the store extends past the last real bar (truncate); (b) the builder now produces columns the store file lacks (`schema_changed` → full rebuild; the check compares **column names only**); (c) trading resumed after a frozen run (full rebuild).
4. **Write:** `_atomic_write` writes a temporary file next to the target and renames it over the target. Durability flushes (fsync) were **not observed** in that function and are NOT VERIFIED.
5. **Territory:** the symbol list is the manifest intersected with the available OHLCV files; an empty result is an explicit error.

**Consumer — `observation_worker.scan_symbol_observations`:**
1. Reads the symbol's store file; takes `last_bar`.
2. Reads `observation_progress.processed_through` for the key (symbol, `detector_version`, `parameters_version`).
3. **If `last_bar <= processed_through`: returns without computing — the existing result is reused.** Otherwise it detects only after that watermark and, in **one database transaction**, inserts events, upserts aggregates and advances the watermark (`write_detection`).
4. Event insert is idempotent: unique key (symbol, timestamp, observation type, feature name, parameters version) with `ON CONFLICT DO NOTHING`.
5. `parameters_version` is a **content hash**: the first 12 hex characters of SHA-256 over the canonical (sorted) JSON of the parameters excluding that key. `DETECTOR_VERSION` and `STORE_VERSION` are string constants in the code; every event row records the detector, parameters and store versions.

**Second pattern — `phenomenon_appearance.appearance_key`:** a SHA-256 over the phenomenon id and the per-symbol periods, with statistics deliberately excluded (stated rationale: they can be recomputed); `UNIQUE (phenomenon_id, appearance_key)` and `ON CONFLICT DO NOTHING` make recording idempotent. This is a content-derived identity with an explicit rule about what is part of the identity.

## 7. Reuse semantics actually present, and what is absent (VERIFIED unless noted)

| Question | V2 behavior |
|---|---|
| Artifact identity | the file name = symbol; **no** content hash, no input hash, no spec id in the file or in PostgreSQL |
| Compatible with current inputs? | only through the last-persisted-date comparison (time coverage) and a column-name comparison; no comparison of input data versions or hashes |
| Compatible with current code/spec? | **not enforced.** The builder version constant appears in code comments and in the run summary returned to the caller; it is **not written into the store file or into PostgreSQL by the builder**. A comment in the builder says a value-semantics change with unchanged columns requires a full recompute of the store; **no mechanism that enforces this was found in `build_symbol`** (the recompute is, by evidence, an operator action) |
| Consumer checks producer version? | **no.** The consumer's `STORE_VERSION` is its own hard-coded constant; tests assert the two constants are equal; the file is not checked against it |
| Consumer reuse test | time watermark only, per (symbol, detector version, parameters version) |
| Staleness after the producer rewrites history | **not detected by the consumer** (INFERENCE from code): the watermark advances by time, and the event key excludes detector and store versions with `DO NOTHING`, so events written from an older store generation persist if a rebuild changes already-processed values |
| Completeness/status | per-symbol freshness states exist in the builder (`ok`, `frozen_tail`, `unreconciled_tail`, `stale_store`, `stale_source`, `all_frozen`, `missing_store`, `missing_historical`), computed from file dates, not persisted |
| Time range | implicit in the file's date column; recorded for evidence rows (`time_range_from/to`) |
| Content hash | none in the active path (the parameters hash and appearance-key hash are the only content-derived identities found) |
| Failure handling | an exception per symbol is logged and counted; an explicit status per symbol; temp-file cleanup on write failure |
| Queue liveness | `attempt_count`, `completed_at` columns and a heartbeat table (names verified; their use was not traced) |

## 8. V2 → V3 map under DL-020 and DL-027

- **Excluded by DL-020, not to be migrated, evidence/lessons only:** the feature builder, feature contract, frozen-tail module, all observation/discovery/validation/strategy/economic/candidate/recommendation workers, the feature-store readers, the dashboard and the V2 database schema as such.
- **Eligible later only under DL-027 (a concrete V3 dependency must exist first):** reviewed and adapted collectors (the collector adapters and the `collector_checkpoint` concept). Nothing here establishes such a dependency.
- **Concepts that may inform a V3 design (not code, not migration):**
  1. a content-derived parameter/spec identity (hash of canonical serialization) as the part of a key (observed: `parameters_version`);
  2. identity that excludes recomputable statistics, with the rule written down (observed: `appearance_key`);
  3. idempotent insert on a natural unique key (observed in two places);
  4. event rows, aggregates and progress watermark advanced in **one transaction** (observed);
  5. write to a temporary name and rename for file artifacts (observed; durability not verified);
  6. database-level immutability for evidence (observed: update/delete blocking triggers on the evidence table);
  7. every output row records the versions of the producing component (observed columns).
- **Concepts V2 lacked, which the V3 contract (R16 invariants 3, 4, 9) already names:** persisted artifact identity with content hash and input/spec/code identity, a compatibility check at read time, a producer-version record inside or next to the artifact, and a catalog tying artifacts to lineage.

## 9. Comparison with the V3 R16 logical contract

- R16 invariant 3 (content identity by canonical hash), 4 (idempotency key; same key with different payload is a hard conflict), 5 (atomicity), 7 (explicit lifecycle), 8 (lineage completeness) and 9 (compute once, persist once, reuse downstream): V2 realizes idempotency (as `DO NOTHING`, **not** as a conflict on differing payload), transactional atomicity for observation rows, and a compute-once pattern for time-extended features. It does **not** realize hash-bound artifact identity, compatibility checking against producer version/spec, or reference from database rows to artifacts by stable id.
- R16 §7's SQLite recommendation is superseded by DL-033; this report neither supports nor opposes any engine choice beyond observing that V2 combined PostgreSQL metadata and file artifacts without a database artifact catalog.
- Risks if the V2 pattern were copied as-is: stale reuse after producer-semantics changes; path strings in JSON as artifact references (not portable, not public-safe); time-only watermarks that cannot detect rewritten history; ON CONFLICT DO NOTHING that silently keeps results from an older producer; sibling directories as the only record of artifact generations.

## 10. Unknowns and limitations

- Row contents, true row counts and the contents of JSON columns were not read (restriction). Planner estimates of 0 are not evidence of emptiness.
- Only one store file header and two JSON key lists were inspected; other store files, the raw Parquet files and the backfill manifests were not opened.
- Producers/consumers other than the observation chain were identified by file name only (the other workers that mention the store); their reuse behavior was **not traced**. A statement about "all V2 consumers" is not supported.
- The producer of the legacy sidecar files, the use of `phenomenon_validation.source_file`, fsync behavior, concurrent builder/consumer interaction, and whether the `public` schema holds objects are NOT VERIFIED.
- The V2 platform tree was read at its current checked-out state (not verified to equal a published commit).

## 11. Recommended next single V3 design action (not implemented here)

Draft, for Owner review, a **logical artifact-identity and compatibility contract** to sit under the R16 contract and DL-033: the minimal set of fields that must define an artifact's full identity (input identity, canonical spec/parameters hash, producing-code identity, time range, completeness status, content hash), the rule that a consumer reads an existing artifact only on exact identity match and otherwise recomputes once and persists once, and the invalidation rules — expressed as logical records only, with no schema, storage layout or code.

## 12. Verification summary

Read-only commands only: catalog queries (schema, table, column, constraint, index, trigger and planner-estimate lookups), the server version setting, directory listings and counts, a header-only Arrow schema read of one file, key-name reads of two JSON files, and text reads of code. No write-capable operation was executed. Tests: NOT RUN.
