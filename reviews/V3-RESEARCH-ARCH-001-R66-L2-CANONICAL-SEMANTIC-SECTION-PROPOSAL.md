# V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION — Proposal: canonical form of the L2 semantic section

**Task ID:** V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION
**Date:** 2027-01-01
**Status:** **PROPOSED — OWNER DECISION REQUIRED.** This document is a recommendation. It is not an accepted decision, creates no decision-log entry, and authorizes no implementation, SQL/DDL, code, adapter, validator, database, Lab, runtime, dependency, registry, service, persistence or Production activity.
**Starting point:** `f86e4404f6510273243a8293bbda4f035b45f027` (task-issuance commit `d6b0e4e58e056ed036906eecc3869bd9a96697e6`).

## 0. Summary

| Item | Content |
|---|---|
| Question | What exact bytes are hashed with SHA-256 to give `definition_digest` (DL-079 S-2 (i), (iii); consolidation §4.4)? |
| Recommendation | **L2-CANON-1**: the semantic section is a value of a deliberately **small JSON data model** (objects with restricted ASCII keys, arrays, strings, integers, booleans; no null, no fractions, no defaults). Its bytes are produced by **JSON Canonicalization Scheme, RFC 8785**, after a **fail-closed validation** of the value. SHA-256 is taken over those UTF-8 bytes and nothing else. |
| Why | Text form reviewable in the repository; a published specification does the ordering, whitespace and string escaping; the restricted data model removes the parts of JCS that are hard (floating point, Unicode normalization, ordering of non-ASCII keys), so the recommended form needs no invented canonicalization behavior. |
| Main alternative | Deterministic CBOR (RFC 8949 §4.2). Sound and a standard, but binary, with extra decisions (tags, floats) and no reviewable text form. |
| Owner-reserved | Acceptance of the form (D-1), the validation rules that differ from plain JCS (D-2), the model's member list for real L2 content (D-3), and how the canonicalization version is visible outside the file (D-4). §9. |
| What is not claimed | That any L2 file, adapter, validator, kind-contract column or writer exists (they do not; consolidation §4.3), or that any standard clause below was read from a downloaded file (§2). |

## 1. Accepted inputs (not reopened) and their sources

| # | Accepted statement | Source |
|---|---|---|
| A-1 | The semantic section is immutable and digest-bound; `definition_digest` is the SHA-256 of the canonical semantic section, stored in the immutable kind-contract row. | DL-079 (i), (iii) |
| A-2 | A semantic conformance change is a new logical contract version and a new digest. | DL-079 (iii); consolidation §4.2 item 4 |
| A-3 | The validator **semantic** version is inside the semantic section; validator build, package and release identity is outside it and is pinned in the adapter release manifest outside the database. | DL-079 (iii); consolidation §4.1, §4.2 item 5 |
| A-4 | Comments, packaging and formatting outside the semantic section do not affect the digest; the L2 file may carry both kinds of material; the digest covers only the canonical semantic section. | Task context items 5–6; consolidation §4.2 items 3–4 |
| A-5 | Canonicalization must be deterministic and versioned, and must define field ordering, number representation, string encoding, null/not-applicable handling, time normalization, set ordering and treatment of defaults; changing the rules changes the identity-contract version and cannot silently preserve old keys. | R18 §3 (the paragraph beginning "Canonicalization must be deterministic and versioned", line 52 of [R18](V3-RESEARCH-ARCH-001-R18-ARTIFACT-IDENTITY-COMPATIBILITY-CONTRACT.md)) |
| A-6 | REP-1 is retained; no per-generation validator provenance or multiple-format mechanism is commissioned (S-7 is a FUTURE CANDIDATE). | DL-079 (ii); task context item 7 |
| A-7 | F2 compares the supplied format pair with the pair in the slot-referenced row after exact replay; this task does not change that. | DL-080; CONTRACT-6 §7.3 |

Two wording points from R66-R2 §4.1–§4.2 (hashing the raw L2 file bytes, "no normalization") are superseded for the digest scope by A-4 as consolidation §4.3 already states; R66-R2 stays as historical record.

Every normative rule in §4–§7 below is a **proposal** unless its source column above says it is accepted. Where a rule has an accepted source, the rule cites it; where it does not, the rule is marked **[PROPOSAL]**.

## 2. Standards compared (primary sources)

**Provenance limitation (stated exactly).** The shell of this session could not reach the RFC Editor host, so no standard was downloaded and **no source-file SHA-256 exists for this task**. The clauses below were read through the session's page-fetch tool from the official RFC Editor pages; that tool returns an answer produced from the page, not the page itself, so quotations are **short and not guaranteed verbatim**, and each clause needs to be checked against the RFC text by the reviewer. This is recorded as **NOT VERIFIED (verbatim)**. Section numbers are as the fetch reported them.

| Identifier | Title / status | URL (official) |
|---|---|---|
| RFC 8785 | JSON Canonicalization Scheme (JCS); June 2020; Informational (Independent Stream); authors Rundgren, Jordan, Erdtman | https://www.rfc-editor.org/rfc/rfc8785 |
| RFC 7493 | The I-JSON Message Format; March 2015; Standards Track; editor T. Bray | https://www.rfc-editor.org/rfc/rfc7493 |
| RFC 8949 | Concise Binary Object Representation (CBOR); December 2020; STD 94; authors Bormann, Hoffman | https://www.rfc-editor.org/rfc/rfc8949 |
| ECMA-262 §7.1.12.1 | Number-to-string rule that JCS §3.2.2.3 requires | **Not fetched**; relied on only through RFC 8785's reference to it. |
| Unicode Standard Annex #15 | Unicode Normalization Forms (NFC definition) | **Not fetched**; named only as the definition of "NFC" used in rule S-3. |

### 2.1 Clauses used

| Source and section | Clause (paraphrase; short quotation where marked) |
|---|---|
| RFC 8785 §1, §3.1 | JCS restricts data to the I-JSON subset (RFC 7493 is a normative reference); data "MUST be adapted for I-JSON formatting". |
| RFC 8785 §3.1 | "JSON objects MUST NOT exhibit duplicate property names." |
| RFC 8785 §3.2.1 | "Whitespace between JSON tokens MUST NOT be emitted." |
| RFC 8785 §3.2.2.1 | The literals `null`, `true`, `false` serialize as themselves. |
| RFC 8785 §3.2.2.2 | Strings are serialized by a per-code-point rule; a lone surrogate must end the run with an error. |
| RFC 8785 §3.2.2.3 | Numbers are serialized per ECMA-262 §7.1.12.1 (IEEE 754 double); NaN and Infinity must end the run with an error. |
| RFC 8785 §3.2.3 | Object properties are sorted recursively, by UTF-16 code units treated as unsigned integers; array element order must not be changed. |
| RFC 8785 (note) | JCS does not apply Unicode normalization; components must preserve string data "as is". The exact location of this note in the RFC was **not confirmed**. |
| RFC 7493 §2.1, §2.3, §2.2 | I-JSON messages are UTF-8; member names must not be duplicated; numbers beyond IEEE 754 double range or precision should be avoided (interoperability). |
| RFC 8949 §4.2.1 | Map keys sorted in bytewise lexicographic order of their deterministic encodings; preferred serialization must be used. |
| RFC 8949 §4.2.2 | Tags, floats, NaN and subnormals need protocol-level decisions for determinism. |
| RFC 8949 §4.2.3 | A length-first key order is the alternative, for RFC 7049 compatibility. |
| RFC 8949 §5.6 | A CBOR protocol must define what happens on duplicate map keys (reject, pass through or keep one). |

### 2.2 Comparison

| Criterion | JCS over a restricted JSON model (recommended) | Deterministic CBOR (RFC 8949 §4.2) | Hash the raw file or the section text as written |
|---|---|---|---|
| Output | UTF-8 text | Binary | Whatever bytes the author typed |
| Reviewability in a public repository | Human-readable, diffable | Needs a diagnostic notation or tool to read | Readable, but the digest then depends on formatting |
| Ordering | By property name, recursively (UTF-16 code units; identical to byte order once keys are ASCII, §4 K-1) | By encoded key bytes (§4.2.1) | None |
| Numbers | IEEE 754 route via ECMA-262; ambiguity avoided here by allowing **integers only** | Preferred serialization, but floats/NaN/subnormals need extra rules (§4.2.2) | None |
| Unicode | No normalization by the scheme; handled here by a fail-closed NFC rule | Text strings are UTF-8; no normalization either | None |
| Duplicate keys | Forbidden by §3.1 | The protocol must define the behavior (§5.6) | Undefined |
| Maturity of the specification | RFC, **Informational** status, widely implemented, depends on Standards Track RFC 7493 | Internet Standard (STD 94) | Not a specification |
| Fit with A-4 (non-semantic material excluded) | Yes, if only the `semantic` value is canonicalized | Yes, same | **No**: formatting and comments would change the digest |
| Extra decisions needed | Small: a few validation rules (§4) | More: tag policy, float policy, key-ordering variant | — |
| Main weakness | Informational status; the number rule depends on an external standard (avoided by §4 N-1) | Binary; the L2 file would still be authored as text and converted | Rejected by A-4 |

**Recommendation.** JCS over the restricted model, because the restrictions in §4 take the difficult parts of JCS out of play while keeping a text form that a reviewer can read. Deterministic CBOR is a reasonable alternative if the Owner prefers a binary form; its consequences are in §8.

"Mature existing solution" here is conceptual reuse of a published specification (DL-077 WP-1…); it adds no library, service or dependency. A later implementation task would choose an implementation under its own review.

## 3. Boundary of the semantic section within L2

**[PROPOSAL]** The L2 definition file is one JSON text with exactly two top-level members:

- `semantic`: the semantic section. **Only the value of this member is hashed.**
- `non_semantic`: comments, packaging, descriptive text and any other non-identity material. **Never hashed.**

Rules:

- B-1. The file must parse under §5 (duplicate names rejected at every depth, including inside `non_semantic`; invalid input fails closed). Whatever is inside `non_semantic` does not affect the digest, but the file as a whole must still parse.
- B-2. The classification follows consolidation §4.1: kind id and logical contract version, the conformance definition (schema, types, units, completeness and scope rules, rules deciding which payloads conform) and the validator **contract id and semantic version** are in `semantic`. Validator build digest, release identity and repository commit are in the adapter release manifest, **not** in the file's `semantic` member (A-3). They may be mentioned informally in `non_semantic`; that has no identity effect.
- B-3. `semantic` is an object (§4). The list of members of a real L2 definition is **not** fixed by this task (D-3). The worked example (§6) uses an illustrative list only.
- B-4. The pair `format_contract_id`, `format_contract_version` is representation metadata (consolidation §4.1); it is a column of the row (DL-079 (i)) and is not part of the semantic section.

## 4. The restricted data model and the canonicalization contract (L2-CANON-1)

All rules are **[PROPOSAL]** unless a source is cited.

**Version identifier.** `L2-CANON-1`. The semantic section must contain the member `canonicalization` whose value is exactly this identifier (R18 requires versioned canonicalization, A-5). It is inside the hashed bytes, so a different canonicalization version can never produce the same digest by accident.

### 4.1 Allowed value types

| Type | Rule |
|---|---|
| Object | Member names obey K-1..K-3 below. Values are again allowed types. |
| Array | Elements are allowed types. Order is significant (§4.3). |
| String | Rules S-1..S-4. |
| Integer | Rules N-1..N-3. |
| Boolean | `true` or `false` only. |

**Not allowed:** `null`; any number with a fraction or exponent; any type outside the table. An input containing them is rejected (§5).

### 4.2 Keys

- K-1. A member name matches `[a-z][a-z0-9_]{0,63}` (ASCII only). Consequence: the JCS sort by UTF-16 code units (RFC 8785 §3.2.3) and a bytewise sort of the UTF-8 names give the same order, so the documented ambiguity between the two orders does not arise.
- K-2. Names within one object are unique; a duplicate at any depth is rejected (RFC 8785 §3.1, RFC 7493 §2.3).
- K-3. Member order in the input is irrelevant; the canonical output orders members by JCS.

### 4.3 Arrays, order and sets

- O-1. Array element order is never changed by canonicalization (RFC 8785 §3.2.3). A reordering of an ordered array is therefore a **semantic change** and yields a different digest.
- O-2. Unordered collections are written as **sets**: an array declared by the model to be a set whose elements are strings or integers must already be in **strictly ascending order** (strings by bytewise comparison of their UTF-8, integers numerically) with no repeats. Input that is not strictly ascending is **rejected**, not re-sorted. This keeps the canonicalization free of any element-ordering behavior of its own (a reorder-and-accept rule is the alternative, §8).
- O-3. Whether a given member is an ordered array or a set is part of the semantic model (D-3), not of the bytes.

### 4.4 Strings and Unicode

- S-1. Strings are sequences of Unicode scalar values encoded as UTF-8 in the output (RFC 7493 §2.1). Lone surrogates are rejected (RFC 8785 §3.2.2.2).
- S-2. Code points U+0000–U+001F and U+007F–U+009F and the Unicode noncharacters are rejected. The scheme's escaping rules therefore only ever act on `"` and `\`.
- S-3. Every string (values and names) must already be in **Unicode Normalization Form C**. A string that is not in NFC is **rejected**; it is never normalized silently. (JCS itself applies no normalization, RFC 8785 note.)
- S-4. Escapes in the input (`\u00e9`) and the literal character denote the same string; the output carries the character as UTF-8 (JCS serialization).

### 4.5 Numbers

- N-1. Only **integers**, written in the JSON grammar without fraction or exponent; `-0`, `1.0`, `1e2` and any other form with a fraction or exponent are rejected.
- N-2. The allowed domain is −(2^53 − 1) … 2^53 − 1. Anything outside is rejected. Within that domain the JCS/ECMAScript serialization is the plain decimal integer with no leading zeros and no exponent (the ECMA-262 rule was **not re-read**; the statement relies on RFC 8785 §3.2.2.3's reference to it and is checked by the worked example).
- N-3. A quantity that needs a fraction (a unit price, a tolerance) is expressed by the model either as an integer with a declared scale (an integer member and a scale member) or as a string with a declared pattern. This is a modeling rule (D-3), not a canonicalization behavior.

### 4.6 Null, absent, not-applicable, defaults

- D-a. `null` is not allowed anywhere.
- D-b. **No defaults.** Every member that the semantic model declares must be present; a missing required member is rejected. An unknown member is rejected. A reader or validator may not substitute a value for an absent member.
- D-c. "Not applicable" is represented by an explicit value defined by the model for that member (for example an enumeration value, an empty array or `false`), never by absence or `null`.
- D-d. Because absence is never meaningful, omitting a member and stating its default value are **different inputs**, and only the second can be valid. This removes the omitted/default ambiguity by construction.

### 4.7 Booleans and enumerations

- E-1. Booleans are `true` / `false`.
- E-2. An enumeration is a string drawn from a closed list declared by the model (D-3). A value outside the list is rejected. The list is semantic; adding a value is a semantic change (new digest, new logical contract version, A-2).

### 4.8 Validator identity inside the section

- V-1. The section contains an object member `validator` with at least `contract_id` (string, K-1-style identifier chosen by the model) and `semantic_version` (string). The semantic version changes when the **rules that decide verdicts** change (consolidation §4.2 item 5); it is then a semantic change and a new digest (A-2, A-3).
- V-2. The section contains **no** validator build, package, release, repository-commit or artifact-digest member. Such a member is an unknown member and is rejected (D-b). A build change with an unchanged semantic version therefore leaves the digest unchanged (A-3).
- V-3. The exact format of `semantic_version` (for example a dotted numeric string) is a modeling choice (D-3).

### 4.9 Time

R18 §3 lists time normalization. **[PROPOSAL]** The semantic section contains no timestamps; a time-valued semantic quantity is an integer with a declared unit (for example milliseconds since the Unix epoch, UTC) or a string with a declared pattern. Local time and time zones are not allowed in the section.

### 4.10 The exact bytes that are hashed

1. Parse the L2 file under §5; reject on any failure.
2. Take the value of the top-level member `semantic`; check it against §4.1–§4.8 and against the semantic model (required/unknown members, enumerations, sets).
3. Serialize that value with RFC 8785 (whitespace-free, members sorted, strings as UTF-8, integers as decimal).
4. **`definition_digest` = SHA-256 of exactly those UTF-8 bytes** — no trailing newline, no byte-order mark, no wrapper, no length prefix, no surrounding `{"semantic":…}` and none of `non_semantic`.

The digest value is 32 octets (shown as lowercase hexadecimal in documents); how it is stored is a schema matter and is not decided here.

## 5. Failure handling (fail closed)

Any of the following makes the definition **invalid**: the process produces no digest and the definition is not usable (no best-effort output, no partial result):

- the text is not valid UTF-8 or not valid JSON; the top level is not an object with exactly `semantic` and `non_semantic`;
- a duplicate member name at any depth, in either section;
- a value type outside §4.1, including `null`, fractions, exponents, `-0`, out-of-domain integers;
- a member name violating K-1; a string violating S-1..S-3 (including a non-NFC string);
- a missing required member, an unknown member, an enumeration outside its list, a set that is not strictly ascending (O-2);
- a `canonicalization` value that is not a version the verifier knows.

A consequence worth stating: **two different texts never fail silently into the same digest**; every ambiguity in §4 is turned into a rejection, not a normalization.

## 6. Worked example (illustrative; a calculation, not an implementation)

The member list below is **illustrative only** and is not the L2 schema (D-3).

### 6.1 Semantic input (as an author might write it, with variations)

Input A (already canonical, shown with its 341 bytes):

```
{"artifact_kind_id":"example.kind","canonicalization":"L2-CANON-1","column_order":["ts","open","close"],"completeness_classes":["FULL","INCREMENTAL_SEGMENT"],"contract_version":3,"label":"café","price_unit":"USDT","qty_scale":8,"supports_incremental":true,"validator":{"contract_id":"example.validator-contract","semantic_version":"2.0.0"}}
```

In this example `completeness_classes` is a set (strictly ascending: `FULL` < `INCREMENTAL_SEGMENT`), `column_order` is an ordered array, `qty_scale` is an integer scale (N-3), and `label` contains U+00E9 (bytes `63 61 66 c3 a9`).

### 6.2 Exact canonical bytes and digest

Command (the canonical bytes typed directly into `printf '%s'`, so no program derived them):

```
printf '%s' '{"artifact_kind_id":"example.kind","canonicalization":"L2-CANON-1","column_order":["ts","open","close"],"completeness_classes":["FULL","INCREMENTAL_SEGMENT"],"contract_version":3,"label":"café","price_unit":"USDT","qty_scale":8,"supports_incremental":true,"validator":{"contract_id":"example.validator-contract","semantic_version":"2.0.0"}}' | sha256sum
printf '%s' '{"artifact_kind_id":"example.kind","canonicalization":"L2-CANON-1","column_order":["ts","open","close"],"completeness_classes":["FULL","INCREMENTAL_SEGMENT"],"contract_version":3,"label":"café","price_unit":"USDT","qty_scale":8,"supports_incremental":true,"validator":{"contract_id":"example.validator-contract","semantic_version":"2.0.0"}}' | wc -c
```

Actual output of the run for this task:

```
ded49e29df11005ad8a5ea669ae812d72c32d359879a5e44b07bc3ba998e346c  -
341
```

`definition_digest` = `ded49e29df11005ad8a5ea669ae812d72c32d359879a5e44b07bc3ba998e346c`.

How the bytes were produced: the same value was also run through a throw-away scratch script (Python standard library: parse, apply the §5 checks, sort keys, no whitespace, UTF-8), which is **not** an implementation of JCS, is not committed and is used only as a calculation aid; for this restricted model (ASCII keys, integers, no control characters) its output coincides with RFC 8785 serialization. The scratch script printed the same digest and length for the example input and the variants below, and `sha256sum` over the typed bytes confirmed it independently.

### 6.3 Semantically equivalent inputs — identical bytes and digest

| Variant | What differs from A | Canonical digest (scratch run) |
|---|---|---|
| EQ-1 | Members in a different order, with indentation and spaces, and `"caf\u00e9"` written with an escape | `ded49e29…346c` (same) |
| EQ-2 | Full L2 envelope, `non_semantic` = `{"comment":"release 1","validator_build":"build-aaaa"}`, `semantic` in A's order | `ded49e29…346c` (same) |
| EQ-3 | Full L2 envelope with a different `non_semantic` (`release 2, reformatted`, `build-bbbb`) and `semantic` in another member order | `ded49e29…346c` (same) |

EQ-2 and EQ-3 show A-3/A-4: a build identifier and comments in `non_semantic` do not change the digest.

### 6.4 Semantically different inputs — different digests

| Variant | Change | Digest (scratch run) |
|---|---|---|
| DF-1 | `validator.semantic_version` `2.0.0` → `2.0.1` | `44102ff51878f542f4191c4427346a879311edb6afd9bde8b82d99880e7e0912` |
| DF-2 | `column_order` `["ts","open","close"]` → `["ts","close","open"]` (ordered array, O-1) | `a23dbb2c44ebdfe46dce8d1f5fb8504cd9a6314156620272f8455c6d1388b08f` |
| DF-3 | `qty_scale` `8` → `9` | `eafae118f4c7f8dc5415825eb2363e2a3ff72120bfb083d793eccfb5c9d80071` |

### 6.5 Inputs that are rejected, not normalized

| Input | Result |
|---|---|
| `{"a":1,"a":2}` | rejected: duplicate member name |
| `{"a":3.0}` | rejected: fraction |
| `{"a":1e2}` | rejected: exponent |
| `{"a":null}` | rejected: null |
| `{"label":"cafe` + U+0301 `"}` (decomposed é) | rejected: not NFC |

The scratch script reported these five as rejected. It does not implement every §5 rule (for example `-0` is parsed by the Python library as the integer 0 and was **not** tested as rejected), so the §5 rule for `-0` is stated but **not exercised** here.

## 7. Versioning and future evolution

- F-1. The `canonicalization` member is inside the hashed bytes (§4). The same semantic content written under `L2-CANON-2` is a **different text** and therefore has a **different digest**; it cannot be mistaken for the `L2-CANON-1` digest.
- F-2. An existing kind-contract row is immutable (DL-079 (i)). Its `definition_digest` keeps meaning "SHA-256 of the L2-CANON-1 bytes of that definition". A later canonicalization version never re-interprets it; re-expressing an existing definition under a new version produces a new digest and, by A-2 as accepted, is a new logical contract version (a new row), not an edit.
- F-3. A verifier must refuse a definition whose `canonicalization` value it does not know (§5), so no verifier silently applies an older or newer rule set.
- F-4. **Visibility outside the file (D-4).** The row has only the three columns named by DL-079 (i). The canonicalization version is recoverable from the L2 file (it is inside the `semantic` member) but not from the row alone. Whether that is sufficient, or whether a later schema change should record it, is Owner-reserved and **not** proposed here as a column (no new field is authorized by this task).
- F-5. Version identifiers are never reused with different rules.

## 8. Alternatives and edge cases

### 8.1 Alternatives and consequences

| Alt. | Description | Consequence |
|---|---|---|
| B | Deterministic CBOR (RFC 8949 §4.2.1) over the same restricted model | Same restrictions are still needed (no floats, no tags, NFC rule, set rule). Bytes are not readable or diffable; the L2 file would still be authored as text, so a text→CBOR conversion definition is needed. Key order is by encoded bytes. Smaller saving than it appears once the model is restricted. |
| C | JCS with the full JSON value space (floats, null, non-ASCII keys) | Needs ECMAScript number formatting for every value, UTF-16 ordering of non-ASCII keys, and an explicit stance on null/default; more ways to produce different bytes from the same meaning. Not recommended. |
| D | JCS, but a non-ascending set is re-sorted and a non-NFC string is normalized | More tolerant input, but canonicalization then carries its own behavior (ordering, normalization) and the digest can hide an author's mistake. Available if the Owner prefers tolerance; needs extra rules and examples. |
| E | Hash the raw file or raw section text | Excluded by A-4: formatting and comments would change the digest. |
| F | Keep NFC as a recommendation only (no rejection) | Two visually identical strings could give different digests without any error. Not recommended. |

### 8.2 Edge cases and failure modes

| Edge case | Handling in the recommendation |
|---|---|
| Unicode normalization (é as one code point or two) | Rejected when not NFC (S-3). |
| Floating point | Not representable (N-1); scaled integers or patterned strings (N-3). |
| Duplicate keys | Rejected at every depth (K-2). |
| Omitted versus default-valued member | Only the explicit value is valid; absence is rejected (D-b, D-d). |
| Unordered collections | Must be written strictly ascending, else rejected (O-2). |
| Non-ASCII member names | Not allowed (K-1); removes UTF-16 versus byte ordering differences. |
| Large integers | Bounded to ±(2^53 − 1) (N-2); larger values are strings with a pattern. |
| Control characters, noncharacters | Rejected (S-2). |
| Byte-order mark, trailing newline, CRLF | Outside the hashed value; the hashed bytes are only the JCS output of the `semantic` value. A BOM in the file is a parse matter of §5 (UTF-8 is required). |
| Whitespace and comments in the file | Not part of the value; comments only exist as strings in `non_semantic`. |
| Reordered ordered arrays | A semantic change, new digest (O-1). |

## 9. What is Owner-reserved and what is only a recommendation

| ID | Question | Status |
|---|---|---|
| D-1 | Accept JCS over the restricted model (L2-CANON-1) as the canonical form, or choose deterministic CBOR or another alternative of §8.1. | **OWNER DECISION REQUIRED.** Recommendation: L2-CANON-1. |
| D-2 | Accept the validation rules that go beyond plain JCS: integers only (N-1), NFC-or-reject (S-3), no null, no defaults (D-a..D-d), strictly ascending sets (O-2) with rejection, control-character ban (S-2), ASCII keys (K-1). | **OWNER DECISION REQUIRED**, or the tolerant alternative D of §8.1. |
| D-3 | The real member list, enumerations, which members are sets, scale conventions and `semantic_version` format of the L2 semantic model. | **OPEN**; needs its own documentation task after D-1/D-2. Not fixed here. |
| D-4 | Whether the canonicalization version must also be visible from the kind-contract row (F-4). | **OWNER-RESERVED**; a schema question that this task does not propose. |
| — | Implementation of a canonicalizer, verifier, adapter recomputation, or kind-contract writer. | **NOT AUTHORIZED**; separately scoped, approved non-production work after acceptance. |

Nothing above is OWNER-ACCEPTED. Item 139 of `NEXT_ACTIONS.md` stays open pending the Owner decision.

## 10. Non-blocking CONTRACT-6 observation (flag only)

[CONTRACT-6](V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-6.md) case **F2-R-11d** ("exact repeat of an already registered request after the kind-contract pair changed") describes a change of the kind-contract pair after registration. That conflicts with the accepted immutability of the referenced kind-contract row (DL-079 (i)): the row cannot change, so the case as worded cannot arise. The case should be **removed or reframed** (for example as "replay is decided at F2-6 before the pair comparison", which needs no changed row) **before any future implementation-test task**. CONTRACT-6 is **not edited** by this task, and no new test mechanism is authorized.

## 11. Verification record

- Branch base verified: task branch tip `d6b0e4e58e056ed036906eecc3869bd9a96697e6`, parent `f86e4404f6510273243a8293bbda4f035b45f027` (the starting point named in the task).
- Repository sources read: the Channel A task, DL-079 row, R18 §3 canonicalization paragraph, consolidation §4.1–§4.4, the tail of `CURRENT_STATE.md` and row 139 of `NEXT_ACTIONS.md`. CONTRACT-6 was consulted only for the F2-R-11d line. R66-R2 §§4.1–4.5, 5.3–5.4 and 8 and CONTRACT-6 §§4, 7.2–7.3, 17 were **not re-read in full for this task**; their content is taken as summarized in consolidation §4 and the DL-079/DL-080 rows.
- External sources: RFC 8785, RFC 7493 and RFC 8949 read through the page-fetch tool (answers, not downloaded files; no source hash; §2). ECMA-262 and UAX #15 not fetched.
- Digest recomputed with `sha256sum` from typed bytes (§6.2). Equivalence and difference examples run with a throw-away scratch script (not committed, not an implementation).

## 12. What this document does not do

It decides nothing for the Owner and records no decision-log entry. It changes no contract, accepted decision, R18/R20 text, F1/F2/F3 signature, result code, field mapping, check order or lock order. It creates no column, table, writer, file format in use, adapter, validator or canonicalizer, and authorizes no SQL, DDL, code, tests, PostgreSQL, Lab, runtime, host activity, real or guarded data, role, credential, infrastructure or Production action. It does not define S-7 mechanisms.
