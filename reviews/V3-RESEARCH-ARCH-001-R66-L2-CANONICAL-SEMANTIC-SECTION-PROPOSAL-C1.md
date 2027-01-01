# V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1 — Corrected successor proposal: canonical form of the L2 semantic section

**Task ID:** V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1
**Date:** 2027-01-01
**Status:** **PROPOSED — OWNER DECISION REQUIRED.** This is a recommendation. It is not an accepted decision, creates no decision-log entry and authorizes no implementation, SQL/DDL, code, adapter, validator, canonicalizer, parser, database, Lab, runtime, dependency, registry, service, persistence or Production activity.
**Supersedes (as the current proposal text, append-only):** [the original proposal](V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-PROPOSAL.md), which is preserved unchanged, together with its Channel B report and its [independent review](V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-INDEPENDENT-REVIEW.md) (FAIL — CORRECTION REQUIRED, review commit `d40b945cc290ca16035057f7a980c9d35c3bef3b`).
**Starting point:** `d40b945cc290ca16035057f7a980c9d35c3bef3b` (task-issuance commit `f85ff72e60e6810a2a6e3c60fd945fac468880a4`).

## 0. Summary and what changed

The candidate is unchanged in substance: **L2-CANON-1** = RFC 8785 (JCS) serialization of a deliberately restricted JSON value, after fail-closed validation, with SHA-256 over the resulting UTF-8 bytes of the `semantic` value only. This successor corrects the findings of the independent review. D-1 (accept the form) and D-2 (accept the stricter-than-JCS rules) remain **Owner decisions**; D-3 (the real member list) remains **OPEN**; D-4 (visibility of the canonicalization version outside the file) remains **OWNER-RESERVED**.

| Finding | Correction in this document | Where |
|---|---|---|
| IR-01 | `artifact_kind_id` and `contract_version` are **not** members of the hashed semantic value; they remain the kind-contract row key (R66-R3 §4.1). The association between row and definition is explained. | §3.3, §7.1 |
| IR-02 | Naive local timestamps are invalid; explicit timezone, calendar and session identifiers and normalized instants are permitted and deterministic. R18 scope identity is not weakened. | §5.9 |
| IR-03 | The false "distinct texts never share a digest" claim is removed; the intended equivalence relation is stated. | §6 |
| IR-04 | A lexical validation stage that inspects raw number lexemes before any numeric conversion is specified; the `-0` rejection is stated as a Pi Shadow profile rule, not a JCS rule. | §4.2, §5.5 |
| IR-05 | A separate value grammar is defined and the example conforms to it. | §5.2 |
| IR-06 | Envelope/`non_semantic` validation is separated from semantic-value validation. | §4, §3.2 |
| IR-07 | UAX #15 is cited by revision, date and Unicode version; the NFC check scope is stated. | §2, §5.4 |

## 1. Accepted inputs (not reopened) and their sources

| # | Accepted statement | Source |
|---|---|---|
| A-1 | The semantic section is immutable and digest-bound; `definition_digest` is the SHA-256 of the canonical semantic section, stored in the immutable kind-contract row. | DL-079 (i), (iii) |
| A-2 | A semantic conformance change is a new logical contract version and a new digest. | DL-079 (iii); R66-R3 §4.2 item 4 |
| A-3 | The validator **semantic** version is inside the semantic section; validator build, package and release identity is outside it and is pinned in the adapter release manifest outside the database. | DL-079 (iii); R66-R3 §4.1, §4.2 item 5 |
| A-4 | Comments, packaging and formatting outside the semantic section do not affect the digest; the L2 file may carry both kinds of material; the digest covers only the canonical semantic section. | Task context; R66-R3 §4.2 items 3–4 |
| A-5 | Canonicalization must be deterministic and versioned and must define field ordering, number representation, string encoding, null/not-applicable handling, time normalization, set ordering and treatment of defaults; changing the rules changes the identity-contract version and cannot silently preserve old keys. | R18 §3 (the paragraph beginning "Canonicalization must be deterministic and versioned") |
| A-6 | REP-1 is retained; no per-generation validator provenance or multiple-format mechanism is commissioned (S-7 is a FUTURE CANDIDATE). | DL-079 (ii) |
| A-7 | F2 compares the supplied format pair with the pair in the slot-referenced row after exact replay. | DL-080; CONTRACT-6 §7.3 |
| A-8 | The kind id and the logical contract version are the key `(artifact_kind_id, contract_version)` of the kind-contract row. The semantic section holds the conformance definition and the validator contract id and semantic version. | R66-R3 §4.1 (first two rows of its table) |
| A-9 | R18 scope identity includes exact boundaries and inclusivity and the timezone/calendar/session convention; a change of scope, time boundaries or calendar/session convention is an identity change. | R18 §3 (Scope row); the identity-match and invalidation statements that name scope, time boundaries and calendar/session convention (lines 74 and 104 of the R18 file; section number not re-checked) |

Every rule in §4–§8 is a **proposal** unless an accepted source above is cited for it.

## 2. Standards, references and provenance

**Provenance (stated exactly).** The session shell cannot reach the RFC Editor host, so no standard was downloaded and **no source-file SHA-256 is claimed**. RFC text was read through the page-fetch tool, which returns an answer derived from the page; quotations here are therefore short paraphrases and are **not guaranteed verbatim**. The independent review of the original proposal separately checked RFC 8785 §§1, 3.1, 3.2.1–3.2.4, RFC 7493 §§2.1–2.3 and RFC 8949 §§4.2.1–4.2.3, 5.5–5.6 against the RFC Editor plain-text versions and found the status descriptions and core clause descriptions correct (review §8); that is the reviewer's evidence, not a re-verification by this author.

| Identifier | Title; status; revision/date | Clauses used | URL |
|---|---|---|---|
| RFC 8785 | JSON Canonicalization Scheme (JCS); Informational (Independent Stream); June 2020; authors Rundgren, Jordan, Erdtman | §1, §3.1 (I-JSON subset; no duplicate property names); §3.2.1 (no inter-token whitespace); §3.2.2.1 (literals); §3.2.2.2 (strings; lone surrogates are an error); §3.2.2.3 (numbers per ECMA-262 §7.1.12.1; NaN/Infinity are errors); §3.2.3 (recursive property sort by UTF-16 code units; array order unchanged); **Appendix B "Number Serialization Samples"** (the IEEE 754 minus zero `8000000000000000` serializes as `0`) | https://www.rfc-editor.org/rfc/rfc8785 |
| RFC 7493 | The I-JSON Message Format; Standards Track; March 2015; editor T. Bray | §2.1 (UTF-8), §2.2 (number range/precision, interoperability), §2.3 (no duplicate member names) | https://www.rfc-editor.org/rfc/rfc7493 |
| RFC 8949 | CBOR; Internet Standard STD 94; December 2020; authors Bormann, Hoffman | §4.2.1 (map keys sorted bytewise by deterministic encoding; preferred serialization), §4.2.2, §4.2.3, §5.6 | https://www.rfc-editor.org/rfc/rfc8949 |
| UAX #15 | Unicode Standard Annex #15, *Unicode Normalization Forms*; **Revision 58**, **date 2026-08-12**, **Unicode 18.0.0**, editor Ken Whistler (as the unicode.org page header read through a web search result: version, date, revision) | NFC = "Normalization Form C", canonical decomposition followed by canonical composition, listed in Table 1 of §1.2 "Normalization Forms" (section numbering as seen in other revisions of the report; **not confirmed for revision 58**) | https://www.unicode.org/reports/tr15/tr15-58.html (versioned); latest: https://www.unicode.org/reports/tr15/ |
| ECMA-262 §7.1.12.1 | Number-to-string conversion required by RFC 8785 §3.2.2.3 | Not fetched; relied on only through RFC 8785 | — |
| RFC 8259 | The JSON Data Interchange Format (the JSON grammar the envelope uses) | Named only; **not fetched** in this task | https://www.rfc-editor.org/rfc/rfc8259 |

The versioned UAX #15 URL and the revision/date were taken from a search-result snippet of the unicode.org page; the page itself could not be fetched directly (redirect loop), so the revision, date and Unicode version are **NOT VERIFIED beyond that snippet**, and the exact section and table numbers for revision 58 are unconfirmed. The reviewer should confirm them before any Owner acceptance.

### 2.1 Comparison (unchanged in substance from the original proposal)

| Criterion | JCS over a restricted JSON value (recommended) | Deterministic CBOR (RFC 8949 §4.2) | Hash raw file/section text |
|---|---|---|---|
| Output | UTF-8 text | Binary | Whatever was typed |
| Reviewable in a public repository | Yes | Needs a tool or diagnostic notation | Yes, but the digest then depends on formatting |
| Ordering | By member name, recursively; equals bytewise order when names are ASCII (§5.3) | By encoded key bytes | None |
| Numbers | IEEE 754 route via ECMA-262; here restricted to integers and validated lexically (§4.2) | Preferred serialization; floats/NaN need extra rules | None |
| Unicode | No normalization by the scheme; NFC-or-reject is a profile rule (§5.4) | No normalization either | None |
| Duplicate keys | Forbidden (§3.1) | The protocol must define the behavior (§5.6) | Undefined |
| Status of the specification | Informational RFC, depends on Standards Track RFC 7493 | Internet Standard | Not a specification |
| Fits A-4 | Yes | Yes | **No** |
| Main weakness | Informational status; depends on an external number rule (avoided by integers only) | Binary; the L2 file would still be authored as text | Excluded by A-4 |

Recommendation: JCS over the restricted value, because the restrictions remove the hard parts of JCS while keeping a text form. Deterministic CBOR remains a reasonable alternative (consequences in §9). This is conceptual reuse of a published specification (DL-077 WP-1…); it adds no dependency, library or service.

## 3. Boundary, envelope and the association with the kind-contract row

### 3.1 The L2 envelope

**[PROPOSAL]** The L2 definition file is one JSON text with exactly two top-level members:

- `semantic` — the semantic section; **only its value is hashed**;
- `non_semantic` — an object holding comments, packaging and any other non-identity material; **never hashed**, never compared, never used for selection.

### 3.2 What each section is

- **`semantic`** holds the conformance definition (schema, types, units, completeness and scope rules, the rules that decide which payloads conform), the validator contract id and semantic version, and the `canonicalization` identifier, as classified by R66-R3 §4.1 (A-8). It holds **no** `artifact_kind_id`, **no** logical `contract_version`, and no validator build, package, release, repository commit or artifact digest.
- **`non_semantic`** may hold any well-formed JSON value, including `null`, fractions and large numbers, and descriptive strings. These values are never interpreted and never enter the digest (§4.1, §6).
- The pair `format_contract_id`, `format_contract_version` is representation metadata and a column of the row (DL-079 (i)); it is not in `semantic`.

### 3.3 How the definition is associated with the right kind-contract row (IR-01)

1. The identity of a kind-contract row is its immutable key `(artifact_kind_id, contract_version)`. The slot already references that key (CONTRACT-6 F2-3 reads `artifact_kind_id` and `kind_contract_version`). That row holds the `definition_digest` (DL-079 (i)). No new binding field or mechanism is proposed.
2. The hashed value does **not** name its row. The association runs from the row to the digest: the reader selects the row by key, takes its `definition_digest`, recomputes the digest from the L2 definition it holds for that key, and compares. A definition that is not the one registered under that key gives a different digest unless its semantic value is identical.
3. **Consequence, stated plainly:** two kind-contract rows with identical semantic content have **equal** `definition_digest` values. That is intended: equal digest means equal conformance definition, and the row key distinguishes the kinds and versions. The digest alone is therefore not an identifier of a row.
4. **Open, not decided here:** how the adapter selects the local L2 definition file for a given row key (for example through the adapter release manifest) is adapter/manifest design and is not defined by this document (R66-R2 manifest sections were **not re-read in full** in this task; **NOT VERIFIED**). No registry or schema mechanism is created here.
5. A human-readable copy of the kind id or version may be carried as `non_semantic.kind_label` (illustrative name). It is **non-authoritative metadata**: never hashed, never compared with the row key, never used to select a row or definition. It must not be read as a binding.

## 4. Validation stages (IR-04, IR-06)

The rules are applied in this order. A failure at any stage makes the definition **invalid**: no digest is produced, no best-effort or partial output exists (fail closed).

### 4.1 Stage E — envelope validation (entire file, including `non_semantic`)

- E-1. The file is valid UTF-8 (RFC 7493 §2.1) and a well-formed JSON text (RFC 8259 grammar; **not fetched** in this task).
- E-2. No duplicate member name at any depth, **including inside `non_semantic`** (RFC 7493 §2.3; RFC 8785 §3.1).
- E-3. Strings contain no lone surrogates (RFC 8785 §3.2.2.2).
- E-4. The top level is an object with exactly the members `semantic` and `non_semantic`; `non_semantic` is an object (possibly empty); `semantic` is an object.
- E-5. Nothing else is required of `non_semantic`. In particular its strings are **not** checked for NFC, and it may contain `null`, fractions, exponents and numbers outside the semantic integer range, because none of it is ever hashed. (I-JSON's interoperability advice on number range, RFC 7493 §2.2, is a SHOULD NOT and is not enforced for `non_semantic`.) If the Owner wants `non_semantic` restricted further, that is a separate choice (D-2 scope).

### 4.2 Stage L — lexical number validation, **before any numeric conversion**

- L-1. The validator's tokenizer must expose the **raw lexeme** of every JSON number before it is converted to any host numeric type, and must be able to reject at that point. A parser that converts numbers to integers or floating-point values before the validator can inspect the token — so that `-0`, `1.0`, `1e2` and `9007199254740993` become indistinguishable from `0`, `1`, `100` and a rounded value — is **unsuitable** for this contract. This is a specification requirement on any future parser; no parser is designed, selected, implemented or tested here.
- L-2. Applied to number lexemes **inside the `semantic` value only**: the lexeme must match `0` or `-?[1-9][0-9]*`. Every other form is rejected: `-0`, any lexeme with a fraction (`.`) or exponent (`e`/`E`), and any form that the JSON grammar itself does not allow.
- L-3. The digit string is checked against the domain −(2^53 − 1) … 2^53 − 1 **before** conversion, so an out-of-range integer is never rounded into range. An integer outside the domain is rejected.
- L-4. Number lexemes inside `non_semantic` are not subject to L-2/L-3 and are never converted for hashing.
- L-5. **Relation to JCS.** RFC 8785 accepts `-0` and serializes it as `0` (Appendix B, minus zero `8000000000000000` → `0`), and JCS defines behavior for fractions and exponents. Rejecting `-0`, fractions, exponents and out-of-range integers is therefore a **Pi Shadow profile rule layered above JCS (part of D-2)**, not a JCS rule. If the Owner prefers to accept `-0` as equivalent to `0`, that is a change of D-2, reserved to the Owner; the alternative is recorded in §9.

### 4.3 Stage M — semantic-value validation (the `semantic` value only)

Exactly the data-model rules of §5 (allowed types, member-name and value grammars, sets, NFC, null/absent/default rules, enumerations, validator identity, time and scope representation) and the semantic model's required/unknown-member rules apply, **to the `semantic` value and nowhere else**. They do not apply to `non_semantic`.

### 4.4 Stage C — canonical serialization and hashing (§5.10)

Serialize the validated `semantic` value with RFC 8785 and hash those bytes.

## 5. The restricted data model (L2-CANON-1), `semantic` value only

All rules are **[PROPOSAL]** unless an accepted source is cited.

**Version identifier.** `L2-CANON-1`. The semantic value contains the member `canonicalization` whose value is exactly this identifier (R18 requires versioned canonicalization, A-5). It is inside the hashed bytes.

### 5.1 Allowed value types

Object; array; string; integer (§5.5); boolean. **Not allowed** in the semantic value: `null`; any number lexeme outside §4.2; any other type.

### 5.2 Value grammars (IR-05)

Member **names** follow K-1 below. Member **values** that are strings follow a grammar that the semantic model declares per member; this document proposes these four grammars and does not assign them to members (D-3):

| Grammar | Pattern | Example |
|---|---|---|
| VG-TEXT | Any string satisfying §5.4 (NFC, no control characters) | `café` |
| VG-ID | `[a-z][a-z0-9_.-]{0,127}` (lowercase identifier; dot, underscore and hyphen allowed) | `example.validator-contract` |
| VG-ENUM | `[A-Z][A-Z0-9_]{0,63}` (enumeration token from a closed list declared by the model) | `INCREMENTAL_SEGMENT` |
| VG-VERSION | `[0-9]+\.[0-9]+\.[0-9]+` | `2.0.0` |

`validator.contract_id` uses VG-ID, `validator.semantic_version` uses VG-VERSION. The worked example (§7) conforms to these grammars. K-1 (below) applies to member **names** only, not to string values.

### 5.3 Member names, arrays and sets

- K-1. A member name matches `[a-z][a-z0-9_]{0,63}` (ASCII only). Hence JCS's sort by UTF-16 code units (RFC 8785 §3.2.3) and a bytewise sort of the UTF-8 names coincide.
- K-2. Names within one object are unique at every depth (also enforced at Stage E).
- K-3. Input member order is irrelevant; the canonical output orders members per JCS.
- O-1. Array element order is never changed by canonicalization (RFC 8785 §3.2.3); reordering an ordered array is a **semantic change** and yields different canonical bytes.
- O-2. A collection that the model declares **unordered** is written as a *set*: an array of strings or integers that must already be in **strictly ascending order** (strings by bytewise comparison of their UTF-8, integers numerically), without repeats. Input that is not strictly ascending is **rejected, not re-sorted**. (Alternative of tolerant re-sorting: §9.)
- O-3. Whether a member is an ordered array or a set is part of the semantic model (D-3).

### 5.4 Strings and Unicode (IR-07)

- S-1. A string is a sequence of Unicode scalar values, serialized as UTF-8 by JCS; lone surrogates are invalid.
- S-2. Code points U+0000–U+001F and U+007F–U+009F and the Unicode noncharacters are rejected in semantic strings. Consequently JCS's escaping acts only on `"` and `\`.
- S-3. **NFC rule (scope).** Every string **in the `semantic` value** (string values; member names are ASCII by K-1) must already be in **Normalization Form C** as defined by UAX #15 (§2: revision 58, 2026-08-12, Unicode 18.0.0; NFC is listed in Table 1, §1.2 of the report — section numbering **not confirmed**). A string that is not in NFC is **rejected, never normalized**. The check does **not** apply to `non_semantic` strings (they are never hashed). The NFC check is performed after JSON unescaping, so `"caf\u00e9"` and `"café"` (U+00E9) are the same NFC string.
- S-4. **Distinction from JCS.** JCS itself performs **no** Unicode normalization and requires string data to be preserved as-is (RFC 8785 note); the NFC-or-reject rule is a Pi Shadow profile rule layered above JCS and is part of D-2. Unicode may change the set of normalization-relevant characters in future versions; the fixed revision cited here, and a new `canonicalization` identifier for any change of the normalization reference, govern (§8).

### 5.5 Numbers

- N-1. Only integers are allowed, and only those that pass §4.2 (L-2, L-3). `-0`, fractions, exponents and out-of-domain values are rejected at the lexical stage.
- N-2. Within the domain the JCS serialization of an accepted integer is the plain decimal integer, no leading zeros, no exponent (this relies on RFC 8785 §3.2.2.3's reference to ECMA-262, which was **not fetched**; it is checked by the worked example, §7).
- N-3. A quantity needing a fraction is expressed by the model as an integer with a declared scale, or as a string with a declared pattern (D-3).

### 5.6 Null, absent, not-applicable, defaults

- D-a. `null` is not allowed anywhere in the semantic value (it is allowed in `non_semantic`, §4.1 E-5).
- D-b. **No defaults.** Every member the semantic model declares must be present; a missing required member is rejected; an unknown member is rejected; a reader may not substitute a value for an absent member.
- D-c. "Not applicable" is an explicit value defined by the model for that member (an enumeration value, an empty array, `false`), never absence or `null`.
- D-d. Omitting a member and stating its default are different inputs; only the second can be valid.

### 5.7 Booleans and enumerations

Booleans are `true`/`false`. An enumeration is a VG-ENUM string from a closed list declared by the model; a value outside the list is rejected; adding a value is a semantic change (A-2).

### 5.8 Validator identity

- V-1. The semantic value contains an object member `validator` with at least `contract_id` (VG-ID) and `semantic_version` (VG-VERSION). The semantic version changes when the rules that decide verdicts change (R66-R3 §4.2 item 5); that is a semantic change and gives a new digest.
- V-2. The semantic value contains **no** validator build, package, release, repository-commit or artifact-digest member; such a member is an unknown member and is rejected. A build change with an unchanged semantic version leaves the digest unchanged (A-3).

### 5.9 Time, timezone, calendar and session identity (IR-02)

R18 requires scope identity to include exact boundaries and inclusivity and the timezone/calendar/session convention (A-9). This proposal **does not prohibit** those dimensions from the semantic model. It fixes how they may be represented so that the canonical bytes are deterministic:

- T-1. **Naive local timestamps are invalid.** A timestamp string or value without an explicit unambiguous meaning (a local date-time with no zone, or with a zone that is not declared in the semantic value) is rejected. Local time is ambiguous (daylight-saving overlaps and gaps) and must not enter the semantic value as a bare local time.
- T-2. **Normalized instants.** An instant is an integer with a declared unit and epoch (for example milliseconds since the Unix epoch, UTC), or a string whose pattern the model declares and whose meaning is a single UTC instant.
- T-3. **Explicit identifiers.** Where the conformance definition depends on a timezone, calendar or session convention, the semantic value carries it as explicit members whose values are deterministic identifiers — for example VG-ENUM tokens (`GREGORIAN`, `CONTINUOUS`, `UTC`) or a string under a grammar the model declares for timezone identifiers. The example in §7 uses a `time` object with such members.
- T-4. Boundaries and their inclusivity, where they belong to the conformance definition, are expressed as integers (instants per T-2) and enumeration tokens (for example a closed/open convention), never as free text.
- T-5. **Not decided here (D-3):** the exact member names, the set of permitted timezone, calendar and session identifiers and their grammars. The canonicalization contract permits them; it does not enumerate them. Which of the R18 scope dimensions appear in the L2 semantic model, as opposed to in the artifact request, is likewise part of D-3.

### 5.10 The exact bytes that are hashed

1. Stage E on the whole file; Stage L and Stage M on the `semantic` value; reject on any failure.
2. Serialize the `semantic` value with RFC 8785: no whitespace, members sorted, strings as UTF-8, integers as decimal.
3. **`definition_digest` = SHA-256 of exactly those bytes** — no trailing newline, no byte-order mark, no wrapper, no length prefix, not the `semantic` member name, nothing from `non_semantic`.

The digest value is 32 octets (shown as lowercase hexadecimal in documents); its storage representation is a schema matter not decided here.

## 6. Equivalence relation and failure handling (IR-03)

**Intended equivalence relation (proposal).**

1. Different JSON texts that parse to the **same accepted semantic value** (same members and values, differing only in whitespace, member order in objects, JSON string escapes, or the content of `non_semantic`) canonicalize to **identical bytes** and therefore have the **same digest**.
2. A change confined to `non_semantic`, or to validator build/release identity (which is outside the file's semantic value), does not change the digest.
3. A change to the semantic value that changes the canonical semantic value changes the canonical bytes, hence the digest, **assuming SHA-256 collision resistance**. A reordering of an ordered array, a changed integer, string or boolean, an added or removed member, and a changed validator semantic version are such changes.
4. **Invalid or ambiguous input is rejected** (no digest); it is never repaired into an accepted value.

This document does **not** claim that distinct texts always have distinct digests; texts that parse to the same accepted value are intended to share one.

**Invalid** means any of: not valid UTF-8 or not well-formed JSON; a duplicate member name anywhere; a number lexeme in the semantic value that fails §4.2; `null` in the semantic value; a non-NFC or control-character string in the semantic value; a member name outside K-1; an unknown or missing required member, an out-of-list enumeration, a set that is not strictly ascending; a bad envelope (E-4); a `canonicalization` value the verifier does not know; a naive local timestamp (T-1).

## 7. Worked example (illustrative; a calculation, not an implementation)

The member list is **illustrative only** and is not the L2 schema (D-3). It contains **no** kind id and **no** logical contract version.

### 7.1 Semantic value, canonical bytes, digest

Canonical bytes (385 bytes; the only non-ASCII character is U+00E9 in `café`, bytes `63 61 66 c3 a9`):

```
{"canonicalization":"L2-CANON-1","column_order":["ts","open","close"],"completeness_classes":["FULL","INCREMENTAL_SEGMENT"],"label":"café","price_unit":"USDT","qty_scale":8,"supports_incremental":true,"time":{"calendar":"GREGORIAN","epoch_unit":"MILLISECOND","session":"CONTINUOUS","timezone":"UTC"},"validator":{"contract_id":"example.validator-contract","semantic_version":"2.0.0"}}
```

Here `completeness_classes` is a set (strictly ascending), `column_order` an ordered array, `qty_scale` an integer scale, `validator.contract_id` a VG-ID value, `validator.semantic_version` a VG-VERSION value, and `time` carries explicit timezone/calendar/session identifiers and a declared instant unit (§5.9).

### 7.2 SHA-256 command and actual output

The canonical bytes are typed into `printf '%s'`, so no program derives them:

```
printf '%s' '{"canonicalization":"L2-CANON-1","column_order":["ts","open","close"],"completeness_classes":["FULL","INCREMENTAL_SEGMENT"],"label":"café","price_unit":"USDT","qty_scale":8,"supports_incremental":true,"time":{"calendar":"GREGORIAN","epoch_unit":"MILLISECOND","session":"CONTINUOUS","timezone":"UTC"},"validator":{"contract_id":"example.validator-contract","semantic_version":"2.0.0"}}' | sha256sum
printf '%s' '{"canonicalization":"L2-CANON-1","column_order":["ts","open","close"],"completeness_classes":["FULL","INCREMENTAL_SEGMENT"],"label":"café","price_unit":"USDT","qty_scale":8,"supports_incremental":true,"time":{"calendar":"GREGORIAN","epoch_unit":"MILLISECOND","session":"CONTINUOUS","timezone":"UTC"},"validator":{"contract_id":"example.validator-contract","semantic_version":"2.0.0"}}' | wc -c
```

Actual output of this task's run:

```
24998aed5b29c350ab2b467336d8baa9c651706cba57e0225e1602923a4fc78a  -
385
```

`definition_digest` = `24998aed5b29c350ab2b467336d8baa9c651706cba57e0225e1602923a4fc78a`.

**Calculation aid.** The canonical bytes were also produced from the input texts below by a throw-away scratch script (Python standard library; **not** a JCS implementation, **not** a canonicalizer, **not** a test suite; not committed). It read number lexemes through the library's raw-token hooks, applied the Stage L, Stage M and NFC rules listed here, sorted members and wrote no whitespace. For this restricted value (ASCII names, integers, no control characters) its output coincides with RFC 8785 serialization. Its output, the typed bytes above and the published text were compared byte for byte.

### 7.3 Equivalent textual inputs — identical canonical bytes and digest (`24998aed…fc78a`, 385 bytes)

| Input | What differs from the canonical text | Result |
|---|---|---|
| EQ-1 | Members in reverse order, indentation and spaces, `"caf\u00e9"` written with an escape | same bytes, same digest |
| EQ-2 | Full L2 envelope; `semantic` in the original order; `non_semantic` = `{"comment":"release 1, note: price 1.5 approx","validator_build":"build-aaaa","owner_note":null,"ratio":0.25,"count":12345678901234567890}` (contains `null`, a fraction and a number outside the semantic range, all ignored) | same bytes, same digest |
| EQ-3 | Full L2 envelope; `semantic` in reverse member order; `non_semantic` = `{"comment":"release 2","validator_build":"build-bbbb","x":null,"y":1e2}` | same bytes, same digest |

EQ-2 and EQ-3 show that `non_semantic` content, including values that are illegal in `semantic`, and a different build identifier do not affect the digest (A-3, A-4, E-5, L-4).

### 7.4 Semantic differences — different canonical bytes and digests

| Input | Change | Bytes | SHA-256 (scratch run) |
|---|---|---|---|
| DF-1 | `validator.semantic_version` `2.0.0` → `2.0.1` | 385 | `1d11e4ef28ef0665d53827a8d2b79d7a54c1d9e561711094156bd205585eb0a0` |
| DF-2 | `column_order` `["ts","open","close"]` → `["ts","close","open"]` | 385 | `404941643eac22cc30ea2e6cb85c17910e93472fdb32d5770cdcb37e6e1dc62d` |
| DF-3 | `time.session` `CONTINUOUS` → `REGULAR_HOURS` | 388 | `814ec1d358c72dd4c3dcd209f2dc6be0b5cf724becabb21ac3ed865b5c46664e` |
| DF-4 | `qty_scale` `8` → `9` | 385 | `4cd3e7c19adc892335493c2f1b16905c47118342f77ed4ffb414972411e78d87` |

### 7.5 Rejected inputs (scratch run; semantic value or whole text as noted)

| Input (semantic value) | Rejected because |
|---|---|
| `{"a":1,"a":2}` | duplicate member name |
| `{"a":-0}` | lexeme `-0` (Stage L; a parser that converts first would read it as `0`) |
| `{"a":1.5}` | fraction lexeme |
| `{"a":1e2}` | exponent lexeme |
| `{"a":null}` | `null` in the semantic value |
| `{"label":"cafe` + U+0301 `"}` | not NFC |
| `{"a":9007199254740992}` | outside ±(2^53 − 1) |
| `{"completeness_classes":["INCREMENTAL_SEGMENT","FULL"]}` | set not strictly ascending |

Boundary values `9007199254740991` and `-9007199254740991` were **accepted** by the scratch run, as expected. **Not exercised:** control-character and noncharacter rejection, lone surrogates, naive-local-timestamp rejection (no time-typed member grammar exists yet, D-3), envelope-shape rejection (E-4) and unknown/missing-member rejection (no member list exists, D-3).

## 8. Versioning and future evolution

- F-1. `canonicalization` is inside the hashed bytes. The same content under `L2-CANON-2` is a different text and therefore has a different digest.
- F-2. A kind-contract row is immutable (DL-079 (i)); its `definition_digest` keeps meaning "SHA-256 of the L2-CANON-1 bytes of that definition". A later canonicalization version never re-interprets it; re-expressing a definition under a new version gives a new digest and, by A-2 as accepted, a new logical contract version (a new row).
- F-3. A verifier must refuse a definition whose `canonicalization` value it does not know.
- F-4. **Visibility outside the file (D-4).** The row has only the columns DL-079 (i) names, so the canonicalization version is recoverable from the L2 file, not from the row alone. Whether a later schema change should record it is Owner-reserved and **not proposed** here.
- F-5. Identifiers are never reused with different rules. Any change of the Unicode normalization reference (S-4), the number profile or the value grammars is a new `canonicalization` identifier.

## 9. Alternatives and edge cases

| Alt. | Description | Consequence |
|---|---|---|
| B | Deterministic CBOR (RFC 8949 §4.2.1) over the same restricted value | Same restrictions still needed; binary, so a text-to-CBOR conversion definition is needed; key order by encoded bytes. |
| C | JCS over the full JSON value space | Needs ECMAScript number formatting for every value, non-ASCII key ordering by UTF-16 code units, and a stance on null/defaults; more ways to reach different bytes from one meaning. Not recommended. |
| D | JCS, but sets are re-sorted and non-NFC strings normalized | Tolerant input, but canonicalization then carries its own ordering and normalization behavior and can hide an author's mistake. Available if the Owner prefers tolerance. |
| G | Accept `-0` as `0` (JCS behavior) instead of rejecting it | Simpler; but `-0` and `0` become different texts of one value (consistent with §6.1). A change of D-2, Owner-reserved. Would not remove the need for lexical inspection of fractions, exponents and range. |
| H | Hash raw file or raw section text | Excluded by A-4. |
| F | NFC as advice only | Visually identical strings could yield different digests without any error. Not recommended. |

Edge cases: Unicode normalization (§5.4), floating point (§4.2, §5.5), duplicate keys (§4.1), omitted versus default (§5.6), unordered collections (§5.3), non-ASCII member names (excluded by K-1), large integers (§4.2 L-3), control characters (S-2), a BOM or trailing newline in the file (outside the hashed value; a BOM is a parse matter under Stage E's UTF-8/JSON rules), whitespace (not part of the value), naive local time (T-1).

## 10. What is Owner-reserved and what is only a recommendation

| ID | Question | Status |
|---|---|---|
| D-1 | Accept JCS over the restricted value (L2-CANON-1), or choose deterministic CBOR or another alternative of §9. | **OWNER DECISION REQUIRED.** Recommendation: L2-CANON-1. |
| D-2 | Accept the validation rules above JCS: integers only with lexical rejection of `-0`, fractions, exponents and out-of-range values (§4.2), NFC-or-reject (S-3), no null/defaults (§5.6), strictly ascending sets (O-2), control-character ban (S-2), ASCII member names (K-1), and the scope of the envelope rules for `non_semantic` (E-5). | **OWNER DECISION REQUIRED**, with alternatives D and G in §9. |
| D-3 | The real member list, grammars per member, enumerations, sets, scale conventions, the permitted timezone/calendar/session identifiers and which R18 scope dimensions the L2 model carries. | **OPEN**; own documentation task after D-1/D-2. |
| D-4 | Whether the canonicalization version must be visible from the kind-contract row. | **OWNER-RESERVED.** |
| — | How the adapter selects the local L2 definition for a row key (§3.3 item 4). | **OPEN** (adapter/manifest design, not authorized here). |
| — | Any canonicalizer, verifier, parser, adapter recomputation or kind-contract writer. | **NOT AUTHORIZED.** |

Nothing above is OWNER-ACCEPTED. Item 139 of `NEXT_ACTIONS.md` stays open.

## 11. Non-blocking CONTRACT-6 observation (flag only)

[CONTRACT-6](V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-6.md) case **F2-R-11d** describes an exact repeat after the kind-contract pair "changed". That conflicts with the accepted immutability of the referenced kind-contract row (DL-079 (i)): the row cannot change, so the case as worded cannot arise. It should be **removed or reframed** (for example as "replay is decided at F2-6, before the pair comparison") **before any future implementation-test task**. CONTRACT-6 is **not edited**, and no new test mechanism is authorized.

## 12. Verification record

- Branch: task-branch tip `f85ff72e60e6810a2a6e3c60fd945fac468880a4` (issuance), parent `d40b945cc290ca16035057f7a980c9d35c3bef3b` (the stated base, which has the original task tip `7ff1d934442b0ada9baefa06a33cf2844a732ed3` as its parent).
- Repository sources read in this task: the Channel A task; the independent review in full; R66-R3 §4.1–§4.4 (the table of §4.1 and §4.2 items 3–5); R18 §3 (Scope row, canonicalization paragraph) and the §4–§5 lines that mention scope and calendar/session; the DL-079 row. **Not re-read in full:** R66-R2 §§4.1–4.5, 5.3–5.4, 8; CONTRACT-6 §§4, 7.2–7.3, 17 (the reviewer read them; this document relies on R66-R3 §4 and the DL-079/DL-080 rows for their content).
- External sources: §2 (page-fetch answers and a search-result snippet; no file downloaded, no hash).
- Digest recomputed with `sha256sum` from typed bytes (§7.2); equivalence, difference and rejection examples from a scratch calculation aid (§7.2–§7.5).

## 13. What this document does not do

It decides nothing for the Owner and records no decision-log entry. It changes no contract, accepted decision, R18/R20 text, F1/F2/F3 signature, result code, field mapping, check order or lock order, and does not reopen semantic/build separation, REP-1, S-7 or the accepted S-2 decisions. It creates no column, table, writer, binding mechanism, adapter, validator, parser or canonicalizer, and authorizes no SQL, DDL, code, tests, PostgreSQL, Lab, runtime, host activity, real or guarded data, credential, infrastructure or Production action.
