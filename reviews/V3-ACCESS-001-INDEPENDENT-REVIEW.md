# V3-ACCESS-001 — Independent review

**Review date:** 2026-12-20  
**Reviewed report commit:** `060af08cafca2d2f4e735c99053d32fcaf39ed0c`  
**Reviewed source ref:** `0c0e7ba505f32c4911dc5fa69b51772fe6581df5`  
**Disposition:** **ACCEPTED — PASS WITH LIMITATIONS**

## Scope and evidence

Reviewed Claude's Channel B report and the exact `data_contract/loader.py` and `data_contract/test_observation_territory.py` at the reported source commit. The report's bounded searches and cited source locations were checked for internal consistency. This was an independent source/report review, not a rerun of Claude's test suite.

## Findings accepted

1. The four data-returning loader paths retain the observation-territory checks before data-file reads. `get_observation_territory()` remains the sole territory authority.
2. The active loader reads the legacy hypothesis-record shape; it does not call `access_policy.decide` and does not consume `registry/v2` or `registry/v3` records.
3. The in-repository registration writer emits the legacy shape. The report's bounded search supports the absence of an in-repository producer for Phase 1A registration/revocation records at the reviewed commit.
4. Wiring Phase 1A policy directly into the current loader is not safe: identity/role inputs and a trusted identity boundary are absent, and the policy intentionally rejects legacy records.
5. The reported `_check` failure mode is credible from the inspected code: it indexes legacy keys on parsed records and can raise before `_deny` logs a denial. The report distinguishes the executed synthetic v2 probes from envelope/parse-error cases inferred by source inspection.

## Limitations

- The 38-test result and supplementary probes are Claude-reported; they were not independently rerun in this review.
- Real registry files are untracked and their contents remain unknown.
- The envelope and malformed-line cases were not executed in the report's probe.
- Search conclusions are bounded to the tracked repository paths and terms described in the report; no Lab, runtime, host or Production environment was inspected.

## Review decision

Accept V3-ACCESS-001 as complete with limitations. The report's recommended V3-ACCESS-002 is a suitably bounded next engineering task: harden the existing legacy `_check` against unparseable or non-legacy registry lines by issuing an explicit logged denial. This does not select an authorization source, add persistence, wire Phase 1A, or resolve any Owner-reserved identity/legacy-migration/source-mapping decision.

The follow-up task must preserve:
- unconditional territory enforcement and its existing order before data reads;
- existing valid legacy-record semantics;
- no data-file access after a malformed/unknown registry record is detected;
- exactly one logged denial for the failed guarded request;
- synthetic temporary-registry tests only.

No code or tests were changed or run by this independent review.
