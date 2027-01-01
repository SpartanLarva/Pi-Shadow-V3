-- rss.artifact_kind_contract: format-contract pair, definition digest and canonicalization identifier (task V3-RESEARCH-ARCH-001-R67).
-- Authority: DL-079 (i) (format_contract_id, format_contract_version, definition_digest added to the immutable row), DL-084 (D-4: canonicalization column),
--   DL-080 (S-3: the pair is compared by F2), CONTRACT-7 section 7.3. Canonical form of the hashed L2 semantic section: L2-CANON-1, DL-084 (D-1, D-2).
-- STATUS: source text for the non-production V3 Lab database of task R67. Parse and runtime behavior are reported only by the R67 report and its evidence.
-- Scope: four columns and their constraints on the existing table. It creates no table, type, index, trigger, role or grant. The existing immutability
--   triggers of the table (artifact_kind_contract_immut_row, artifact_kind_contract_immut_trunc, rss.deny_mutation) are not changed and keep denying
--   UPDATE, DELETE and TRUNCATE. Rows are written only through the one controlled writer rss.register_kind_contract (rss_register_kind_contract.sql).
-- Run as rss_owner (the owner of the table).
--
-- Nullability (deviation from "all four required", reported in the R67 report): the four columns are added NULLABLE with an all-or-none check.
--   Rows that carry no pair are kind-contract rows created before this change or by test fixtures that predate it (R56/R63 helpers insert only
--   the original columns). The controlled writer always supplies all four. A row without the pair can never satisfy the F2 pair comparison, because
--   F2 compares with IS DISTINCT FROM and a supplied pair is never NULL: such a kind is refused with REJECTED_FORMAT_CONTRACT (fail closed).
--   Tightening the columns to NOT NULL is possible when no row without a pair can exist.

ALTER TABLE rss.artifact_kind_contract
  ADD COLUMN format_contract_id      rss.opaque_ref,
  ADD COLUMN format_contract_version rss.version_label,
  ADD COLUMN definition_digest       rss.digest_bytes,
  ADD COLUMN canonicalization        rss.opaque_ref;

ALTER TABLE rss.artifact_kind_contract
  ADD CONSTRAINT artifact_kind_contract_format_all_or_none
      CHECK (num_nonnulls(format_contract_id, format_contract_version, definition_digest, canonicalization) IN (0, 4)),
  ADD CONSTRAINT artifact_kind_contract_definition_digest_sha256
      CHECK (definition_digest IS NULL OR octet_length(definition_digest) = 32),          -- SHA-256 of the canonical semantic section (DL-079 (i))
  ADD CONSTRAINT artifact_kind_contract_canonicalization_known
      CHECK (canonicalization IS NULL OR canonicalization = 'L2-CANON-1');                -- DL-084 (D-1); a new identifier needs a new constraint
