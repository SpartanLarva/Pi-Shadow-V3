# V3-RESEARCH-ARCH-001-R22-R1 — Independent review

**Review date:** 2026-12-23  
**Reviewed source commit:** `675cea97ebe166f52715a79806f1a3f3f6707502`  
**Source branch:** `review/V3-RESEARCH-ARCH-001-R21-independent-review`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R22-R1-independent-review`  
**Governing Owner decision:** DL-035  
**Review scope:** R22-R1 protocol document, compared with R22, R20 §§15/18–20, R21 execution evidence/review, R18 logical artifact contract and DL-032–DL-035. No Lab access, code, DDL, backup operation or test execution.

## 1. Verdict

**PASS WITH LIMITATIONS — R22-R1 resolves the material documentary defects identified in the R22 review and is suitable as the current proposed logical protocol baseline. It is not yet a physical implementation/DDL contract.**

R22-R1 preserves DL-035 and does not add a second-disk/server requirement. It correctly distinguishes independence from the PostgreSQL PITR boundary from protection against physical host/device loss.

## 2. Verification of prior findings

| Prior finding | R22-R1 disposition |
|---|---|
| R22-R01 — checkpoint cut/barrier was underspecified | **RESOLVED AT LOGICAL LEVEL.** §4 now fences new FINALIZED transitions, drains in-flight finalizations, establishes the database recovery anchor and consistent finalized-reference view, captures and verifies the complete immutable manifest, durably appends PREPARING, then releases the barrier. It correctly does not require holding the barrier throughout a potentially long backup, provided the selected backup can reproduce the exact anchor. |
| R22-R02 — hash chain overclaimed tail-truncation detection | **RESOLVED.** §8 distinguishes record integrity, internal chain integrity and latest-head/rollback integrity. It correctly states that a hash chain alone cannot detect truncation to an earlier valid prefix and requires an independently retained head commitment/replica/backup anchor for that property. |
| R22-R03 — fencing/idempotency after rollback was underspecified | **RESOLVED AT LOGICAL LEVEL.** §§5 and 7 define operation identity/payload behavior, journal recovery epoch, stale-writer rejection and read-only/fail-closed behavior until the restored head is reconciled or a new epoch is explicitly established. |
| R22-R04 — RECOVERABLE failure domain was ambiguous | **RESOLVED.** §9 distinguishes within-host database/artifact recovery from host/device-loss recovery and expressly states that same-device co-location does not protect against loss of that device. |
| R22-R05 — selector did not verify journal freshness | **RESOLVED.** §10 requires latest-head verification against the independent anchor when rollback/truncation protection is claimed and forbids treating a local last event as authoritative when freshness cannot be established. |

## 3. Consistency with accepted architecture and evidence

- **DL-035:** R22-R1 treats the external append-only journal as Owner-accepted authority outside the PostgreSQL PITR boundary. It does not reopen that decision.
- **DL-032 / DL-033:** PostgreSQL remains the Research State Store; the journal is a narrow checkpoint-control record, not a second research-state database.
- **DL-034 / R18:** The journal binds immutable artifact identities, generation locators, digests and lengths; it does not weaken finalized artifact lifecycle, quarantine or lineage rules.
- **R20 §18.2:** R22-R1 preserves manifest-before-PREPARING and RECOVERABLE-last ordering, and makes the checkpoint barrier/cut explicit.
- **R21 evidence:** R22-R1 correctly treats the successful synthetic PoC as evidence for the direction only. It does not claim production journal behavior, power-loss durability or data-volume device behavior.
- **Resource concern:** No second physical disk or server is mandated. Same-host placement remains possible, with the corresponding device-loss limitation disclosed.

## 4. Remaining physical-design obligations (not defects in this logical revision)

These items are intentionally left open, but must be resolved before DDL/adapter implementation:

1. **Journal/head-anchor publication atomicity.** The chosen implementation must define the order and commit semantics between appending a journal event and advancing its independently retained head commitment. A crash between those operations must leave an unambiguous pending/uncommitted state or fail closed; it must never accept an event as committed on one side only.
2. **Head-anchor failure domain.** The implementation must state whether the independent head anchor is protected only against local journal-file damage or also against whole-device rollback/loss. A second file on the same device may detect isolated journal-file truncation but cannot protect against loss/rollback of the whole device.
3. **Barrier/anchor proof.** The selected PostgreSQL backup/PITR method must prove that the restored anchor yields exactly the finalized-reference set used to construct the manifest. R21's small PoC is not a production workload or concurrency proof.
4. **Physical durability and backup.** Exact journal location, append primitive, fsync/rename behavior, independent journal backup, retention, recovery runbook and RPO/RTO remain unselected.
5. **Risk evidence:** Data-volume device-specific behavior and power-loss/device-cache durability remain NOT VERIFIED.

The first two items should be carried into the eventual physical design as mandatory acceptance criteria. They do not require selecting hardware now.

## 5. Scope and safety

R22-R1 authorizes no DDL, production adapter, journal writer, backup implementation, Lab modification, deployment, bot-plane integration or Production action. It preserves the existing single research computer / separate bot computer topology and does not introduce any V2 readers/workers.

No tests were run in this review. This is a document and contract review only.

## 6. Final disposition

- R22 initial draft: **PASS WITH LIMITATIONS**, with R22-R01 through R22-R05.
- R22-R1: **PASS WITH LIMITATIONS**; prior material documentary findings resolved at logical level.
- Current proposed journal protocol baseline: **R22-R1**.
- Owner decision DL-035: **UNCHANGED / IN FORCE**.
- Physical journal technology, placement, independent head-anchor mechanism and failure-domain provisioning: **OPEN**.
- Data-volume POSIX behavior and power-loss durability: **NOT VERIFIED**.
- DDL, adapter implementation and Production: **NOT AUTHORIZED**.

Next justified action: carry the R22-R1 baseline into the next bounded physical-design pass, resolving journal/head-anchor commit atomicity and selecting a minimal implementation profile only after its failure domain and available storage are evidenced. Do not start implementation from this review alone.
