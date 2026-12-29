# V3-RESEARCH-ARCH-001-R56-C1 — F4 specification DDL erratum proposal (append-only, non-normative)

**Task ID:** V3-RESEARCH-ARCH-001-R56-C1
**Date:** 2026-12-29
**Status: PROPOSED — NOT OWNER-ACCEPTED.** This document is a proposal. It does not modify or supersede the pinned R50-C1 baseline, DL-058, DL-059 or DL-060. No DECISION_LOG entry is made or implied. It takes effect only after a separate explicit Owner acceptance.

## 1. Governance and baseline

| Item | Reference | Status |
|---|---|---|
| Pinned F4 specification | `reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md`, blob `1f02e3888dd561fd379340296e2847f59d50dd1d` | R50-C1 specification, approved by DL-058 (OWNER-ACCEPTED); unchanged by this document |
| Restore-barrier clarification | `reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1.md`, blob `aa18e0b0ead23dc5264064fef6c0684be90bf619` | Accepted by DL-060 (OWNER-ACCEPTED); unchanged; DL-059 remains governing |
| R56 report | `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R56-REPORT.md`, blob `5c9e448cf17d0b6ae71c99110d662a89fbb48aff` | Reported evidence |
| R56 independent review | `reviews/V3-RESEARCH-ARCH-001-R56-INDEPENDENT-REVIEW.md`, review commit `4f9aa794e43eb0fe50b1bfe5e44275e9861af3c0` | Independent review |

Line numbers below refer to the pinned blob. The two defects were found when the DDL was executed for the first time in R56 (one disposable PostgreSQL 18.7 cluster). The R56 fixture generator and fixture are test-only evidence. They are not a normative amendment, and they are not part of this proposal.

## 2. R56-F01 — DDL ordering of `outcome_evidence`

**Observed error (R56, first execution, fixture line 264):** `relation "rss.artifact_generation" does not exist`.

**Cause.** In section 5.4 (fence at lines 642–698) `rss.outcome_evidence` declares foreign keys to `rss.artifact_generation (artifact_generation_id, artifact_key, content_digest)`, which section 6.3 (fence at lines 819–862) creates later. When the fences are run in document order the first foreign key fails.

**Dependencies, from the pinned DDL.**

| Foreign key of `outcome_evidence` | Target | Created at |
|---|---|---|
| `outcome_id` | `rss.research_outcome (outcome_id)` | line 642 fence, before `outcome_evidence` (unchanged) |
| `(outcome_id, spec_id)` | `rss.research_outcome (outcome_id, spec_id)` | same |
| `(artifact_generation_id, artifact_key, content_digest)` | `rss.artifact_generation` | fence 819–862, **after** `outcome_evidence` (defect) |
| `(artifact_key, spec_binding)` and `(artifact_key, spec_id)` | `rss.artifact_publication_slot` | fence at lines 710–749, **after** `outcome_evidence` (defect) |

The slot fence (lines 710–749) also follows the 5.4 fence, so moving `outcome_evidence` to just after the `artifact_generation` block (line 861) satisfies both later targets, because the slot, the generation and `research_outcome` then all exist before the foreign keys are declared.

**Proposed correction.** Keep `research_outcome` (with its index) and `outcome_review` where they are. Move only the unit made of the comment line 669, `CREATE TABLE rss.outcome_evidence` and `CREATE INDEX outcome_evidence_generation_ix` (lines 669–687) to immediately after line 861 (the last index of the `artifact_generation` block), still inside the 6.3 fence. All columns, constraints, foreign-key targets, the index name and the index expression are unchanged.

### 2.1 Original text, lines 642–698 (section 5.4 fence)

```sql
CREATE TABLE rss.research_outcome (
  outcome_id                  uuid              PRIMARY KEY DEFAULT uuidv7(),
  research_attempt_id         uuid              NOT NULL,
  spec_id                     rss.digest_bytes  NOT NULL,
  outcome_type                rss.opaque_ref    NOT NULL,
  outcome_status              text              NOT NULL CHECK (outcome_status IN ('VALID','INVALID','INCONCLUSIVE','FAILED')),   -- P-07
  inferential_stage           rss.opaque_ref,                         -- stage this outcome is evidence for; NULL = not stage-specific (P-27)
  result_values               jsonb             NOT NULL CHECK (jsonb_typeof(result_values) = 'object'),
  uncertainty_summary         jsonb             CHECK (uncertainty_summary IS NULL OR jsonb_typeof(uncertainty_summary) = 'object'),
  units_contract_version      rss.version_label NOT NULL,
  inferential_method_id       rss.opaque_ref,
  inferential_method_version  rss.version_label,
  family_adjustment_ref       rss.opaque_ref,
  validity_status             text              NOT NULL CHECK (validity_status IN ('NOT_ASSESSED','DIAGNOSTIC_ONLY','ASSUMPTIONS_UNRESOLVED','ASSUMPTIONS_DECLARED')),
  assumptions                 jsonb             CHECK (assumptions IS NULL OR jsonb_typeof(assumptions) = 'object'),
  supersedes_outcome_id       uuid,
  created_at                  timestamptz       NOT NULL DEFAULT clock_timestamp(),
  CHECK ((inferential_method_id IS NULL) = (inferential_method_version IS NULL)),
  CHECK (supersedes_outcome_id IS DISTINCT FROM outcome_id),
  UNIQUE (outcome_id, spec_id),
  UNIQUE (supersedes_outcome_id),
  FOREIGN KEY (research_attempt_id, spec_id) REFERENCES rss.research_execution_attempt (research_attempt_id, spec_id),
  FOREIGN KEY (supersedes_outcome_id, spec_id) REFERENCES rss.research_outcome (outcome_id, spec_id)
);
CREATE INDEX research_outcome_attempt_ix ON rss.research_outcome (research_attempt_id);

-- Evidence rows are written ONLY by record_outcome (§7.11 R6) in the outcome's own transaction.
CREATE TABLE rss.outcome_evidence (
  outcome_id              uuid             NOT NULL REFERENCES rss.research_outcome (outcome_id),
  evidence_ordinal        integer          NOT NULL CHECK (evidence_ordinal >= 1),
  evidence_role           rss.opaque_ref   NOT NULL,
  artifact_generation_id  uuid             NOT NULL,
  artifact_key            rss.digest_bytes NOT NULL,
  artifact_content_digest rss.digest_bytes NOT NULL,            -- immutable digest snapshot, verified by FK
  spec_binding            text             NOT NULL CHECK (spec_binding IN ('SPEC_BOUND','SPEC_NOT_APPLICABLE')),
  spec_id                 rss.digest_bytes,                     -- the outcome's SPEC when the evidence kind is SPEC-bound
  PRIMARY KEY (outcome_id, evidence_ordinal),
  CHECK ((spec_binding = 'SPEC_BOUND') = (spec_id IS NOT NULL)),
  FOREIGN KEY (artifact_generation_id, artifact_key, artifact_content_digest)
    REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key, content_digest),
  FOREIGN KEY (outcome_id, spec_id) REFERENCES rss.research_outcome (outcome_id, spec_id),      -- skipped when spec_id IS NULL
  FOREIGN KEY (artifact_key, spec_binding) REFERENCES rss.artifact_publication_slot (artifact_key, spec_binding),
  FOREIGN KEY (artifact_key, spec_id)      REFERENCES rss.artifact_publication_slot (artifact_key, spec_id)   -- skipped when spec_id IS NULL
);
CREATE INDEX outcome_evidence_generation_ix ON rss.outcome_evidence (artifact_generation_id);

CREATE TABLE rss.outcome_review (
  outcome_id    uuid           NOT NULL REFERENCES rss.research_outcome (outcome_id),
  review_seq    integer        NOT NULL CHECK (review_seq >= 1),
  review_state  text           NOT NULL CHECK (review_state IN ('ACCEPTED','REJECTED','CHANGES_REQUESTED')),
  reviewer_ref  rss.opaque_ref NOT NULL,
  reason_code   rss.reason_code,
  recorded_at   timestamptz    NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (outcome_id, review_seq)
);
```

### 2.2 Corrected text, section 5.4 fence (the moved unit and one preceding blank line removed)

```sql
CREATE TABLE rss.research_outcome (
  outcome_id                  uuid              PRIMARY KEY DEFAULT uuidv7(),
  research_attempt_id         uuid              NOT NULL,
  spec_id                     rss.digest_bytes  NOT NULL,
  outcome_type                rss.opaque_ref    NOT NULL,
  outcome_status              text              NOT NULL CHECK (outcome_status IN ('VALID','INVALID','INCONCLUSIVE','FAILED')),   -- P-07
  inferential_stage           rss.opaque_ref,                         -- stage this outcome is evidence for; NULL = not stage-specific (P-27)
  result_values               jsonb             NOT NULL CHECK (jsonb_typeof(result_values) = 'object'),
  uncertainty_summary         jsonb             CHECK (uncertainty_summary IS NULL OR jsonb_typeof(uncertainty_summary) = 'object'),
  units_contract_version      rss.version_label NOT NULL,
  inferential_method_id       rss.opaque_ref,
  inferential_method_version  rss.version_label,
  family_adjustment_ref       rss.opaque_ref,
  validity_status             text              NOT NULL CHECK (validity_status IN ('NOT_ASSESSED','DIAGNOSTIC_ONLY','ASSUMPTIONS_UNRESOLVED','ASSUMPTIONS_DECLARED')),
  assumptions                 jsonb             CHECK (assumptions IS NULL OR jsonb_typeof(assumptions) = 'object'),
  supersedes_outcome_id       uuid,
  created_at                  timestamptz       NOT NULL DEFAULT clock_timestamp(),
  CHECK ((inferential_method_id IS NULL) = (inferential_method_version IS NULL)),
  CHECK (supersedes_outcome_id IS DISTINCT FROM outcome_id),
  UNIQUE (outcome_id, spec_id),
  UNIQUE (supersedes_outcome_id),
  FOREIGN KEY (research_attempt_id, spec_id) REFERENCES rss.research_execution_attempt (research_attempt_id, spec_id),
  FOREIGN KEY (supersedes_outcome_id, spec_id) REFERENCES rss.research_outcome (outcome_id, spec_id)
);
CREATE INDEX research_outcome_attempt_ix ON rss.research_outcome (research_attempt_id);

CREATE TABLE rss.outcome_review (
  outcome_id    uuid           NOT NULL REFERENCES rss.research_outcome (outcome_id),
  review_seq    integer        NOT NULL CHECK (review_seq >= 1),
  review_state  text           NOT NULL CHECK (review_state IN ('ACCEPTED','REJECTED','CHANGES_REQUESTED')),
  reviewer_ref  rss.opaque_ref NOT NULL,
  reason_code   rss.reason_code,
  recorded_at   timestamptz    NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (outcome_id, review_seq)
);
```

### 2.3 Moved unit, exactly as it stands at lines 669–687 (inserted verbatim into the 6.3 fence)

```sql
-- Evidence rows are written ONLY by record_outcome (§7.11 R6) in the outcome's own transaction.
CREATE TABLE rss.outcome_evidence (
  outcome_id              uuid             NOT NULL REFERENCES rss.research_outcome (outcome_id),
  evidence_ordinal        integer          NOT NULL CHECK (evidence_ordinal >= 1),
  evidence_role           rss.opaque_ref   NOT NULL,
  artifact_generation_id  uuid             NOT NULL,
  artifact_key            rss.digest_bytes NOT NULL,
  artifact_content_digest rss.digest_bytes NOT NULL,            -- immutable digest snapshot, verified by FK
  spec_binding            text             NOT NULL CHECK (spec_binding IN ('SPEC_BOUND','SPEC_NOT_APPLICABLE')),
  spec_id                 rss.digest_bytes,                     -- the outcome's SPEC when the evidence kind is SPEC-bound
  PRIMARY KEY (outcome_id, evidence_ordinal),
  CHECK ((spec_binding = 'SPEC_BOUND') = (spec_id IS NOT NULL)),
  FOREIGN KEY (artifact_generation_id, artifact_key, artifact_content_digest)
    REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key, content_digest),
  FOREIGN KEY (outcome_id, spec_id) REFERENCES rss.research_outcome (outcome_id, spec_id),      -- skipped when spec_id IS NULL
  FOREIGN KEY (artifact_key, spec_binding) REFERENCES rss.artifact_publication_slot (artifact_key, spec_binding),
  FOREIGN KEY (artifact_key, spec_id)      REFERENCES rss.artifact_publication_slot (artifact_key, spec_id)   -- skipped when spec_id IS NULL
);
CREATE INDEX outcome_evidence_generation_ix ON rss.outcome_evidence (artifact_generation_id);
```

### 2.4 Original end of the 6.3 fence, lines 855–861 and the closing fence line 862

```sql
);
CREATE UNIQUE INDEX artifact_generation_one_finalized_ux ON rss.artifact_generation (artifact_key) WHERE generation_state = 'FINALIZED';
CREATE UNIQUE INDEX artifact_generation_payload_owner_ux
  ON rss.artifact_generation (payload_locator_ref, payload_storage_generation) WHERE adopted_payload_from_generation_id IS NULL;
CREATE INDEX artifact_generation_key_state_ix ON rss.artifact_generation (artifact_key, generation_state);
CREATE INDEX artifact_generation_adopted_ix   ON rss.artifact_generation (adopted_payload_from_generation_id) WHERE adopted_payload_from_generation_id IS NOT NULL;
CREATE INDEX artifact_generation_recovers_ix  ON rss.artifact_generation (recovers_generation_id)            WHERE recovers_generation_id IS NOT NULL;
```

### 2.5 Corrected end of the 6.3 fence

```sql
);
CREATE UNIQUE INDEX artifact_generation_one_finalized_ux ON rss.artifact_generation (artifact_key) WHERE generation_state = 'FINALIZED';
CREATE UNIQUE INDEX artifact_generation_payload_owner_ux
  ON rss.artifact_generation (payload_locator_ref, payload_storage_generation) WHERE adopted_payload_from_generation_id IS NULL;
CREATE INDEX artifact_generation_key_state_ix ON rss.artifact_generation (artifact_key, generation_state);
CREATE INDEX artifact_generation_adopted_ix   ON rss.artifact_generation (adopted_payload_from_generation_id) WHERE adopted_payload_from_generation_id IS NOT NULL;
CREATE INDEX artifact_generation_recovers_ix  ON rss.artifact_generation (recovers_generation_id)            WHERE recovers_generation_id IS NOT NULL;

-- Evidence rows are written ONLY by record_outcome (§7.11 R6) in the outcome's own transaction.
CREATE TABLE rss.outcome_evidence (
  outcome_id              uuid             NOT NULL REFERENCES rss.research_outcome (outcome_id),
  evidence_ordinal        integer          NOT NULL CHECK (evidence_ordinal >= 1),
  evidence_role           rss.opaque_ref   NOT NULL,
  artifact_generation_id  uuid             NOT NULL,
  artifact_key            rss.digest_bytes NOT NULL,
  artifact_content_digest rss.digest_bytes NOT NULL,            -- immutable digest snapshot, verified by FK
  spec_binding            text             NOT NULL CHECK (spec_binding IN ('SPEC_BOUND','SPEC_NOT_APPLICABLE')),
  spec_id                 rss.digest_bytes,                     -- the outcome's SPEC when the evidence kind is SPEC-bound
  PRIMARY KEY (outcome_id, evidence_ordinal),
  CHECK ((spec_binding = 'SPEC_BOUND') = (spec_id IS NOT NULL)),
  FOREIGN KEY (artifact_generation_id, artifact_key, artifact_content_digest)
    REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key, content_digest),
  FOREIGN KEY (outcome_id, spec_id) REFERENCES rss.research_outcome (outcome_id, spec_id),      -- skipped when spec_id IS NULL
  FOREIGN KEY (artifact_key, spec_binding) REFERENCES rss.artifact_publication_slot (artifact_key, spec_binding),
  FOREIGN KEY (artifact_key, spec_id)      REFERENCES rss.artifact_publication_slot (artifact_key, spec_id)   -- skipped when spec_id IS NULL
);
CREATE INDEX outcome_evidence_generation_ix ON rss.outcome_evidence (artifact_generation_id);
```

**Check performed (text comparison only; no SQL parsed or executed).** The multiset of non-blank lines in the two fences is identical before and after, so the only change is the position of the moved unit.

## 3. R56-F02 — PL/pgSQL syntax in `rss.check_slot_state`

**Observed error (R56, second execution, fixture line 701):** `syntax error at end of input`.

**Cause.** In PL/pgSQL an `IF` condition ends at the first `THEN`; the `CASE ... THEN` inside the condition therefore ends it early. The condition must put the `CASE` expression in parentheses.

**Original, line 1271 of the 7.1 fence (lines 1266–1275 shown):**

```sql
CREATE FUNCTION rss.check_slot_state() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE v_kind text; v_proj text;
BEGIN
  SELECT event_kind INTO v_kind FROM rss.artifact_slot_event WHERE artifact_key = NEW.artifact_key ORDER BY event_seq DESC LIMIT 1;
  SELECT slot_state INTO v_proj FROM rss.artifact_publication_slot WHERE artifact_key = NEW.artifact_key;
  IF v_proj IS DISTINCT FROM CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END THEN
    RAISE EXCEPTION 'rss: slot_state disagrees with slot event history' USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NULL;
END $$;
```

**Corrected line 1271, nothing else changed:**

```sql
  IF v_proj IS DISTINCT FROM (CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END) THEN
```

The `CASE` branches (`'CONFLICT_HOLD'`, `'OPEN'`), the comparison (`IS DISTINCT FROM`) and the tested value (`v_kind = 'CONFLICT_HOLD_ENTERED'`) are unchanged.

## 4. What is preserved

- All other DDL, constraints, indexes, functions, triggers, privileges and decisions in the pinned blob are unchanged and not re-proposed here.
- No change to F4 behavior, result precedence (R1–R9), the role or privilege model, the restore-barrier ordering (D-1), lock order or any other writer's contract.
- The R56 harness, fixture, report and evidence are not modified.
- The section text that says the DDL is "NOT PARSED, NOT EXECUTED" (for example the 7.1 heading) is not touched by this proposal. Whether to update such status text after acceptance is left to the Owner and a later task.

## 5. Differences between the R56 fixture generator and this proposal

The R56 generator moved the whole 5.4 fence (`research_outcome`, `outcome_evidence`, `outcome_review`) after the 6.3 fence. This proposal is narrower: only `outcome_evidence` and its index move. `research_outcome` depends only on `research_execution_attempt` (created earlier), and `outcome_review` only on `research_outcome`. The narrower form was not executed; R56 executed the broader reordering. This is reported here so that nobody reads R56 as having run the exact proposed text.

## 6. Proposed composite specification after acceptance

If, and only if, the Owner explicitly accepts it, the F4 DDL specification would be: the unchanged R50-C1 baseline (blob `1f02e388…`), plus the R55-C2-R1 clarification already accepted under DL-060, plus this erratum. All open matters and limitations stay as they are, including: the non-F4 relation between the under-slot-lock statement and section 7.4 P0 (OPEN, per DL-060); the procedural stop-admission, drain, open, keep-stopped and re-enable mechanism (NOT SELECTED / NOT VERIFIED); the CONTRACT ONLY items of section 7.3; and that R56 verified F4 against a bounded fixture only, not the whole project schema or any other writer.
