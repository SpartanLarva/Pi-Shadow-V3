# V3-RESEARCH-ARCH-001-R50-C1 — DL-059 restore-barrier clarification R1, erratum 01

**Status: APPEND-ONLY EXPLANATORY ERRATUM. IT CHANGES NO DECISION, NO NORMATIVE TEXT AND NO ACCEPTED FILE.**

**Task:** V3-RESEARCH-ARCH-001-R55-C2-R1-C2
**Date:** 2026-12-29

## 1. What this erratum corrects

| Item | Identity |
|---|---|
| Accepted document | `reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1.md`, blob `aa18e0b0ead23dc5264064fef6c0684be90bf619` (accepted under DL-060); not edited |
| Decisions cited | DL-059 and DL-060 in `DECISION_LOG.md` (both OWNER-ACCEPTED 2026-12-28) |
| Pinned baseline | `reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md`, blob `1f02e3888dd561fd379340296e2847f59d50dd1d`; not edited |

## 2. The discrepancy

Section 5, step (b), of the accepted document (line 57 of that blob) reads:

> b. wait until every already-started application-writer transaction has committed or rolled back;

DL-059 states the drain requirement as: "wait for every already-started writer transaction to complete (commit or rollback)". It scopes admission stop and re-enable to application writers ("stop admission of new application-writer operations"; "keep application writers stopped … then re-enable them"), but the drain to every already-started writer transaction.

The proposed §6.6 and §8.1 replacement text in the accepted document (its sections 6.1 and 6.2) already says "every already-started writer transaction". Step (b) in section 5 is therefore an internal explanatory inconsistency with DL-059 and with the accepted replacement text, not a new policy question.

## 3. The correction

Section 5 step (b) is clarified to read:

> wait until every already-started writer transaction has committed or rolled back;

## 4. Scopes that stay distinct

- Admission stop (step a) and re-enable (step e), and keeping writers stopped (step d), are scoped to application writers, exactly as in DL-059.
- The drain (step b) covers every already-started writer transaction, exactly as in DL-059. It is not narrowed to application-writer transactions.

## 5. What this erratum does not change

- Steps (a), (c), (d) and (e) of section 5 are unchanged.
- The accepted §§6.6 and 8.1 replacement text (sections 6.1 and 6.2 of the accepted document) is unchanged.
- All other content of the accepted document is unchanged, including the OPEN status of the non-F4 relationship between the retained under-slot-lock statement and §7.4 P0.
- DL-059, DL-060, the pinned baseline and the accepted document are not modified. No decision is made or changed.
- It defines no policy for F9 or any individual non-F4 writer.
- It adds no mechanism and no enforcement claim. The mechanism that stops admission, proves the drain and re-enables writers remains NOT SELECTED, and its real enforcement remains NOT VERIFIED.
- It authorizes no SQL, database, Lab, runtime, rollout, deployment or Production activity.

## 6. Reading rule

Where section 5 step (b) of the accepted document and this erratum differ, this erratum states the intended wording, consistent with DL-059. The accepted file keeps its original text as historical evidence.
