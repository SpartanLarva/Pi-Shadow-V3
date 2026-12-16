# PHASE 1C-0 / E2-D04 — SYSTEMD 259.5 LOCAL DOCUMENTATION EVIDENCE SUPPLEMENT — DRAFT 0.3

Status: DRAFT 0.3 / DOCUMENTARY EVIDENCE SUPPLEMENT / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION
Date: 2026-12-15 (owner timezone Europe/Sofia).
Author: Claude (technical executor and challenger). Submitted for ChatGPT review.
Successor note: Draft 0.3 supersedes Draft 0.2 (SHA-256 `ccc871c6ae23fdf65401a0f54089f3be12949a94af4d7300e7fd4f7feac2f50e`, preserved unchanged). The only substantive change is in §4 item 6: the local excerpt is restored verbatim as `\x2d`, and the general `\xNN` notation is identified as explanatory notation, not a local quotation.
Successor note: Draft 0.2 supersedes Draft 0.1 (SHA-256 `d8bc7585dccd5afb33b12b033331914ff2e1bc2cb38325e7c0122c2bb90f8609`, preserved unchanged). The only substantive change is the precision correction in §4 item 6 (generic form `\xNN`); all other content is unchanged.
Supplements (does not edit): `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_AND_CONSTRAINTS_DRAFT_02.md`, SHA-256 `cf78dc7012f01b3bdafcfa46d92dc73889edcd3bdb4caa8fdc3cc450a2d59165`, requirement R2 (systemd unit-name constraints) and the related systemd constraints cited there. Draft 0.2 is preserved unchanged.

## 1. Provenance and nature of this evidence

This supplement records the result of the owner-approved, limited, read-only Lab verification of the installed systemd version and its local man pages, executed by Claude on 2026-12-15 and reported in the conversation. It is executor-reported evidence. It is not an independent execution by ChatGPT and no independent execution is claimed. It records the reported facts only; no missing systemd rule is inferred from general knowledge.

## 2. Installed systemd (as reported)

| Item | Reported value |
|---|---|
| `systemctl --version` | `systemd 259 (259.5-0ubuntu3.4)` |
| Package | `systemd 259.5-0ubuntu3.4 amd64` |
| Package status | `install ok installed` |
| Upstream version / distribution revision | upstream `259.5`; distribution revision `-0ubuntu3.4` |
| Operating system | Ubuntu 26.04 LTS (`/etc/os-release` `PRETTY_NAME`, `VERSION_ID=26.04`) |
| Executables | `/usr/bin/systemctl` and `/usr/lib/systemd/systemd`, each owned by package `systemd` (`dpkg -S`) |

## 3. Local man pages (as reported)

| Page | Path | Size | SHA-256 of the original local file | Form |
|---|---|---|---|---|
| `systemd.unit(5)` | `/usr/share/man/man5/systemd.unit.5.gz` | 28,679 bytes | `33c6ff4fe7113b5ed24b4dc534eb49a53978d53245a31b47cc95dcb2db6abaf9` | gzip-compressed |
| `systemd-escape(1)` | `/usr/share/man/man1/systemd-escape.1.gz` | 1,880 bytes | `d6e656a22e056b64bb11ea54ab70237990b9c555e4e93a7eee058f79040a0b37` | gzip-compressed |

Both files are owned by package `systemd` (revision `259.5-0ubuntu3.4`) and their rendered footer reads `systemd 259.5`. Hashes are of the compressed originals as installed; the documentation was not modified, copied over, regenerated or installed.

## 4. Seven verification results (as reported)

Result values: `CONFIRMED`, `CONTRADICTED`, `NOT DOCUMENTED`. Locators are section headings of the rendered local man pages; excerpts are short fragments of the local text.

| # | Claim in Draft 0.2 | Local section | Local excerpt | Result |
|---|---|---|---|---|
| 1 | Valid unit-name prefix characters | `systemd.unit(5)`, DESCRIPTION (valid unit names paragraph) | prefix "must consist of one or more valid characters (ASCII letters, digits, ":", "-", "_", ".", and "\")" | CONFIRMED |
| 2 | Maximum total name length, including suffix | same paragraph | "The total length of the unit name including the suffix must not exceed 255 characters." | CONFIRMED |
| 3 | Supported unit suffixes | same paragraph | suffix "must be one of ".service", ".socket", ".device", ".mount", ".automount", ".swap", ".target", ".path", ".timer", ".slice", or ".scope"" | CONFIRMED |
| 4 | Template `@` structure and instance naming | `systemd.unit(5)`, DESCRIPTION (instance name paragraph) | "A template unit must have a single "@" at the end of the unit name prefix"; the full name is formed "by inserting the instance name between "@" and the unit type suffix" | CONFIRMED for the `@` structure. Instance-name character rules: NOT DOCUMENTED (the only related local statement is that a `DefaultInstance=` string "must be usable as instance identifier") |
| 5 | Template fallback behavior | `systemd.unit(5)`, DESCRIPTION (template instantiation paragraph) | if no file by the literal name is found and the name contains "@", systemd looks for the template with the instance string removed; example `getty@tty3.service` then `getty@.service` | CONFIRMED |
| 6 | String escaping rules | `systemd.unit(5)`, STRING ESCAPING FOR INCLUSION IN UNIT NAMES | "/" is replaced by "-"; "all other characters which are not ASCII alphanumerics, ":", "_" or "." are replaced by C-style "\x2d" escapes"; "." is escaped when it would be the first character; the escaping "is fully reversible, as long as it is known whether the escaped string was a path" | CONFIRMED. The local excerpt gives `\x2d` as an example. In the general C-style `\xNN` notation, a literal `-` maps to `\x2d` by implication because `-` is not in the kept set; the text does not state a separate dedicated rule for `-` |
| 7 | `--unescape`, `--mangle`, `--path` semantics relevant to reversibility | `systemd-escape(1)`, DESCRIPTION and OPTIONS | `--unescape`: "undo the escaping, reversing the operation"; `--mangle`: "only escape characters that are obviously not escaped yet, and possibly automatically append an appropriate unit type suffix"; `--path`: removes leading, trailing and duplicate "/" characters and no-op "." components, removes leading ".." components for absolute paths, and after simplification "the path must not contain ".."" | CONFIRMED |

Reported local details beyond the Draft 0.2 summaries:
- `--mangle` may append a unit type suffix to the string.
- `--path` simplifies path input, including the handling of `..` (leading `..` removed for absolute paths; a remaining `..` is not allowed).
- These details do not contradict Draft 0.2 ("`--mangle` is not a plain inverse"; "`--path` simplifies its input").

## 5. Comparison with the upstream documentation cited in Draft 0.2

No contradiction was found between the installed 259.5 local documentation and the Draft 0.2 summaries of upstream systemd 259.6 and systemd 262 for the seven items above. The comparison was semantic, not byte-for-byte: the upstream pages were previously read through a summarizing fetch tool (Draft 0.2 §3, S1–S3), and no complete page-to-page comparison of the local and upstream pages was performed.

## 6. Evidence limitations (preserved)

- Case sensitivity of unit names: NOT DOCUMENTED in the inspected sections of `systemd.unit(5)`; in the inspected parts of `systemd-escape(1)` no rule was seen (the whole page was not read).
- Instance-name character rules: NOT DOCUMENTED.
- Behavior when activation of an already-loaded unit name is requested: NOT VERIFIED.
- The upstream "Since v261" note under the 259.6 page header (Draft 0.2 §3, §10) remains unresolved; it was not checked in the local text.
- The local text was compared only for the seven items above; other differences between 259.5, 259.6 and 262 were not assessed.
- The verification read documentation only; it did not observe runtime behavior of the installed systemd.
- Evidence is executor-reported (Claude); it is not independent ChatGPT execution.

## 7. Status treatment

This supplement states that the seven documented constraints above are confirmed against the installed Lab systemd 259.5 local documentation. It does not claim and must not be read as claiming:
- that all of R2 is closed (instance-name rules and case-sensitivity remain open for R2 and R3);
- that case sensitivity is established;
- that template instance rules are established;
- that an encoding, prefix, suffix, namespace or unit mechanism is selected;
- that a reversible mapping is implemented or proven for any selected encoding;
- that Option B is resolved.

It changes no accepted decision, status or gate: E2-D04, G0-VAL-E2, G0 OPEN; D6.6b NOT APPROVED; windows 2–4 NOT PROVEN reconcilable / NOT PROVEN unreconcilable; G-D OPEN / NOT PROVEN; G-E and G-F unchanged; implementation NOT AUTHORIZED; production NOT APPROVED / NOT AUTHORIZED.

## 8. Scope and verification of this supplement

Documentary only. This task created one standalone file. It did not modify Draft 0.2, Master R10.17, Current State or any other document, and performed no unit, journal, runtime, DB, Ledger, code, test, configuration, service, commit or push operation. The Lab read-only verification it records used only version, package-ownership and file-hash queries and reading of the two man pages; it listed and inspected no units.

## 9. Non-authorization statement

This supplement authorizes no implementation, code, test, configuration, systemd/runtime action, DB or Ledger access, registry, manifest, metadata store or persistence mechanism, lifecycle/lease/release/reuse mechanism, production action, commit or push. It selects no prefix, suffix, encoding or unit mechanism, and it does not approve Draft 0.2 for implementation.