# PI SHADOW V3 — Production Deployment-Topology Decision Brief

**Draft 0.2** — Draft 0.1 with Correction Patch 0.1 (M-1…M-5, W-1…W-6) applied. Change map in §10.

**Phase:** 1C-0 / E2-D04  
**Status:** DOCUMENT-ONLY DECISION BRIEF — PROPOSED / NOT APPROVED  
**Baseline:** Master Continuity R10.13; Collaboration Protocol 2.0 active (2.1 draft not installed); Register Draft 0.60; Human Decision Sheet Draft 0.44; Access Ledger Contract Draft 2.4; Production V3 Integration Proposal Draft 0.8; UID Producer/Broker Contract Draft 0.6.

## 1. Purpose

Да се идентифицират конкретните owner decisions, необходими за преминаване от логически Production V3 integration design към deployment-specific design.

Този документ не избира непотвърдени production стойности и не разрешава implementation, Lab промени или deployment.

Трябва да бъдат решени три свързани, но отделни въпроса:

1. Production Access Ledger — canonical location и configuration source.
2. Coordinator и worker — deployment/unit topology.
3. Trusted Ledger writer — OS principal и отношението му към coordinator/helper/worker.

## 2. Accepted decisions, requirements and constraints — DO NOT REOPEN

Each item carries its source category. Owner-accepted decisions are not mixed with Proposal constraints or documentary status labels.

**Owner-accepted decisions (exact scope as stated):**

- HD-E2-D04-ABORT-02 — ACCEPTED, responsibility boundary only: one trusted V3 launch coordinator carries orchestration and failure-reconciliation responsibility. It does not approve a second Ledger, UID journal, proxy, or independent recovery authority.
- HD-E2-09 — ACCEPTED: worker uses a per-invocation UID-pool lease; worker is a direct broker client; no broker proxy; broker authorization principal is `(unit, InvocationID)`.
- HD-E2-D04-UNIT-IDENTITY-03 (Option A) with HD-E2-D04-UNIT-SCOPE-05 (Option B) — ACCEPTED: a distinct, globally non-reused worker-unit identity for every durable Ledger launch/resume attempt.
- HD-E2-D04-ORDER-04 — ACCEPTED, Option A, event ordering only:

  `systemd unit activation → actual PIDFD / GetUnitByPIDFD() InvocationID attestation + cgroup cross-check → independent E2 read-only gate → durable Access Ledger append → worker ExecStart`

**Accepted security requirement:**

- OS-level Access Ledger sole-writer boundary: one OS-enforced writer principal; the worker has no Ledger file or directory mutation authority.

**Accepted responsibility:**

- `recover_uncertain()` belongs to the same trusted writer identity as append/commit. This does not authorize a recovery trigger, automatic recovery or a mutation procedure.

**Proposal constraints — NOT APPROVED** (stated in Proposal Draft 0.8, including its proposed logical topology; not owner-accepted architecture):

- E2 remains an independent read-only observer (canonical E2 design source; the ORDER-04 gate itself is accepted).
- The Access Ledger remains the single scientific launch-authorization source.
- No general-purpose orchestration layer is created.

**Documentary status labels** (not independent architectural decisions; exact status and scope are preserved from the governing source):

- UID Producer/Broker Contract Draft 0.6 §3 (`ExecStartPre=!`) — NOT ADOPTED.
- `OPEN`, `NOT APPROVED` and `NOT AUTHORIZED` as stated in §9.

## 3. Decision D-01 — Production Ledger location and configuration source

### Въпрос

Кой е единственият authoritative configuration source за production Access Ledger path и къде се намира canonical Ledger?

### Допустими design направления

**Option A — Existing V3 configuration authority**

Използва се вече съществуващата V3 configuration authority, ако бъде установена и доказано подходяща.

No existing production configuration authority was identified in the bounded inspected scope. Option A is therefore a conditional candidate, not an evidenced existing production source. It may be retained only if a real existing configuration authority is identified and shown to be suitable.

**Option B — Dedicated deployment configuration**

Ако няма подходяща съществуваща authority, предлага се отделна deployment configuration entry, която определя един canonical path.

### Непроменяеми условия

- Един configuration source of truth.
- Един canonical production Ledger path.
- Coordinator/writer и read-only consumers използват същата конфигурационна стойност.
- Не се дублира path в различни unit files, helper scripts или worker configuration.
- Не се използват Phase 1A `PISHADOW_REGISTRY_DIR`, test/measurement paths, V2 paths или collector paths като подразбиращи се production стойности.
- Не се създава втори Ledger или паралелен journal.

### Coupling with D-03

D-01 must be resolved together with D-03. The current store requires mutation authority over the Ledger parent directory, not merely append permission on the Ledger file: intent-marker/sidecar creation, unlink, rename, and recovery-related directory operations are part of the effective security boundary.

No candidate path may be accepted if its parent-directory chain cannot be identified and evaluated as part of the same authorization boundary.

**Owner decision:** OPEN.

Конкретният path и configuration key не се попълват без установена deployment структура.

## 4. Decision D-02 — Coordinator and worker topology

### Въпрос

Как coordinator responsibility се разполага спрямо worker systemd units?

### Вече установено

Логическата архитектура изисква:

- един coordinator responsibility owner;
- отделна worker identity за всеки durable launch/resume;
- действителна systemd InvocationID, получена след activation;
- pre-start attestation и E2 gate преди durable Ledger append;
- worker `ExecStart` само след успешен durable append.

### Deployment choices to resolve

**A. Coordinator lifecycle**

Да се определи дали coordinator ще бъде:

- persistent V3 control service; или
- on-demand launch coordinator process.

Изборът трябва да покрива failure reconciliation, coordinator interruption и resume ownership. Не се приема, че persistent daemon е необходим само защото е по-удобен.

**Scope of owner review for D-02 (M-5).** D-02.B (worker-unit mechanism) and D-02.C (pre-start process/credential mapping) are not yet owner-selection questions. A concrete technical proposal and feasibility review are required before presenting either as an owner decision.

The current owner-review scope is limited to D-02.A and confirmation of the required invariants and constraints. The technical proposal must address the accepted unit-identity and ORDER-04 requirements without assuming an implementation mechanism. §6 items 3 and 6 can be satisfied only after that proposal and a recorded owner decision.

**B. Worker unit model — technical proposal required before owner decision**

Да се определи механизмът за отделна systemd worker-unit identity за всяка durable launch/resume операция.

Изборът трябва да доказва non-reuse и действителното PIDFD/InvocationID binding. Не се приема предварително static, template или transient unit механизъм.

The current Contract `_UNIT` expression rejects conventional template-instance unit names containing `@`. Template-instance units are therefore incompatible with the current Ledger contract unless a separate Ledger contract change is proposed and accepted; no such change is currently proposed.

A static unique-name unit is syntactically compatible with the current expression but remains NOT PROVEN: no V3 design establishes unit-file generation, daemon-reload, cleanup, or durable attempt-name binding.

A transient unit also remains NOT PROVEN: transient-unit lifetime does not itself establish permanent historical non-reuse across stop/reboot, and no V3 caller/design currently proves the required durable attempt binding.

No unit mechanism is selected.

**C. Pre-start execution mapping — technical proposal required before owner decision**

Да се установи къде се изпълняват attestation, E2 gate и Ledger append, така че:

- да се запази действителната worker unit/InvocationID връзка;
- helper да не работи под leased target UID;
- helper да не се превръща във втори writer principal;
- да не се нарушава независимостта на E2.

`ExecStartPre=!` не е одобрен механизъм. Не се избира алтернативен systemd механизъм без отделна техническа обосновка.

HD-E2-D04-ORDER-04 Option A accepts the event ordering only. Its reference to a short-lived pre-start helper describes the event's position in the sequence; it does not approve `ExecStartPre=`, `ExecStartPre=!`, another systemd directive, a helper process model, or a credential mechanism.

The remaining technical question is which feasible mechanism can implement the accepted order while preserving PIDFD provenance, actual systemd InvocationID attestation, cgroup cross-checking, independent E2 observation, and the OS-level writer boundary.

**Owner decision:** OPEN.

## 5. Decision D-03 — Trusted writer OS principal

### Въпрос

Коя е deployment identity на единствения trusted Ledger writer и как се свързва тя с coordinator и pre-start helper?

### Задължителен security model

| Role | Ledger mutation |
|---|---|
| Trusted coordinator/writer principal | Sole permitted writer |
| Pre-start helper (if used) | No independent Ledger mutation authority and no separate writer principal. Any Ledger mutation must execute under the trusted writer principal; never under the leased worker UID. The concrete process/credential mapping and mechanism remain OPEN and require feasibility evidence. |
| `v3-research` | DENIED. A separately justified control role under HD-E2-09 does not grant Ledger mutation authority. |
| Workers and other non-privileged processes | DENIED direct Ledger write, replacement, rename, unlink, or parent-directory mutation authority. |
| E2 observer | Read-only. Must use the existing `load_state()` read-only API; must not instantiate `Ledger()` as a read-only shortcut (the current `Ledger()` path opens the file with `O_RDWR`). |
| Broker | No Ledger mutation. Any read-only Ledger access must use `load_state()`, not `Ledger()` (same reason). |

The OS-level sole-writer requirement remains the governing boundary.

Trusted writer authority включва не само append към файла, а необходимите parent-directory операции според текущия store implementation.

| Role | Owns | Must not do |
|---|---|---|
| UID-pool authority | UID lease allocation and lifecycle; durable UID-lease/attempt correlation where supported by the existing authority | Mutate the Access Ledger or be replaced by Ledger state |

Do not create a second UID journal or naming registry. The current V3 UID-pool producer and its durable `launch_attempt_ref` capability remain unproven.

### Нерешени deployment choices

- Дали coordinator и writer са един process или отделни process contexts под един и същ trusted OS principal.
- Ако има helper — как той изпълнява writer операцията под същия principal, без да използва leased worker UID.
- Как се защитава writer executable/configuration/control channel от worker modification или impersonation.
- Как се доказва effective authorization за Ledger file и parent directory.

Не се избира предварително `root`, `v3-research`, `pishadow-data` или нов service account.

**Owner decision:** OPEN.

Конкретни UID/GID, account, owner/group/mode, ACL, capabilities, mount и sandbox остават OPEN до обоснован deployment design и последващо evidence.

## 6. Required output before a permission review

Преди path-specific permissions review трябва да има:

1. Един canonical Ledger path и един configuration source.
2. Определен coordinator deployment model.
3. Определен worker-unit identity model.
4. Ясна process/credential relationship между coordinator, writer и helper.
5. Доказуемо разграничение между writer principal и leased worker UID.
6. Ясно определен actual unit/InvocationID attestation path.

Едва тогава има смисъл да се планира ограничена read-only проверка на реалните права и ефективната OS authorization.

A path-specific permissions review may be scheduled only after D-01, D-02, and D-03 have been recorded as accepted owner decisions in the Human Decision Sheet or an equivalent authoritative owner decision record.

The review must use those recorded values and the actual proposed process topology. A draft brief, a technical proposal, or a Claude challenge result is not an owner decision record.

The six existing permissions-review requirements remain unchanged.

## 7. Explicit non-decisions

Този brief не избира:

- production path или configuration key;
- systemd unit names или activation mechanism;
- service account, UID/GID или UID range;
- file/directory permissions, ACL или capabilities;
- mount, namespace или sandbox;
- E2 persistence location/schema;
- recovery trigger/procedure;
- implementation caller или production deployment.

Тези стойности не се попълват с placeholders, представени като реални решения.

## 8. Success criteria for documentary review

Brief-ът е готов за owner review, ако:

- трите decision domains са разграничени;
- всяка опция е съвместима с приетите decisions;
- няма предположени production стойности;
- няма нова source-of-truth структура;
- няма скрито одобрение на systemd механизм;
- няма разширяване на implementation authority;
- всички нерешени dependencies са изрично изброени (виж по-долу).

The following dependencies remain OPEN or NOT PROVEN and must not be treated as solved by this brief:

1. Production Ledger path and configuration source.
2. UID-pool producer capability and durable `launch_attempt_ref` correlation.
3. Pending-activation reservation and crash/uncertain-outcome reconciliation.
4. Actual PIDFD provenance and the effective authorization needed for the systemd identity lookup.
5. Recovery's three-way classification and the exact trigger/procedure for each outcome; same-writer responsibility alone does not define recovery behavior.
6. E2 persistence, schema, lineage, and durable terminal evidence.
7. Broker PIDFD validation and per-invocation FD recipient isolation.
8. Concrete coordinator/writer/helper process and credential mapping.
9. Effective file and parent-directory authorization for the selected production path.
10. Unit creation, identity non-reuse, activation failure, cleanup, and lifetime behavior for whichever mechanism is eventually proposed.

This list records dependencies; it does not authorize their implementation or resolve them by assumption.

## 9. Current authority boundary

E2-D04: OPEN.  
G0-VAL-E2: OPEN.  
G0: OPEN.  
D6.6b: NOT APPROVED.  
Pre-start Ledger append: NOT AUTHORIZED.  
Per-Class Draft 0.12: NOT APPROVED.  
HD-E2-01…08: OPEN.  
HD-E2-09, RUNNING-01, ABORT-02 (responsibility boundary only), UNIT-IDENTITY-03, ORDER-04 Option A (event ordering only), UNIT-SCOPE-05 Option B, OS-level sole-writer requirement and same-writer `recover_uncertain()` responsibility: ACCEPTED, unchanged.  
Broker Draft 0.6 §3 `ExecStartPre=!`: NOT ADOPTED.

This brief is a proposal for owner decisions only. It does not authorize implementation, tests, DB/runtime access, permission changes, production operations, commit or push.

## 10. Change map (Draft 0.1 → Draft 0.2)

| Patch item | Where applied |
|---|---|
| M-1 helper row | §5 table, helper row replaced |
| M-2 `v3-research` / non-privileged | §5 table: `v3-research` row replaced; "Experiment worker" and "Other untrusted processes" rows merged into "Workers and other non-privileged processes" |
| M-3 unit-mechanism constraints | §4 D-02.B, three paragraphs added |
| M-4 path/writer coupling | §3, new subsection "Coupling with D-03" |
| M-5 technical design before owner decision | §4, scope-of-review note before B; B and C headings marked "technical proposal required before owner decision"; clarification that §6 items 3 and 6 depend on it (consistency note beyond the patch text) |
| W-1 classification | §2 rewritten by source category; content preserved |
| W-2 ORDER-04 vs mechanism | §4 D-02.C, two paragraphs added |
| W-3 UID-pool authority | §5, second table and sentence added |
| W-4 dependency list | §8 criterion reworded; ten-item list added before §9 |
| W-5 permissions review gate | §6, three paragraphs added |
| W-6 Option A and `load_state()` | §3 Option A paragraph; §5 E2 and Broker rows |
| Gate preservation | §9 extended with the full unchanged list |

No accepted decision or gate was changed. No production path, configuration key, unit name, account, UID/GID, permission, ACL, capability, sandbox, persistence location or implementation mechanism is selected. No new source of truth, Ledger, journal, proxy, coordinator or writer principal is introduced.
