# V3 Phase 1B, step 1: Registry/Ledger (pure code + append-only store)

Status: implemented and committed to `development/v3-build`. Tests and a measurement harness are present; their execution was not independently re-run in the 2026-12-20 E2-D04 source review. No broker, transport, OS users/groups, systemd, sudoers,
launcher, loader migration or protected-data reads. Old `registry/hypotheses.jsonl`, `registry/access_log.jsonl`, `data_contract/loader.py`,
`access_policy.py`, `registry_contract.py` are unchanged.

## Files
- `data_contract/strict_json.py`: strict JSON (duplicate keys, NaN/Infinity, floats, BOM, depth, size, canonical form).
- `data_contract/ledger_v3.py`: PURE. registry/v3 envelope + hash chain, record validation, claim/experiment state, R1/R2/W1/W2, lease, `find_launch`, `resolve_claim`.
- `data_contract/ledger_store.py`: the only I/O. flock + fsync append, snapshot `(seq, head)`, recovery, DEGRADED.
- `data_contract/test_ledger_v3.py`, `data_contract/measure_ledger_v3.py`.

## Design correction: claim_id (reviewer requirement)
Every claim has a deterministic unique `claim_id = "<experiment_id>/c<N>"` (validated at registration). A request names the claim.
`resolve_claim(state, experiment_id, claim_id, source, op, symbol, start, end, now)` takes `experiment_id` ONLY from
`find_launch(state, unit, invocation_id, now)` (the launch record matched to the OS-attested unit instance), never from the client.
A claim of another experiment and an unknown claim give the same answer (`UNKNOWN_CLAIM`). `claim_id` is not an identity and grants
nothing by itself: source, op, symbol, interval, claim state, lease and R2 are all checked. Overlapping reusable claims (W2) are therefore
selected unambiguously by id (tested with two overlapping Discovery claims with different symbols).

## Record types (rec inside the envelope)
registration, revocation, launch, resume, exposure, close, release. Exact key sets, canonical timestamps, ASCII patterns.
Envelope: `{seq, prev, ts, rec, hash}`, `hash = sha256(canonical({seq,prev,ts,rec}))`, the line must equal its own canonical form.
Genesis: sha256 of the frozen legacy prefix (2086 bytes) when the store is opened with it, otherwise 64 zeros.

## Rules implemented
- R1: a spent-role claim (Validation Holdout, Economic Evaluation, Final Confirmation) is refused if its interval overlaps ANY existing exposure
  (any role, any experiment) or any live spent claim (any source, any experiment). W1: it also may not overlap any other claim of the same experiment.
- R2 (at exposure time): an exposure through a reusable role (Discovery, Strategy Development) overlapping a live spent claim is `HOLDOUT_PERIOD_SPENT`.
- W2: reusable claims may overlap each other. Discovery/Strategy Development exposures permanently contaminate their intervals.
- Claim: DECLARED -> RESERVED (launch/resume) -> CONSUMED (first exposure of a spent role; terminal, never reverts) | RELEASED (release, revoke, complete close, no exposure).
- Experiment: REGISTERED -> RUNNING -> CLOSED_COMPLETE (terminal) | CLOSED_ABORTED -> (resume) RUNNING | REVOKED. Expiry and lease lapse are evaluated lazily from `now`
  (`EXPIRED`, `LEASE_LAPSED`); they never rewrite a CONSUMED claim. A lapsed reservation without exposure still blocks the period (only release/revoke/expiry free it).
- Lease: `lease_expires = ts + min(max_lease_s, time to registration expiry)`, fixed, no renewal; the record must carry exactly that value.
- Exposure coalescing (`Ledger.expose`): the full interval is validated; only sub-intervals not yet exposed through that claim are written.
- Access matrix, Bot Factory `conformance` purpose and the quotes manual lock are reused from `registry_contract` (Phase 1A).

## Store guarantees
Single logical writer per append (exclusive flock, re-sync from disk, validate against fresh state, write one canonical line, fsync, then update memory
and return the head). Round-2 review fixes:
- **Append == replay size (invariant: every successfully written record can be replayed).** One limit, `MAX_LINE_BYTES` = 1 MiB including the newline, enforced in
  `encode_line` BEFORE any byte is written and used by `parse_line`. A formally valid but larger registration (16 claims x 4 grants x 2000 symbols is about 3 MB) is refused
  with `RECORD_TOO_LARGE`; the file is untouched. Boundary tested (largest accepted record replays; +1 symbol refused; formal maximum refused).
- **Persistent intent-marker protocol (F2, round 3: write-AHEAD).** Before the first ledger byte of ANY append the store creates `<path>.uncertain` with the full intent
  (seq, old offset/head, sha256+length of the line, ts) and does write-all + fsync(marker) + fsync(directory). If any of that fails the append does NOT start (marker renamed
  to `.uncertain.aborted.<ns>`, handle degraded). Only after the ledger fsync succeeds the marker is removed (unlink + fsync dir). So no ledger byte can exist without a durable marker,
  whether the process fails, is killed or the disk errors at any step. While a marker exists every new handle, every other process (checked INSIDE the flock) and `load_state`
  (SHARED flock, marker checked inside it, so it waits for an in-flight append and can never snapshot mid-append) raise `LedgerDegraded`. Only the explicit operator call
  `recover_uncertain()` clears it, and only if the file proves the old head (`ABSENT`; a partial tail is quarantined first) or ends exactly with the attempted line (`LANDED`).
  **Positive proof or nothing (round 4):** the marker is validated strictly (canonical JSON, exact keys, `seq`/`old_offset`/`line_len` in range, `old_head`/`line_sha256` lowercase hex64,
  canonical `ts`). An invalid, incomplete or unreadable marker is NEVER evidence (it may belong to an append that did land): `recover_uncertain()` raises `LedgerDegraded` and changes nothing;
  marker bytes, ledger bytes and the directory stay as they are for operator inspection (a process killed while writing the marker therefore needs a manual operator step).
  `ABSENT` needs: chain ends at `seq-1`, the old head and `old_offset` (end of the last complete line), and any trailing bytes are shorter than `line_len` AND are an exact
  prefix of the intended line (`tail == intended_line[:len(tail)]`; round 5). The marker therefore carries the intended line itself (`line_b64`, base64; validated against `line_len` and
  `line_sha256`). Marker size bound: base64 of at most `MAX_LINE_BYTES` (1 MiB) is ~1.4 MiB + ~250 B metadata; `MARKER_MAX_BYTES` = 2 MiB. A tail that is not such a prefix (flipped first/middle/last
  byte, foreign bytes of the right length, tail >= line_len) leaves the ledger DEGRADED with marker and ledger byte-identical; only a proven prefix is quarantined, then truncated.
  Round 6: the decoded `line_b64` must itself be a valid canonical envelope (`lv.parse_line`, own hash verified) whose `seq`, `prev` and `ts` equal the marker metadata; otherwise the ledger stays DEGRADED.
  The marker file size is checked against `MARKER_MAX_BYTES` before the file is read, so an oversized marker is refused without being loaded. The marker costs one extra
  ~1.33x line-size write+fsync per append.
  `LANDED` needs: no trailing bytes; the last envelope is exactly `seq` with `prev == old_head`, `hash == head`, `ts == marker ts`, starts at `old_offset`, is `line_len` bytes and hashes to `line_sha256`.
  Anything else stays degraded.
  Resolved markers are kept as evidence (`.uncertain.resolved.<ns>`); the normal success path removes its own marker. If the append is durable but the marker removal fails, the
  committed envelope is returned and the handle degrades (restart then needs `recover_uncertain()` -> `LANDED`).
  Cost: marker create + 2 fsyncs + unlink + dir fsync per append (see measurements).
- **Quarantine evidence:** the incomplete tail is fully written (write-all loop, short writes handled) and fsynced, with the directory, BEFORE the original is truncated; any failure
  leaves the original tail untouched and degrades.
- **Liveness:** a `pwrite` that makes no progress (<= 0) is a write failure, never an endless loop (tests run under an alarm).
- **`expose()`** validates every generated record (corr_ids against state and each other, rules, size) before the first append; a collision writes nothing.
- **strict_json** rejects lone UTF-16 surrogates in keys and values (parse and canonical); valid surrogate pairs and escaped separators are covered by tests.
A COMPLETE line that fails parse/hash/chain/rules is never repaired: `LedgerDegraded`. File replaced, removed or shrunk while open: `LedgerDegraded`.
`load_state` is a read-only snapshot: it takes a shared `flock`, checks the uncertain-write marker while holding the lock, and writes no ledger data.

## Measurements (see `measure_ledger_v3.py`; `LEDGER_MEASURE_DIR` selects the filesystem)
- 8 processes x 25 racing registrations for ONE interval across 4 sources: 1 winner, 199 `HOLDOUT_CONFLICT`, 0 other; 160/160 disjoint registrations succeed; chain contiguous and valid.
- Real disk (ext4 on NVMe, with the marker protocol): single-writer append p50 5.4 ms, p95 5.9 ms, max 16.8 ms (tmpfs: 0.3 ms); 8 processes: 140 appends/s, still 1 winner / 199 conflicts, 160/160 disjoint, chain valid.
- Process kill (`os._exit(137)` in a child) at 8 points (marker empty / partial -> DEGRADED, untouched, manual operator step; marker complete but unsynced, before first byte, partial append, full append before fsync, after fsync before marker removal, after unlink before dir fsync): in every case a new process refuses (or finds a certain state), `recover_uncertain()` returns the proven ABSENT/LANDED, nothing of an ABSENT attempt stays in the ledger.
- Crash recovery: last frame cut at all 783 byte offsets: 0 wrong states (state = previous head, file = previous bytes, tail quarantined).
- Replay of 1000 records (787 KB): about 0.4-0.5 s.
- Size invariant (symbols of 9 characters): limit 1 048 576 B; largest accepted registration 86 960 symbols = 1 048 567 B; one more symbol is refused; the formal maximum (64 grants x 2000 symbols) would be 1.54 MB here (about 2.95 MB with 20-character symbols) and is refused.

## Remaining limitations (not solved here)
- Process kill is covered; loss of power and OS fsync-error semantics are not simulated: recovery trusts what the OS shows after restart.
- `recover_uncertain()` is an operator action; who may run it and how it is audited belongs to the broker phase.
- Source semantics are NOT encoded: time unit (ms vs us) and meaning of `open_time`/`calc_time`/`timestamp`, event vs availability time, interval alignment.
  They must be proven through the loader on pre-2026-08 months before the source contract is locked and before any real filtering.
- Registry v3 is not connected to `access_policy.py` (Phase 1A, v2 records) or to anything at runtime. The ledger authenticates nothing by itself: identity comes from the broker (later phase).
- No `waiver` record type (consumed -> reusable-contaminated) yet; admin API, audit log and broker ordering are later phases.
- The ledger file is protected only by OS permissions (later phase). A root-equivalent user (the Lab service account is in sudo/lxd) can rewrite it; the chain gives detection, not prevention.
- Per-append cost is O(claims) for conflict checks (fine at this scale; measured above).
- Symbol grants are explicit lists; the link to the point-in-time universe is not defined yet.
