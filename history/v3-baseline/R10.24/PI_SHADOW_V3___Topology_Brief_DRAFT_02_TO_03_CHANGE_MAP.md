# Production Deployment-Topology Decision Brief — Draft 0.2 → Draft 0.3 change map

Draft 0.2: SHA-256 `13f9c4421a379d5bf9efe67f9ec6ce35e38e2f5915bb3f72556803cb3c06811d` (preserved unchanged). Draft 0.3: `PI_SHADOW_V3___Production_Deployment-Topology_Decision_Brief_DRAFT_03.md`. Status: PROPOSED / NOT APPROVED. Format kept: LF with final newline (as Draft 0.2).

| # | Draft 0.2 location | Draft 0.3 location | Class | Change | Reason / source |
|---|---|---|---|---|---|
| 1 | Header; baseline line (Master R10.13, Protocol 2.0 "active") | Header; §2 | UPDATED | Baseline now Master R10.22/R10.23 records on Lab; "Protocol 2.0 active" not repeated | R10.22/R10.23 Current State §5: Protocol copy `NOT VERIFIED` |
| 2 | §1 Purpose | §1 | KEPT, narrowed | Adds that the brief does not force all five subdomains into owner decisions | Task requirement |
| 3 | §2 Accepted decisions (list) | §3 | EXTENDED | Adds Option A, Alternative 1 + Reading X, Variant A, UID-pool authority scope; UNIT-SCOPE-05 old final sentence marked superseded by Variant A; classification discrepancy preserved | Master R10.22 §§40–42; Owner Decision Record R10.19 §9; Draft 0.4 |
| 4 | — | §2 | NEW | Source verification, hashes, latest-version result, source-age caveat (R10.12 sources predate Option A / Alt 1 / Variant A) | Task requirement; inventory file |
| 5 | — | §3.3 | NEW | Global non-reuse audit `CLOSED — NOT PROVEN`, proof obligation OPEN, Variant A is not proof of a name-generation mechanism | Task requirement; Master §45, Draft 0.4 §7 |
| 6 | §3 D-01 | §5.1 | RESTRUCTURED | Per-domain schema (status / facts / assumptions / dependencies / security / alternatives / readiness); no value added | Task requirement |
| 7 | §4 D-02 (A/B/C) | §§5.2–5.4 | SPLIT + RESTRUCTURED | A, B, C assessed separately; B and C marked not ready; D-02.A cross-referenced to Review 0.6 (options A/B/C, record PENDING) | Task requirement; Review 0.6 |
| 8 | §4.2 template instance vs `_UNIT` | §5.3 | KEPT | Evidence class and source pointers updated; static/transient `NOT PROVEN` kept; duplicate-activation not inspected | Contract 2.4; Draft 0.4 §8 |
| 9 | §5 D-03 role table | §5.5 | KEPT | Role table preserved (helper no independent writer principal; `v3-research` DENIED; E2/broker read-only via `load_state()`) | Contract 2.4 §4; Proposal 0.8 §6 |
| 10 | §6 Required output before permissions review | §10 | KEPT unchanged in substance | Restated | Draft 0.2 §6 |
| 11 | §7 Explicit non-decisions | §11 | KEPT | Restated; adds unit-name encoding/prefix/suffix | Draft 0.4 §9 |
| 12 | §8 Success criteria + ten OPEN items | §12 | UPDATED | Ten items kept; item 10 adds the global non-reuse proof obligation | Task requirement |
| 13 | §9 Authority boundary | §13 | UPDATED | Adds Protocol 2.1, Draft 0.4 status, Variant A neutral status | R10.23 Current State §4 |
| 14 | — | §§6–9 | NEW | Readiness matrix, dependency graph, owner agenda (2 ready items), wait-list (4 items) | Task requirement |
| 15 | §10 change map 0.1→0.2 | — | DROPPED | Replaced by this file | — |

## Textual corrections found while drafting (not changes to sources)
- Two self-introduced imprecisions were corrected before delivery: an inferred rationale about `/proc` for the helper-UID rule (replaced by the Contract §4.3 wording) and an untracked-code line citation (replaced by the Mapping Draft 0.4 citation). Both are recorded in the internal review (F-1, F-2).
