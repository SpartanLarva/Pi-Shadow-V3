# Phase 1C-0 --- VERIFY-AT-LEASE E2 Human Decision Sheet (DRAFT 0.44)

**Статус:** HUMAN DECISION WORKSHEET --- HD-E2-09 AND THREE PRIOR E2-D04
DECISIONS ACCEPTED; HD-E2-D04-ORDER-04 ACCEPTED (OPTION A);
HD-E2-D04-UNIT-SCOPE-05 ACCEPTED (OPTION B); OS-LEVEL LEDGER
SOLE-WRITER AND SAME-WRITER `recover_uncertain()` RESPONSIBILITY ACCEPTED;
HD-E2-01...08 REMAIN OPEN; NOT
A PHASE APPROVAL.\
**Свързан критерий:** `G0-VAL-E2`.\
**Основен design source:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md`.\
**Current continuity:** `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R10.12.md`.\
**Current integration contract:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_24.md`.\
**Current integration proposal:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_08.md`.\
**Current register:**
`PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_060.md` (local candidate).\
**Current supporting broker contract:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_06.md` (only §§2 and 4 relied on; §3 NOT ADOPTED).\
**Historical independent review task (R10.11 package; successor review task not prepared in this repair):**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_INDEPENDENT_DOCUMENTARY_REVIEW_TASK_DRAFT_06.md`.\
**G0:** OPEN. **G0-VAL-E2:** OPEN. **D6.6b:** NOT APPROVED.

## 1. Цел и правила

Този лист събира само въпросите, по които е необходимо изрично човешко
решение или приемане на остатъчен риск. Той не прехвърля техническия
дизайн върху човека и не иска човешки избор на конкретни команди,
библиотеки или enumeration инструменти.

-   Непопълнен ред означава **OPEN**, а не подразбиращо се съгласие.
-   Не се приема решение само защото е предложено в дизайн документ.
-   Решенията се записват с точен scope, условие, приет остатъчен риск,
    acceptance criterion, нужни доказателства и trigger за повторен
    review.
-   Когато решението зависи от реални Lab paths/namespaces/visibility,
    първо е необходима отделно разрешена read-only inventory. Този лист
    не разрешава такава inventory.
-   Техническите методи и evidence contracts се подготвят документално;
    човешкото решение е за scope, policy, authority и приемане на риска.

## 2. Решения за човешко приемане

### HD-E2-01 --- Pending signals / timers (E2-D07)

**Въпрос:** Да бъдат ли pending signals/timers задължителен E2 клас,
условен клас или изрично изключени от първоначалния declared scope?

-   Източниковата формулировка е „там, където са приложими и проверими".
-   Не се допуска implementation convenience да реши задължителността.
-   Ако са задължителни, техните точни subtypes, scope и observability
    contract трябва да бъдат дефинирани преди приемане на surface.
-   Ако са условни/изключени, това трябва да бъде изрично записано като
    scope limitation и остатъчен риск.

**Human decision:** OPEN\
**Решение / избран scope:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Приет остатъчен риск:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Acceptance criterion / доказателство:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

### HD-E2-02 --- Приемане на точния declared scope след inventory (E2-D01...D03, D11)

**Въпрос:** След като бъде изготвен и независимо прегледан точният
read-only inventory, приема ли се конкретният списък от paths,
namespaces, mount views и observer visibility като E2 declared scope?

Това решение не може да бъде взето коректно само от настоящите
документи. Преди него трябва да има: - изчерпателен списък на principal
scratch/work roots и shared writable locations; - mount/namespace views
и ограниченията им; - PID/procfs, IPC/socket и memory-backed
visibility; - declared scope срещу реално постижима actual coverage; -
изрично изброени exclusions и непокрити области.

**Human decision:** OPEN --- DEPENDS ON SEPARATELY AUTHORIZED READ-ONLY
INVENTORY\
**Приет declared scope / exclusions:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Приет остатъчен риск от непокрита видимост:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Acceptance criterion:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

### HD-E2-03 --- Residual object и attribution risk policy (E2-D10)

**Въпрос:** Приема ли се предложената fail-closed посока за обект, който
е legitimate/system object, residual object или не може надеждно да бъде
приписан на target UID?

Техническият дизайн трябва да предложи проверими attribution критерии и
отделни класове. Човешкото решение е за допустимия residual risk и
последствията при: - доказано приписан residual; - legitimate/system
object; - attribution uncertainty; - недостатъчно доказателство за
разграничаване.

Не се допуска автоматично сливане с D6E/R16 attribution classes.

**Human decision:** OPEN\
**Приета policy граница:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Приет остатъчен риск:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Acceptance criterion / evidence threshold:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

### HD-E2-04 --- Timeout и operational-cost envelope (E2-D09)

**Въпрос:** Какъв operational cost и максимално време за E2 проверка са
приемливи, след като design предложи измерим completion contract и
benchmark plan?

Техническият екип трябва да предложи budget, измерване и последствията
от превишаването му. Човешкото решение приема или отхвърля предложената
цена/граница; стойност не се измисля предварително.

**Human decision:** OPEN --- DEPENDS ON DESIGN + MEASUREMENT PROPOSAL\
**Приет timeout/budget:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Приет operational cost / trade-off:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Acceptance criterion:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

### HD-E2-05 --- Overall-result aggregation / precedence

**Въпрос:** Приема ли се конкретното правило за общ резултат, когато
различни per-class outcomes възникнат в едно E2 изпълнение?

Първо трябва да бъде представен точен aggregation proposal с всички
комбинации, включително конфликтни и едновременни резултати. До това
решение няма приет приоритет, tie-break или silent fallback към CLEAN.

**Human decision:** OPEN --- DEPENDS ON COMPLETE AGGREGATION PROPOSAL\
**Прието aggregation rule/version:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Приет остатъчен риск:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Acceptance criterion:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

### HD-E2-06 --- Downstream lifecycle authority за non-clean резултати (F-01)

**Въпрос:** Кой вече съществуващ компонент/owner носи отговорност да
наложи fail-closed disposition след E2 non-clean резултат и да осигури,
че UID не се предоставя повторно?

E2 остава read-only observer. То не извършва `QUARANTINED`/`FREE`
transition, не пише Access Ledger и не управлява pool lifecycle. Не се
създава нов component или паралелен source of truth само за удобство.

**Human decision:** OPEN --- DEPENDS ON AUTHORITY / RESPONSIBILITY
PROPOSAL\
**Одобрен съществуващ owner/component:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Доказателство за disposition и връзка с E2 result:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Reviewer:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

### HD-E2-07 --- Evidence ownership, persistence и reviewer (F-02)

**Въпрос:** Приема ли се конкретният evidence contract, persistence
location и отговорностите за observation evidence и отделното downstream
disposition/action evidence?

Трябва да бъдат предложени: - E2 observation record schema/version; -
persistence и retention/integrity boundary; - връзка към downstream
disposition evidence без смесване на двата записа; - owner и независим
reviewer; - гаранция, че Access Ledger остава единственият exclusivity
authority.

**Human decision:** OPEN --- DEPENDS ON EVIDENCE CONTRACT PROPOSAL\
**Одобрена schema/version:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Одобрено persistence/retention:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Evidence owner / independent reviewer:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

### HD-E2-09 --- Process-role reconciliation: `v3-research` versus per-invocation UID lease (E2-D04 / D6.6b)

**Въпрос:** Приема ли се actual experiment worker да работи под
per-invocation lease-owned UID от V3 UID pool, като `v3-research` се
запазва само за launcher/control роля, ако такава роля е отделно
обоснована? Това би стеснило/заменило по-ранното owner-accepted решение
system unit-ът на експеримента да използва `User=v3-research`.

-   Историческият модел: system unit `User=v3-research`; experiment
    process tree е broker client.
-   По-късната D6.6b посока: per-invocation UID lease, `FREE → LEASED`
    преди unit start и VERIFY-AT-LEASE; static pool е предпочитан, но не
    окончателно избран.
-   При текущия E2 whole-visible-`/proc` RUID/EUID/SUID scan
    shared/stable worker UID не може да бъде приравнен към exclusive
    per-invocation UID без lifecycle и visibility доказателства.
-   Не се предполага broker proxy или допълнителен процесен слой.

**Human decision:** ACCEPTED --- OWNER DECISION, 2026-12-13\
**Решение / избран process-role model:** Actual experiment worker работи
под per-invocation leased UID от V3 UID pool. По-ранното решение system
unit-ът на worker-а да използва `User=v3-research` е стеснено/заменено.
`v3-research` остава само ако има доказана отделна launcher/control
нужда. Worker-ът се свързва директно с broker-а; proxy/data-forwarding
process не се одобрява. Broker authorization principal остава
`(unit, InvocationID)`, а leased UID е OS isolation identity.\
**Приет остатъчен риск:** Това е process-role архитектурно решение, не
доказателство за работеща изолация. D6.6b pool/journal/recovery, FD
recipient isolation, broker PIDFD/systemd support, E2 mapping/credential
semantics и G0 оставащи условия не са одобрени.\
**Acceptance criterion / доказателство:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_BROKER_PEER_IDENTITY_AND_INVOCATION_BINDING_ADJUDICATION_DRAFT_01.md` (historical pointer; file is not present in the historical R10.9 document set reviewed at that time and is not relied on as current evidence)
--- documentary adjudication only; independent technical review and
required G1/G2 evidence remain outstanding.

### HD-E2-08 --- Root/M2 exclusion и остатъчен риск (E2-D12 / G0-JA)

**Въпрос:** Приема ли се изрично root/M2 да останат извън заявената E2
защитна граница и да не се твърди GP3 или TD-2 prevention guarantee?

Това е изрично човешко решение за граница на защита и остатъчен риск. Не
може да се третира като технически доказана защита.

**Human decision:** OPEN\
**Приемам / не приемам изключването:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Точна формулировка на приетата граница:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Приет остатъчен риск:**
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## 3. Извън човешкия избор --- документална/техническа работа

Следните не са въпроси, които човек трябва да решава на ниво
implementation detail. Те трябва да бъдат подготвени като доказуеми
предложения и представени за review:

-   E2-D04: process enumeration/snapshot, RUID/EUID/SUID attribution,
    race и completeness contract.
-   E2-D05: per-type read-only enumeration/visibility/ownership contract
    за memfd, IPC, sockets и message queues.
-   E2-D06: `at`/`cron`/transient systemd subtypes, ownership и
    „unfinished" semantics.
-   E2-D08: permission/visibility/race failure taxonomy и non-clean
    classification.
-   Per-class evidence fields, completeness boundary и actual coverage
    reporting.
-   Конкретният aggregation proposal за HD-E2-05.
-   Конкретните evidence schema/persistence и authority proposals за
    HD-E2-06/07.

Технически предложенията трябва да бъдат source-grounded и да посочват
OPEN факти. Lab-specific факти се събират само след отделно изрично
разрешение за read-only inventory.

## 4. Зависимости и ред за решаване

1.  Подготвяне на документалните enumeration, attribution, failure и
    evidence proposals без Lab assumptions.
2.  Отделно разрешение, ако е необходима read-only Lab inventory; без
    нея точният scope не се представя като установен.
3.  Независим review на консолидираната E2 Design Specification и на
    proposals.
4.  Човешки решения HD-E2-01...08, с актуализиране на E2-D01...D12 и
    G0-VAL-E2.
5.  Само след пълно G0 review и изрично приемане може да се обсъжда
    отделна техническа фаза. Този лист не разрешава изпълнение.

## 5. Decision record format

За всяко прието решение се записват: - Decision ID; - точен текст на
решението и declared scope; - дата/версия; - прието условие; - приет
остатъчен риск; - acceptance criterion; - изисквано G1/G2 evidence и
verification phase; - owner и reviewer; - re-review trigger; - статус
според приложимия M2 process.

Историческият празен template от Draft 0.1 не съдържа предварително
приети решения; той не описва текущия decision state.

## 6. Статус и ограничения

-   Всички HD-E2-01...HD-E2-08 са OPEN.
-   E2-D01...D12 остават OPEN.
-   Трите cross-cutting точки остават OPEN.
-   G0-VAL-E2 остава OPEN; G0 остава OPEN; D6.6b остава NOT APPROVED.
-   Няма G0 approval, policy acceptance или runtime proof.
-   Няма разрешение за Claude execution, Lab inventory, sandbox,
    команди, тестове, DB/ledger/runtime промени,
    permissions/mount/systemd/root действия, Production, commit/push или
    Phase 1C-1.

## Historical addendum --- Draft 0.2 change log --- register pointer synchronization

-   Updated the current register reference from Draft 0.5 to Draft 0.8.
-   No decision field was populated, removed or reinterpreted.
    HD-E2-01...HD-E2-08 remain OPEN; this worksheet remains NOT APPROVED
    / NOT ACCEPTED.
-   No policy acceptance, residual-risk acceptance, G0 closure or
    execution permission is implied.

## Historical addendum --- Draft 0.3 change log --- current register pointer synchronization

-   Updates the current register pointer from Draft 0.8 to Draft 0.10.
-   No decision field was populated, removed or reinterpreted.
    HD-E2-01...HD-E2-08 remain OPEN; this worksheet remains NOT APPROVED
    / NOT ACCEPTED.
-   No policy acceptance, residual-risk acceptance, G0 closure or
    execution permission is implied.

## Historical addendum --- Draft 0.4 change log --- current register pointer synchronization

-   Updates the current register pointer in the header from Register
    Draft 0.10 to Register Draft 0.17.
-   No decision field was populated, removed or reinterpreted.
    HD-E2-01...HD-E2-08 remain OPEN; this worksheet remains NOT APPROVED
    / NOT ACCEPTED.
-   Historical Draft 0.2 and Draft 0.3 change-log entries are retained
    as historical facts.
-   No policy acceptance, residual-risk acceptance, G0 closure,
    declared-scope acceptance or execution permission is implied.

## Historical addendum --- Draft 0.5 change log --- current register pointer only

Draft 0.5 changes only the document title/version and the current
register pointer in the header, from Register Draft 0.17 to Register
Draft 0.20. All decision fields remain untouched and OPEN; no
HD-E2-01...08 decision, policy acceptance, residual-risk acceptance, G0
approval, technical approval or execution permission is created. G0 and
G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED.

**Source/provenance limitation:** this revision was prepared from the
complete conversation-side text export of Human Decision Sheet Draft
0.4. The raw source bytes of Draft 0.4 were not available for
byte-for-byte verification in this working session. Therefore Draft
0.5's content lineage is text-export-derived; no claim is made that the
source bytes of Draft 0.4 were independently verified.

## Historical addendum --- Draft 0.6 change log --- current register pointer only

Draft 0.6 updates only the current register pointer in the header from
Register Draft 0.20 to Register Draft 0.21. No HD-E2-01...HD-E2-08
decision field was populated, removed or reinterpreted; all remain OPEN.
G0 and G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED. This pointer
update is not technical approval, policy acceptance, residual-risk
acceptance, G0 closure or execution permission.

## Historical addendum --- Draft 0.7 change log --- current register pointer only

Draft 0.7 updates only the current register pointer in the header from
Register Draft 0.21 to Register Draft 0.22. No HD-E2-01...HD-E2-08
decision field was populated, removed or reinterpreted; all remain OPEN.
G0 and G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED. This pointer
update is not technical approval, policy acceptance, residual-risk
acceptance, G0 closure or execution permission.

## Historical addendum --- Draft 0.8 change log --- current register pointer only

Draft 0.8 updates only the current register pointer from Register Draft
0.22 to Register Draft 0.23. The owner decision on the E2-D04 target UID
authority coordinate is recorded in the supplementary technical decision
proposal and Register; it is not one of HD-E2-01...HD-E2-08 and does not
populate or alter any of those decision fields. All HD-E2-01...08 remain
OPEN. G0/G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED.

## Historical addendum --- Draft 0.9 change log

Draft 0.9 updates only the current register pointer from Register Draft
0.23 to Register Draft 0.24. No HD-E2-01...HD-E2-08 decision field was
populated, removed or reinterpreted; all remain OPEN. The owner
separately authorized a bounded read-only Claude source-inspection task;
that authorization is recorded in Register Draft 0.24 and does not
populate any Human Decision Sheet field or authorize runtime/DB
operations. G0/G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED.

## Historical addendum --- Draft 0.10 change log --- current register pointer only

Draft 0.10 updates only the current register pointer from Register Draft
0.24 to Register Draft 0.25. No HD-E2-01...HD-E2-08 decision field was
populated, removed or reinterpreted; all remain OPEN. The Claude
source-trace result is recorded in the Register and does not constitute
a human decision or acceptance. G0/G0-VAL-E2 remain OPEN; D6.6b remains
NOT APPROVED.

## Historical addendum --- Draft 0.11 change log --- current register pointer only

Draft 0.11 updates only the current register pointer from Register Draft
0.25 to Register Draft 0.26. No HD-E2-01...HD-E2-08 decision field was
populated, removed or reinterpreted; all remain OPEN. The
owner-confirmed V3-owned UID producer/launcher boundary is recorded in
the Register and a supplementary working contract proposal; it does not
populate any Human Decision Sheet decision field or constitute technical
approval, policy acceptance, G0 closure or execution permission.
G0/G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED.

## Historical addendum --- Draft 0.12 change log --- pointer-only synchronization

-   Updated the current register pointer to Register Draft 0.27.
-   No human decision field was populated, removed or reinterpreted.
-   HD-E2-01...HD-E2-08 remain OPEN; this worksheet remains NOT APPROVED
    / NOT ACCEPTED.
-   The UID-role/pre-execution review findings are technical design
    inputs, not owner decisions or acceptance of residual risk.

## Historical addendum --- Draft 0.13 change log --- process-role decision added

-   Historical Draft 0.13 created HD-E2-09 as an OPEN owner decision and
    pointed to Register Draft 0.28.
-   In Draft 0.14, HD-E2-09 is accepted by the owner on 2026-12-13;
    HD-E2-01...08 remain OPEN. This does not constitute phase or
    technical approval.
-   No provisioning mode, broker proxy, process tier, technical
    approval, G0 closure or execution authority is selected or granted.

## Historical addendum --- Draft 0.14 decision record

HD-E2-09 is accepted by the owner on 2026-12-13. No other HD-E2 decision
is changed. The accepted process-role model and its limitations are
recorded in
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_BROKER_PEER_IDENTITY_AND_INVOCATION_BINDING_ADJUDICATION_DRAFT_01.md` (historical pointer; file is not present in the historical R10.9 document set reviewed at that time and is not relied on as current evidence).
This acceptance does not approve D6.6b, G0, G0-VAL-E2, broker
implementation, E2 technical semantics, or runtime execution.

## Historical addendum --- Current status after HD-E2-09

-   HD-E2-09: ACCEPTED --- per-invocation V3 UID-pool worker;
    `v3-research` only if a separately justified control/launcher role
    is required; direct worker-to-broker connection; no proxy; broker
    principal `(unit, InvocationID)`.
-   HD-E2-01...08: OPEN.
-   E2-D04/E2-D03/E2-D11, G0-VAL-E2 and G0: OPEN.
-   D6.6b: NOT APPROVED. Pool-backed worker identity is selected as an
    architectural direction; pool journal, lifecycle, FD recipient
    isolation and evidence remain unapproved.
-   Per-Class Draft 0.12: unchanged / NOT APPROVED.

## Historical addendum --- Draft 0.15 pointer synchronization

Pointer-only update to Register Draft 0.30. HD-E2-09 remains ACCEPTED;
HD-E2-01...08 remain OPEN. The systemd `ExecStartPre=!` gate is only a
technical candidate and creates no new human decision or approval. G0,
G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED.

## Historical addendum --- Draft 0.16 pointer synchronization

Pointer-only update to Register Draft 0.31. HD-E2-09 remains ACCEPTED;
HD-E2-01...08 remain OPEN. The `ExecStartPre=!` gate and reuse-only
Ledger writer path are technical candidates, not human decisions or
approvals. G0/G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED.

## Historical addendum --- Draft 0.17 pointer synchronization

Pointer-only update to Register Draft 0.32. HD-E2-09 remains ACCEPTED;
HD-E2-01...08 remain OPEN. The Claude source-inspection task is a
bounded read-only handoff proposal, not executed or approved as runtime
work. No human decision changed.

## Historical addendum --- Draft 0.18 --- pointer-only source-report update

Pointer-only update to Register Draft 0.33. Records no new human
decision. HD-E2-09 remains ACCEPTED; HD-E2-01...08 remain OPEN. The
Claude source-only report is adjudicated as
`PARTIAL LIBRARY CAPABILITY ONLY`; this does not approve the Access
Ledger writer, systemd pre-start gate, broker implementation, E2
semantics, G0, G0-VAL-E2 or D6.6b. No runtime or implementation
authority is created.

## Historical addendum --- Draft 0.19 --- pointer-only integration-contract update

Pointer-only update to Register Draft 0.34 and Access Ledger
Launch-Writer Integration Contract Draft 0.1. No new human decision is
recorded. HD-E2-09 remains ACCEPTED; HD-E2-01...08 remain OPEN. The
pre-start writer and append order remain NOT APPROVED. In particular,
`_prep_launch` `RUNNING` semantics and the authorized abort/recovery
caller must be source-adjudicated before the pre-start append can be
accepted. No implementation/runtime authority is created.

## Historical addendum --- Draft 0.20 --- pointer-only RUNNING-semantics handoff update

Pointer-only update to Register Draft 0.35. The Claude read-only handoff
for `_prep_launch` / `RUNNING`, downstream consumers and abort/resume
lifecycle is prepared but not executed. No new human decision is
recorded. HD-E2-09 remains ACCEPTED; HD-E2-01...08 remain OPEN.
Pre-start Ledger append remains NOT APPROVED pending source evidence. No
implementation/runtime authority is created.

## Historical addendum --- Draft 0.21 --- E2-D04 Ledger state meaning and abort/recovery authority (superseded)

This section records two unresolved owner decisions raised by the
source-only adjudication
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_RUNNING_SEMANTICS_AND_ABORT_RESUME_SOURCE_ADJUDICATION_DRAFT_01.md`.
It does not imply acceptance.

### HD-E2-D04-RUNNING-01 --- Domain meaning of Access Ledger `RUNNING`

**Status: OPEN --- owner decision required.**

The inspected code treats `RUNNING` as a durable launch authorization
with an active lease; it does not prove that the worker has started. The
inspected documentation does not define the domain meaning.

**Decision required:** explicitly select whether `RUNNING` means:

-   **Authorization/lease recorded:** a durable launch authorization
    exists and its lease is active; the state does not assert worker
    execution. If selected, explicitly accept that lease time starts at
    Ledger append and includes pre-start delay.
-   **Worker started:** the state asserts that the worker has actually
    begun execution. If selected, the proposed pre-start append is
    semantically incompatible and must not be used.

No new state or silent reinterpretation is proposed.

### HD-E2-D04-ABORT-02 --- Trusted abort and recovery authority

**Status: OPEN --- owner decision required.**

The source search found no production caller that owns compensation
after successful Ledger append but failed worker start.

**Decision required:** identify the single trusted component and trigger
that owns: - `close(outcome="aborted")` after append but before
successful worker start/activation; - crash recovery in that interval; -
reconciliation of uncertain append outcomes using evidence, not
exception type alone; - any subsequent `resume`, with a new `launch_id`
and the required new invocation identity.

The authority boundary and failure/retry behavior must be documented
before implementation approval. This worksheet does not select a
component or authorize it.

**Related technical blocker (not a separate human decision in this
worksheet):** the source report says `unit` is globally unique across
Ledger history. The integration contract must reconcile this with
systemd unit-name reuse/restart behavior before implementation.

No other human decision changes. HD-E2-09 remains ACCEPTED;
HD-E2-01...08 remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b
remains NOT APPROVED.

## Historical addendum --- Draft 0.22 --- owner decisions accepted for E2-D04 (2026-12-13)

The owner explicitly accepted both decisions below in the conversation
on 2026-12-13. Acceptance is limited to the domain meaning and
responsibility boundary stated; it is not implementation or phase
approval.

### HD-E2-D04-RUNNING-01 --- Domain meaning of Access Ledger `RUNNING`

**Human decision: ACCEPTED --- OWNER DECISION, 2026-12-13.**

**Selected meaning:** `RUNNING` means durable authorization/lease
recorded. It means the Ledger launch authorization has been durably
recorded and its lease is active; it does not assert that the worker has
started or is executing.

**Accepted timing consequence:** the lease clock begins at the durable
Ledger append and includes pre-start delay. It must not be silently
restarted or extended after worker start.

**Boundary:** no new Ledger state/schema is authorized. The source-only
report's verdict remains `SEMANTICS UNRESOLVED` as a report of what the
inspected source/docs independently defined; this owner decision
supplies the domain meaning. Pre-start append remains NOT APPROVED
pending the remaining technical gates.

### HD-E2-D04-ABORT-02 --- Trusted abort and recovery authority

**Human decision: ACCEPTED --- OWNER DECISION, 2026-12-13
(responsibility boundary only).**

**Selected responsibility owner:** one trusted V3 launch coordinator is
the sole component responsible for controlling append → activation/start
and for coordinating reconciliation when activation or worker start
fails, or when append outcome is uncertain. No second Ledger, journal,
proxy or independent recovery authority is created by this decision.

**Still OPEN before implementation:** exact evidence-based trigger for
`close(outcome="aborted")`; how the coordinator detects and recovers
from its own/process/host interruption; how uncertain append is resolved
without blind retry; idempotency; and the subsequent `resume` protocol
(including fresh per-attempt identities). Absence of a worker or timeout
alone is not sufficient proof that the append is absent or the UID is
releasable. Historical Draft 0.21 wording (superseded by the later owner-accepted
same-writer responsibility): `recover_uncertain()` was described as an
operator recovery action
unless a separate approved design explicitly changes that boundary.

### Related technical blocker --- permanent `unit` uniqueness

The source report says Ledger `unit` is globally unique across history.
The relationship between that rule and stable/reused systemd unit names
remains OPEN. Do not relax uniqueness or invent a unit naming scheme
without source/design review and explicit owner acceptance.

### Status after Draft 0.22

-   HD-E2-09: ACCEPTED.
-   HD-E2-D04-RUNNING-01: ACCEPTED.
-   HD-E2-D04-ABORT-02: ACCEPTED for responsibility boundary only;
    detailed trigger/crash recovery protocol OPEN.
-   HD-E2-01...08: OPEN.
-   E2-D04, G0-VAL-E2 and G0: OPEN.
-   D6.6b: NOT APPROVED.
-   Per-Class Draft 0.12: unchanged / NOT APPROVED.
-   Pre-start Ledger append: NOT APPROVED.
-   Owner reports updated document upload to Lab; no independent Lab
    verification is claimed.

## Historical addendum --- Draft 0.23 --- next bounded technical review (no new owner decision)

The owner agreed to proceed with the source-only review of Ledger
permanent/global `unit` uniqueness against the actual V3 systemd unit
lifecycle. The review task is:

`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_LEDGER_UNIT_IDENTITY_AND_SYSTEMD_REUSE_INSPECTION_TASK_DRAFT_01.md`

This is not a request for an additional human policy decision yet.
Claude must first establish whether the actual V3 source/design uses
stable reusable unit names, per-attempt unit names, template instances,
transient units, or leaves the lifecycle unspecified. General systemd
capability is not proof of V3 design intent.

No uniqueness relaxation or naming scheme is selected. If the report is
incompatible or unresolved, return the evidence for owner review; do not
implement a workaround. A compatible result closes only this one
documentary blocker. Pre-start append remains NOT APPROVED. All existing
G0/D6.6b and Per-Class statuses remain unchanged.

## Historical addendum --- Draft 0.24 --- unit-lifecycle source-review disposition (no new owner decision)

Claude's source-only report dated 2026-12-13T11:41Z returned
`UNRESOLVED — UNIT LIFECYCLE NOT SPECIFIED`.

The report establishes, within its inspected Ledger source, that each
launch/resume requires a globally new `unit`, `launch_id` and
`invocation_id`; those indexes are not cleared by close, lapse, expiry
or resume. It did not find a V3 experiment worker unit, launcher,
template/ transient definition, production caller or restart/retry
design. `protocols/results/` and `review_archives/` were excluded from
that inspection. The only found service/timer pair is an unrelated
collector.

**No new human decision is requested or inferred in this worksheet
revision.** The next step is a bounded read-only search of only those
two excluded V3 repository areas for authoritative lifecycle evidence.
If no accepted V3 design is found, the remaining design choice will be
returned for explicit owner decision. No naming scheme or uniqueness
relaxation is selected.

**Status unchanged:** HD-E2-09 and the two D04 decisions ACCEPTED;
HD-E2-01...08 OPEN; E2-D04/G0/G0-VAL-E2 OPEN; D6.6b NOT APPROVED;
Per-Class Draft 0.12 unchanged / NOT APPROVED; pre-start Ledger append
NOT APPROVED.

## Historical addendum --- Draft 0.25 --- owner decision: worker-unit identity per attempt

### Evidence basis

Claude's bounded source-only inspection dated 2026-12-13T11:54Z found no
authoritative V3 unit-lifecycle design in `protocols/results/` and
`review_archives/`. The search of `protocols/results/` covered textual
files only; numeric/binary `parquet`, `npz` and `npy` files were not
searched. The review archives contained historical copies of Ledger
source/tests/docs and review diffs, not an accepted worker lifecycle
decision.

The current Ledger source behavior, as reported in the earlier source
inspection, requires a globally new `unit`, `launch_id` and
`invocation_id` for every launch/resume record. The indexes persist
through close, lapse and expiry and are reconstructed by replay.

### HD-E2-D04-UNIT-IDENTITY-03 --- worker unit identity cardinality

**Decision (owner accepted 2026-12-13):** What is the identity
cardinality of a worker systemd unit relative to Access Ledger
launch/resume records?

**ACCEPTED --- OPTION A**

**Accepted choice: A --- one distinct worker-unit identity per
launch/resume attempt.**

-   **A --- Per-attempt identity (ACCEPTED):** every Ledger launch or
    resume record is associated with a fresh, globally non-reused worker
    unit name/identity. This preserves current Ledger uniqueness.
-   **B --- Stable unit reuse:** one worker unit name is reused across
    multiple launch/resume records. This conflicts with current Ledger
    uniqueness and would require a separate Ledger identity-contract
    review before it could be considered.
-   **C --- Defer / unresolved:** no unit identity cardinality is
    accepted; the gate remains OPEN and pre-start append remains NOT
    APPROVED.

**Scope of this decision:** semantic identity cardinality only. It does
not choose static, template-instance, transient, or another systemd
creation mechanism. It does not decide how names are generated, prove
systemd behavior, approve a launcher, or authorize implementation.

**Acceptance evidence required after choice A:** a separate technical
design must show that every launch/resume attempt receives a fresh unit
name, that the actual unit and InvocationID are obtained from trusted
systemd evidence rather than caller-supplied strings, and that retries,
systemd restarts, concurrent launches and failed activation cannot reuse
or misbind an identity.

**Residual risk:** a distinct unit name alone is not authentication.
Broker authorization must continue to rely on the accepted
unit/InvocationID binding chain and Access Ledger authorization; UID
lease identity remains a separate OS-isolation identity.

**Current status:** ACCEPTED --- OPTION A, per-attempt identity. Owner
confirmation received 2026-12-13. Pre-start Ledger append remains NOT
APPROVED.

### Decision record

Owner choice: A --- one distinct worker-unit identity per Ledger
launch/resume attempt.

Date / reference: 2026-12-13 --- explicit owner acceptance.

Conditions or rejected alternatives: stable unit-name reuse is not
accepted; static/template/transient creation mechanism remains OPEN.

## Historical addendum --- Draft 0.26 --- decision status update

`HD-E2-D04-UNIT-IDENTITY-03` is ACCEPTED --- OPTION A. Each Ledger
launch/resume attempt receives a distinct, globally non-reused worker
systemd unit identity. The owner confirmed acceptance on 2026-12-13 and
reported the R9.1 document set uploaded to Lab; this upload is
owner-reported, not independently verified.

The decision does not select a unit-creation mechanism and does not
approve implementation, tests, runtime, DB, permissions, production, G0
closure or D6.6b. Exact systemd mechanics and all remaining E2-D04
technical gates remain OPEN.

## Historical addendum --- Draft 0.27 --- owner decision: exact pre-start event order

### Evidence basis

Claude's source-only mechanism report dated 2026-12-13T12:09Z returned
`NO CANDIDATE PROVEN — DESIGN CONTRACT INCOMPLETE`. It found that the
current Ledger `_UNIT` expression rejects conventional template-instance
names containing `@`, while static and transient candidates are not
supported by an existing V3 launcher or unit design.

A separate check of official systemd documentation establishes: -
systemd assigns `$INVOCATION_ID` when the unit transitions from inactive
to activating or active, and passes the same value to all processes of
that unit; - `ExecStartPre=` executes before worker `ExecStart=`, and a
failing required pre-start command prevents `ExecStart=`; -
`GetUnitByPIDFD()` resolves a real PIDFD to the unit ID and
InvocationID; the method was added in systemd 253.

These facts do not prove the Lab systemd version or the feasibility of
the V3 helper's credentials and permissions.

### HD-E2-D04-ORDER-04 --- systemd activation versus worker start

**Decision requested:** confirm the exact event order needed to bind the
actual systemd InvocationID before worker execution.

**Recommended choice: A --- activate unit, attest in pre-start, append,
then start worker.**

-   **A --- Pre-start order (recommended):** systemd begins activating
    the per-attempt unit; its short-lived `ExecStartPre=` helper obtains
    actual unit/InvocationID evidence through PIDFD → `GetUnitByPIDFD()`
    and cgroup cross-check; independent E2 completes; trusted writer
    appends the Ledger launch record; only then does systemd proceed to
    worker `ExecStart=`.
-   **B --- Append before systemd unit activation:** not compatible with
    requiring the actual systemd-assigned InvocationID in the Ledger
    record unless a different authoritative pre-activation source is
    proven. Caller-supplied or locally generated values are not systemd
    attestation.
-   **C --- Defer:** keep the ordering unresolved and pre-start append
    NOT APPROVED.

**Scope:** this decision clarifies event order only. It does not approve
the `ExecStartPre=` mechanism, the exact systemd unit-creation
mechanism, writer permissions, runtime behavior, implementation, tests,
G0 or D6.6b.

**Important terminology:** systemd unit activation (transition to
`activating`) is not the same event as the worker's `ExecStart=`. The
Ledger append is proposed after unit activation/identity attestation but
before worker `ExecStart=`.

### Related unresolved identity durability

Per-attempt unit identity is already ACCEPTED. However, if activation
precedes Ledger append, the unique unit name must already be durably
reserved before activation so a crash between activation and append
cannot permit reuse. The existing proposed `launch_attempt_ref` and
future UID-pool lease record are candidates for the durable correlation
anchor, but no V3 UID-pool producer or guarantee has been proven. This
is a separate technical gate, not decided by HD-E2-D04-ORDER-04.

### Decision record

**Superseded blank template --- no owner response was recorded in this block; the accepted decision is recorded below.**

Owner choice: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Date / reference: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Conditions or rejected alternatives:
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Historical addendum --- Decision record --- HD-E2-D04-ORDER-04 (accepted)

**Owner decision:** ACCEPTED --- OPTION A.

**Decision date:** 2026-12-13 (owner confirmation in the active project
conversation).

**Accepted event order:** systemd unit activation (transition to
`activating`) → short-lived `ExecStartPre=` identity attestation using
actual PIDFD → systemd `GetUnitByPIDFD()` / unit + InvocationID
resolution and cgroup cross-check → independent E2 read-only gate →
durable Access Ledger append → worker `ExecStart=`.

**Meaning:** systemd activation and worker execution are distinct
events. The accepted order permits the Ledger record to bind to the
actual systemd-assigned InvocationID before worker code starts.
`$INVOCATION_ID` remains corroborating consistency data only, not
authorization by itself.

**Strict scope:** this accepts event ordering only. It does NOT approve
`ExecStartPre=` implementation, static/transient/template unit
selection, unit-name generation, UID-pool behavior, writer
credentials/permissions, runtime/API availability on Lab, E2
implementation, crash recovery, tests, G0/G0-VAL-E2, D6.6b, production,
or pre-start Ledger append execution. All remain subject to documentary
proof and their existing gates.

**Still-open hard blocker:** a durable, pre-activation, globally
non-reused attempt identity/name anchor must exist before systemd
consumes the unit name. A crash after activation but before Ledger
append must not permit name reuse. The existing `launch_attempt_ref` and
UID-pool lease record remain candidates only; no such V3
producer/guarantee is proven. Do not create a second registry/journal.

**Next technical action:** execute the prepared bounded read-only
source/document review for durable pre-activation attempt identity,
unit-name mapping, systemd version/API evidence and failure/recovery
windows.

## Historical addendum --- Draft 0.29 --- continuity pointer synchronization

The current register pointer is updated to Decision & Criteria Register
Draft 0.44. The accepted owner decision HD-E2-D04-ORDER-04 (Option A)
and its strict scope are unchanged. This revision does not approve
implementation, unit mechanism, permissions, runtime, tests,
G0/G0-VAL-E2, D6.6b, production, or execution of pre-start Ledger
append.

## Historical addendum --- Draft 0.30 --- scope of non-reuse for pre-append activations

### Evidence basis: bounded Claude read-only report (2026-12-13T13:06Z)

The report inspected `/home/lab/pishadow_v3`, branch `main`, HEAD
`d0f4d1581f08df5c54cec14849de086327051f23`. In the searched file/path
scope it found no producer for `launch_attempt_ref`, UID-pool lease
records, planned unit names or a pre-activation reservation. It reports
that Ledger uniqueness for `unit`, `launch_id` and `invocation_id` is
enforced only after append. The report did not inspect `/tmp/Project`,
did not inspect the named Phase 1A `registry/` files, and did not read
the host's systemd version or runtime. Its negative findings are bounded
to the stated search scope; they are not repository-wide or host-wide
absence claims.

The report states that an activation which never reaches Ledger append
has no corresponding Ledger record, and that `find_launch` returns
`None` for an unknown unit/InvocationID. This is fail-closed for broker
authorization, but does not establish historical non-reuse of the unit
name.

### HD-E2-D04-UNIT-SCOPE-05 --- which attempts are covered by permanent unit-name non-reuse?

**Question:** Does the already accepted per-attempt identity policy
cover every systemd activation attempt, including a pre-start activation
that crashes or fails before the Access Ledger append, or only a
launch/resume attempt that reaches a durable Ledger record and may
proceed to worker `ExecStart=`?

**Option A --- extend non-reuse to every activation attempt.** Every
activation of the intended worker unit consumes a globally non-reusable
identity even if no Ledger append occurs. This requires a durable
pre-activation reservation authority and producer. The bounded report
found none in its searched scope. Selecting A does not itself authorize
a new journal, registry, Ledger record type or schema; the authority
problem would remain an explicit architecture blocker requiring a
separate proposal and owner approval.

**Option B --- retain the existing Ledger-scoped policy (recommended).**
Permanent unit-name non-reuse applies to every launch/resume attempt
that is durably appended to the Access Ledger and proceeds toward worker
`ExecStart=`. A pre-append activation that fails before the durable
append is an aborted pre-start preparation, not a Ledger launch/resume
attempt and not an authorized worker execution. It must fail closed: no
worker `ExecStart=`, no broker authorization, and no claim that a Ledger
launch exists. Reuse of that unit name may occur only after systemd has
released/unloaded the failed activation; the next activation has its own
systemd runtime-cycle InvocationID. This option explicitly accepts that
pre-append helper activations are not retained in a permanent
project-level non-reuse history. It does not weaken Ledger uniqueness
for recorded worker attempts.

**Option C --- defer.** Keep the scope unresolved; no unit mechanism or
pre-start append implementation may proceed.

**Recommendation:** Option B. It preserves the exact accepted wording
"one distinct, globally non-reused worker unit identity per Ledger
launch/resume attempt", avoids inventing a second source of truth, and
keeps unrecorded pre-start activations outside worker authorization.
Option B is a policy interpretation and requires explicit owner
acceptance; it is not assumed from the earlier decision.

**Decision scope:** identity-policy boundary only. It does not approve a
systemd unit mechanism, implementation, cleanup automation, runtime
access, permissions, tests, G0/G0-VAL-E2, D6.6b or production.

**Human decision:** ACCEPTED --- OPTION B

**Owner choice:** Option B accepted explicitly on 2026-12-13.

**Accepted residual risk / conditions:** pre-append helper-only
activations are not retained in permanent project-level identity
history. They must fail closed: no worker `ExecStart=` and no broker
authorization. Name reuse is outside the policy until systemd releases/
unloads the failed unit. Permanent non-reuse for durable Ledger
`launch`/`resume` attempts remains unchanged.

**Acceptance evidence:** explicit owner confirmation in conversation on
2026-12-13: "приемам предложеното от теб".

## Historical addendum --- Lab systemd read-only capability verification --- 2026-12-13

**Owner-reported execution:** the owner reports running the three
authorized read-only commands as `lab` at 2026-12-13T13:29Z.

  Check                     Owner-reported result
  ------------------------- -----------------------------------
  `systemctl --version`     `systemd 259 (259.5-0ubuntu3.4)`
  D-Bus Manager `Version`   `259.5-0ubuntu3.4`
  `GetUnitByPIDFD`          Present; input `h`, output `osay`
  `GetUnitByInvocationID`   Present; input `ay`, output `o`

The two version sources agree. Version and API presence are therefore
recorded as OWNER-REPORTED VERIFIED. Neither method was invoked; the
owner did not inspect caller authorization/policy or effective rights.
Introspection is not proof of permission or successful method behavior.
ChatGPT has not independently accessed Lab.

**Remaining OPEN:** actual method invocation and effective
authorization; `ExecStartPre` credentials/capabilities and Ledger write
authorization; exact unit mechanism; abort/crash/uncertain-append
recovery; E2 persistence/lineage; degraded-append reconciliation; broker
implementation and FD isolation. E2-D04/G0-VAL-E2/G0 remain OPEN; D6.6b
NOT APPROVED; pre-start Ledger append NOT APPROVED.

## Historical addendum --- Owner authorization record --- bounded read-only authorization review

**Owner agreement:** the owner agrees with the proposed next technical
step and confirms the R9.7 files were uploaded to Lab. Upload status is
OWNER-REPORTED CONFIRMED; no independent Lab verification is claimed.

**Authorized inspection scope:** read-only review of D-Bus authorization
and policy relevant to `GetUnitByPIDFD`; actual existing systemd service
credentials/capabilities and restrictions relevant to a short-lived
pre-start helper; and existing V3 Ledger writer callers, file ownership,
parent-directory ownership, modes/ACLs and write authorization.

**Explicit exclusions:** do not invoke either systemd PIDFD/InvocationID
method; do not activate/start/stop units; do not change D-Bus policy,
permissions, ownership, capabilities or service definitions; do not edit
files, run tests, mutate DB/runtime, implement, stage, commit, push or
perform production actions. If the helper does not exist, report its
effective credentials/capabilities as NOT ESTABLISHED.

This is inspection authorization only. It selects no writer principal,
helper identity, capability set, unit mechanism or architecture. All
existing OPEN/NOT APPROVED gates remain unchanged.

## Historical addendum --- Read-only authorization review outcome --- owner decision inputs

**Source:** owner-provided Claude report
`Pasted markdown(20261213-140304).md`; repository
`/home/lab/pishadow_v3`, `main`, HEAD
`d0f4d1581f08df5c54cec14849de086327051f23`, checked `2026-12-13T13:48Z`;
SHA-256
`f7cbfe52e1df0c6859724411ce9682534bea0e88b2b457b22cfc1c53f1f6b957`.
**Verdict:** `PARTIALLY PROVEN`.

### Established findings

1.  The inspected systemd D-Bus policy explicitly allows
    `GetUnitByPIDFD` and `GetUnitByInvocationID` in the default context.
    This is not a complete effective-authorization proof; local polkit
    rules and other bus/systemd checks remain unverified.
2.  No V3 coordinator, pre-start helper or worker unit is deployed in
    the inspected scope. Their effective credentials/capabilities are
    `NOT PRESENT / NOT ESTABLISHED`.
3.  No production Ledger append caller, configured Ledger path/file, or
    E2 evidence component/path was found in the inspected scope.
4.  Current directory modes and `flock` do not establish an exclusive
    OS-level Ledger writer boundary. The `lab` account is reported as a
    member of `sudo` and `lxd`.
5.  Neither systemd method was invoked; no permissions or files changed.

### Owner decision inputs --- no implicit selection

Before claiming an established authorization contract, decide or
explicitly defer:

-   **Coordinator/writer responsibility:** whether one V3-owned
    coordinator is the sole authority permitted to perform the existing
    launch/resume Ledger append, subject to the already accepted
    responsibility boundary.
-   **Ledger authority boundary:** whether the project requires an
    OS-enforced boundary denying workers and `v3-research` direct Ledger
    write/replace/rename access, and which existing project-owned
    authority/path is to own the Ledger when introduced.

This worksheet does not choose a principal, path, mode, group, ACL or
capability set. These decisions do not authorize implementation. If
deferred, the criteria remain OPEN.

**Gates unchanged:** E2-D04, G0-VAL-E2 and G0 OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT APPROVED.

## Historical addendum --- Owner decision --- OS-enforced Access Ledger writer boundary (2026-12-13)

**Decision:** ACCEPTED. The trusted V3 coordinator is the only principal
permitted to write, replace, or rename the Access Ledger. Workers,
`v3-research`, and other untrusted processes must be denied those direct
operations by OS-level authorization. Privileged system administration
is a separate trusted boundary.

This is a policy/security requirement, not implementation authorization.
No service UID, coordinator unit, Ledger path, owner/group, mode, ACL,
capability set, or enforcement mechanism is selected. `flock` and thread
locks alone are insufficient.

**Remaining proof:** identify and prove the effective OS authorization
boundary for the eventual Ledger path and coordinator identity; prove
worker and `v3-research` denial; retain the PIDFD provenance and D-Bus
authorization questions as OPEN until evidenced.

**Upload:** owner confirmed that the previous R9.9 files were uploaded
to Lab. This new Draft 0.33 file is local; upload is not confirmed.

**Gates unchanged:** E2-D04, G0-VAL-E2 and G0 OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT APPROVED as implementation permission.

## Historical addendum --- Owner-accepted OS writer boundary --- design contract status

**Owner decision (2026-12-13): ACCEPTED.** Only the trusted V3
coordinator may write, replace or rename the Access Ledger. Workers,
`v3-research` and other untrusted processes must be denied these direct
mutations by OS-level authorization. Privileged system administration is
a separate trusted boundary.

**Design contract status:** Access Ledger Integration Contract Draft 1.5
translates the accepted requirement into an operation-level allow/deny
matrix and proof obligations. It is a proposal, not implementation
approval. It does not choose service identity, UID/GID, Ledger path,
owner/group/mode/ACL, capabilities, unit mechanism or sandbox settings.

**Specific caution:** the previously reported `lab` account belongs to
`sudo` and `lxd`; the design cannot casually treat it as an ordinary
unprivileged identity. Actual process credentials, supplementary groups,
ACLs, parent-directory access, alternate paths and inherited FDs must be
proved when the real topology exists.

**Next bounded step:** source-only review of the existing V3 Ledger
append/atomic-commit implementation and repository callers/configuration
to determine its exact filesystem operation requirements. This does not
authorize host/runtime/DB/systemd/`/proc` inspection, tests,
implementation or permission changes.

**No new human choice requested in this revision.** Identity/path/rights
selection is deferred until the source feasibility review produces
bounded evidence and explicit alternatives.

**Gates unchanged:** E2-D04, G0-VAL-E2 and G0 OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT APPROVED as implementation permission.

**Historical pointers at the cited revision (superseded):** Master Continuity R10.1; Decision & Criteria
Register Draft 0.50; Access Ledger Integration Contract Draft 1.5;
Claude source-only feasibility review task Draft 0.1.

## Historical addendum --- Owner decision --- recovery responsibility (ACCEPTED)

The owner accepts that `recover_uncertain()` is performed only by the
same trusted Ledger writer identity responsible for normal
append/commit. It is not a separate permanent writer identity and not an
independent operator process. This is a responsibility allocation, not
permission to execute recovery or implement the writer.

**Basis and constraint:** the bounded source review found that
`recover_uncertain()` opens the Ledger read/write, takes an exclusive
lock, and can truncate the Ledger and rename a marker in its parent
directory. The ordinary append path also creates/removes intent markers
in that directory. Consequently, the trusted writer's current-protocol
authority includes parent-directory mutation, with the associated
broader rename/unlink risk.

**Not established:** no production Ledger path, production caller,
coordinator, worker identity, effective permissions, ACL or mount
configuration was found/inspected. OS-level allow/deny remains unproven.
The report's `PARTIALLY ESTABLISHED` verdict is bounded to its inspected
repository scope.

**Next dependency:** establish the real production path and
coordinator/worker topology from a production caller/configuration
before requesting a path-specific read-only Lab authorization
inspection. No new human choice is requested in this revision.

**Historical pointers at the cited revision (superseded):** Master Continuity R10.2; Decision & Criteria
Register Draft 0.51; Access Ledger Integration Contract Draft 1.6.

## Historical addendum --- Draft 0.36 --- production path/topology evidence outcome (2026-12-13)

**Evidence outcome:** Claude's bounded read-only Lab review returned
`NO PRODUCTION PATH/TOPOLOGY FOUND IN INSPECTED SCOPE` at
2026-12-13T14:39Z. No production Access Ledger path/configuration,
production caller, V3 coordinator, or V3 worker unit was found in the
specified repository/systemd search scope. The only filtered V3 service
was the Exchange Info collector and its timer; neither is an E2 Ledger
writer/coordinator.

**No implicit owner selection:** this result does not select a canonical
production Ledger path, coordinator unit name, service identity,
UID/GID, worker identity, directory owner/group/mode/ACL, capabilities
or sandbox. No placeholder production values are to be inferred from
Phase 1A `PISHADOW_REGISTRY_DIR`, test paths, measurement paths, or the
collector.

**Current design dependency:** a production V3 integration/deployment
design must identify the canonical Ledger path/configuration source and
the coordinator/worker topology before a path-specific read-only
permissions review can be meaningful. The accepted OS sole-writer
requirement and same-writer `recover_uncertain()` responsibility remain
in force; neither authorizes implementation.

**Decision status:** no new human policy/risk decision is recorded by
this evidence update. HD-E2-01...08 remain OPEN. E2-D04, G0-VAL-E2 and
G0 remain OPEN; D6.6b remains NOT APPROVED.

**Historical pointers at the cited revision (superseded):** Master Continuity R10.3; Decision & Criteria
Register Draft 0.52; Access Ledger Integration Contract Draft 1.7.

## Historical addendum --- Draft 0.37 --- Production V3 Integration Design Proposal (2026-12-13)

**Owner authorization:** document-only Production V3 Integration Design
Proposal preparation ACCEPTED. No implementation or deployment decision
is implied.

**Proposal pointer:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_01.md`.

The proposal defines logical roles and the proposed end-to-end flow
without selecting production path, unit, account, UID/GID, permissions,
ACL, capability, sandbox, schema or E2 persistence location.

**Unresolved technical review points:** - mapping the accepted logical
coordinator/writer responsibility to a concrete process without
weakening worker-vs-writer OS separation; - feasibility of the pre-start
helper's writer credential context while preserving the same actual
systemd unit/InvocationID binding; - reconciliation of Contract Draft
1.7 §4.1/§7 with the owner-accepted same-writer `recover_uncertain()`
responsibility; - E2 evidence persistence/lineage and broker/FD
recipient isolation.

No new owner policy or residual-risk decision is recorded. HD-E2-01...08
remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b NOT APPROVED.

## Historical addendum --- Draft 0.38 --- Proposal Draft 0.1 cross-document review

**Review result:**
`PARTIALLY ALIGNED — MATERIAL DOCUMENTARY CORRECTIONS REQUIRED BEFORE INDEPENDENT REVIEW`.

The documentary review did not identify a new policy choice requiring
owner decision. It records these technical matters as OPEN: - the
coordinator's sole authorized OS writer principal versus any separate
helper principal; - pre-start helper/E2 observer separation from the
leased target UID; - reconciliation of the current Contract Draft 1.8
§§4.1/7 recovery text with accepted same-writer responsibility in
Contract Draft 1.8 §§16.1/18.1 as cited at that historical review
snapshot (the latter is now a descriptive historical addendum, not a
current normative section); - durable pre-activation reservation lifecycle versus
accepted Ledger-scoped Option B non-reuse; - actual UID-pool producer
and `launch_attempt_ref` durability/uniqueness; - compatibility of
`launch_attempt_ref` with existing Ledger `launch_id`.

**Corrected proposal candidate:** Production V3 Integration Design
Proposal Draft 0.2.\
**Review report:** Production V3 Integration Design Cross-Document
Review Draft 0.1.

This is not independent reviewer sign-off. No human decision is changed
or newly requested. HD-E2-01...08 remain OPEN; E2-D04, G0-VAL-E2 and G0
remain OPEN; D6.6b remains NOT APPROVED. Pre-start Ledger append remains
NOT AUTHORIZED.

**Historical pointers at Draft 0.38 review snapshot (superseded):** Master
R10.5; Register 0.54; Contract 1.8; Proposal 0.2. These are preserved
for lineage only and are not the current pointers of Draft 0.40.

## Historical addendum --- addendum --- Draft 0.39 Access Ledger Contract Draft 1.9 reconciliation (superseded)

Contract Draft 1.9 aligns normative recovery responsibility with the
owner-accepted decision: `recover_uncertain()` belongs to the same
trusted Ledger writer identity as append/commit. This does not approve
an automatic invocation. Trigger, required evidence, procedure,
idempotency, crash/restart handling and resume remain OPEN; uncertain or
degraded append remains fail-closed until a separate procedure is
reviewed and approved.

The revision also reconciles pending pre-append activation correlation
with accepted Option B. Pending unit identity must not be reused while
systemd may still have the unit active/loaded or release is unproven;
this does not create permanent project-level history for a proven failed
pre-append preparation after systemd release/unload. The producer,
durability/lifecycle mechanism and crash reconciliation remain OPEN.

**Pointers recorded in Draft 0.39 (historical snapshot; superseded):**
Master R10.6 candidate; Register Draft 0.55; Access Ledger Integration
Contract Draft 1.9; Production V3 Integration Design Proposal Draft 0.3.

No new human decision is requested. Existing accepted decisions remain
unchanged. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT AUTHORIZED.

**Next review handoff:** Claude Independent Documentary Review Task Draft 0.1. This is a read-only documentary review only; it creates no human decision, implementation or runtime authority.

## Historical addendum --- Draft 0.40 --- independent review findings and synchronized local pointers (superseded by Draft 0.41)

The independent documentary review dated 2026-12-13 returned
`FAIL — MATERIAL FINDINGS`. This worksheet records the document repair
baseline only; it does not change any accepted human decision or request
a new human decision.

**Historical pointers recorded at Draft 0.40 snapshot (superseded):** Master
Continuity R10.7; Decision & Criteria Register Draft 0.56; Access Ledger
Launch-Writer Integration Contract Draft 2.0; Production V3 Integration
Design Proposal Draft 0.4. The
filename suffix for this worksheet is 41 while its document version is
0.40; the document version in the header is authoritative.

**Versioning convention:** document versions are the semantic versions
shown in each document header. Filename suffixes are monotonically
incremented artifact sequence identifiers and are not required to equal
the semantic version digits. This avoids treating the filename suffix
as the authority for the document version.

No new human decision is requested. HD-E2-09 and accepted E2-D04
decisions remain unchanged; HD-E2-01...08 remain OPEN. E2-D04,
G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start
Ledger append remains NOT AUTHORIZED.

## Historical addendum --- Draft 0.41 --- R10.8 documentary repair pointer synchronization

**Historical local pointers recorded at this draft snapshot (superseded):** Master Continuity R10.8; Decision & Criteria
Register Draft 0.57; Access Ledger Launch-Writer Integration Contract
Draft 2.1; Production V3 Integration Design Proposal Draft 0.5.
This worksheet's filename suffix is 42; semantic version 0.41 in this
header is authoritative.

The independent review of R10.7 returned `FAIL — MATERIAL FINDINGS`.
The previous three MAJOR findings were corrected in substance; one
remaining MAJOR finding concerned Contract 2.0 section identifiers.
The R10.8 repair candidate restores explicit normative subsection IDs,
marks old pointers as historical/superseded, adds the normative
coordinator/helper pre-append crash case and corrects the broker pointer.

No human decision is changed or newly requested. HD-E2-09 and accepted
E2-D04 decisions remain ACCEPTED; HD-E2-01...08 remain OPEN. E2-D04,
G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start
Ledger append remains NOT AUTHORIZED. This worksheet does not authorize
implementation, runtime, permissions or production action.

------------------------------------------------------------------------

## Historical revision record --- Draft 0.42 (filename suffix 43) --- R10.8 review reconciliation

This revision records Claude's independent documentary review of the
R10.8 package. The review returned `FAIL — MATERIAL FINDINGS (narrowed)`.
It confirmed the substantive repairs in Contract 2.1 and Proposal 0.5,
while identifying Master continuity and historical-pointer defects.
This worksheet records documentary status only; it changes no owner
decision.

Historical local pointer snapshot recorded in the Draft 0.42 revision record (not current; corrected in Draft 0.44 against the Master R10.9 closeout §34.2):
- Master Continuity R10.9.
- Decision & Criteria Register Draft 0.58.
- Access Ledger Launch-Writer Integration Contract Draft 2.2.
- Production V3 Integration Design Proposal Draft 0.6.
- Supporting UID Producer/Broker Invocation-Binding Contract: UNAVAILABLE / UNVERIFIED --- its Draft 0.42-time identity is not established by the sources available to this correction and is not restated.
- Claude Independent Documentary Review Task Draft 0.4 (historical task at that snapshot).

HD-E2-09 and accepted E2-D04 decisions remain ACCEPTED, including
UNIT-SCOPE-05 Option B and same-writer `recover_uncertain()` responsibility.
HD-E2-01...08 remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN;
D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT
AUTHORIZED. No implementation, runtime, permissions or production
authority is created.

------------------------------------------------------------------------

## Historical revision record --- Draft 0.43 (filename suffix 44) --- R10.11 review repair

This revision preserves the owner decisions and incorporates the R10.11
pointer and historical-label repairs. The header exposes current Master,
Register, integration, supporting broker and review-task pointers. The old
owner-choice template is explicitly historical; no owner decision is added
or changed.

HD-E2-09 and all accepted E2-D04 decisions remain ACCEPTED. HD-E2-01...08
remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT
APPROVED; pre-start Ledger append remains NOT AUTHORIZED. This worksheet
does not authorize implementation, runtime, permissions or production.

------------------------------------------------------------------------

## Current revision record --- Draft 0.44 (filename suffix 45) --- R10.12 review repair

This revision incorporates the independent R10.11 review corrections. The header
exposes the current Master, Register, Contract, Proposal and supporting broker
pointers. The Draft 0.43 record is relabelled historical, and the historical
Draft 0.42 pointer block is reconciled against the Master R10.9 closeout (§34.2):
only values established there are stated; the supporting broker identity at that
snapshot is marked unavailable/unverified. No owner decision is added or changed.

All accepted decisions remain ACCEPTED: HD-E2-09, RUNNING-01, ABORT-02 (responsibility boundary only), UNIT-IDENTITY-03, ORDER-04 Option A, UNIT-SCOPE-05 Option B, OS-level sole-writer and same-writer `recover_uncertain()` responsibility. HD-E2-01...08 remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED; Per-Class Draft 0.12 remains NOT APPROVED. No implementation, runtime, permission or production authority is created.
