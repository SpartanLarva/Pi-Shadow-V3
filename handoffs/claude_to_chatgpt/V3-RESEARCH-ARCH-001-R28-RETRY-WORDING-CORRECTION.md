# V3-RESEARCH-ARCH-001-R28 — Retry wording correction note

**Task ID:** V3-RESEARCH-ARCH-001-R30 (part A)
**Corrects:** `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R28-REPORT.md` (not edited; byte-for-byte unchanged)
**Basis:** R28 independent review finding R28-R01; R29 report §4 and R29 independent review
**Date:** 2026-12-24

## Nature of this note

These are **wording corrections only**. They do not define retry behavior for a failed or abandoned checkpoint, and they do not change the conditional arithmetic assumptions of R28 section 5 (one R27 commit equals one journal event; four mandatory events per successful checkpoint; the 200/500/1,000 → 50/125/250 conditional equivalents). The R28 report remains the historical record; where it differs, this note states the intended meaning.

## Correction 1 — same-operation retry sentence

Location: R28 report, section 1, line 31, which reads: "Same-operation retries add zero events: the same operation identity and identical payload return the already-committed event (§7)."

Replacement:

> A repeated append of an already-committed event operation, with the same operation identity and identical canonical payload, returns or references the existing event and adds no second logical event (R22-R1 §7); this does not describe retrying a failed or abandoned checkpoint, whose checkpoint-ID reuse, event count and event sequence are NOT SPECIFIED (R22-R1 §6).

## Correction 2 — assumption A3

Location: R28 report, section 5, line 96, which reads: "A3: no optional failure/abandonment events, no epoch/recovery events (`E_x = 0`), and no retried checkpoint contributes events."

Replacement:

> A3: the equivalent workload contains no failed or abandoned checkpoints, no optional failure or abandonment events and no epoch/recovery events (`E_x = 0`); retries of failed or abandoned checkpoints are therefore not part of this conditional arithmetic.

## What this note does not do

- It does not define failed-checkpoint retry policy: checkpoint-ID reuse, event count and event sequence stay NOT SPECIFIED and open (R22-R1 §6).
- It does not select an event vocabulary or freeze a journal schema; the four R22-R1 event names remain PROPOSED.
- It does not alter any decision (DL-032 through DL-036), any Owner-reserved matter or NEXT_ACTIONS item 63.
