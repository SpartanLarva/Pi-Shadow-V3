# Phase 1C-0 — VERIFY-AT-LEASE E2 Decision Disposition Matrix (DRAFT 0.1)

**Статус:** WORKING CLASSIFICATION — NOT APPROVED.  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **D6.6b:** NOT APPROVED.  
**Основа:** G0-3 synchronized CN3/TD1 source; VERIFY-AT-LEASE E2 Surface Specification Draft 0.2; G0 Decision & Criteria Register Draft 0.3; E2/BL-1/BL-2/D6E Alignment Note Draft 0.1; BL-1/BL-2 Recovery Decision Tree Draft 0.1; D6E Trigger / Authority Matrix Draft 0.3.  
**Предназначение:** да класифицира E2-D01…D12 според вида работа, необходима за затварянето им в G0. Това е документален triage, не нова E2 policy, не acceptance и не разрешение за inventory/implementation/runtime.

---

## 1. Основно правило

E2 е G0 design criterion: G0 трябва да одобри точната проверявана surface, result classification, fail-closed criteria и границите ѝ. Това **не доказва**, че E2 е имплементиран, изпълнен или пълен в Lab.

Разделят се четири вида работа:

1. **Документално определимо без Lab факти** — семантика, contract boundaries и критерии, които могат да се формулират от вече наличните източници. Те пак изискват review и изрично приемане.
2. **Човешко решение / остатъчен риск** — избор на scope, задължителност или граница, която не може да бъде решена чрез техническо предположение.
3. **Факти за отделно разрешена read-only Lab inventory** — конкретни текущи paths, mounts, namespaces, owners и visibility. Inventory установява факти, но не дава автоматично човешко одобрение на scope.
4. **G1/G2 runtime evidence** — изпълнени проверки/тестове, които не се връщат като G0 prerequisites. Изпълняват се само след отделно изрично разрешение.

Някои E2 решения имат повече от един тип зависимост. Това не позволява една категория да бъде използвана като заместител на друга.

## 2. Source-derived invariants, които трябва да останат отделни

Следните положения са налични в G0-3 / E2 Draft 0.2 и се пренасят като проектни ограничения за review:

- E2 се изпълнява при всяко UID lease; Access Ledger е authority за exclusivity, но не доказва чистота на UID.
- Process scope включва целия видим `/proc`, а не само последния principal cgroup; проверяват се real/effective/saved UID.
- File classes включват principal scratch/work root, shared writable locations, `/tmp`, `/var/tmp`, `/dev/shm`; точният path list трябва да бъде зададен изрично.
- Mount/memory classes включват tmpfs, overlay, bind, memfd и shm.
- IPC/socket classes включват SysV/POSIX IPC, pathname и abstract AF_UNIX sockets и message queues.
- Scheduler/transient classes включват unfinished `at`, `cron`, transient systemd; pending signals/timers са условни в източника — „там, където са приложими и проверими“.
- E2 е read-only. Няма автоматично cleanup, process termination, permission change, ledger write/close или pool lifecycle transition.
- Finding не е clean; incomplete/error/timeout/visibility failure не се представят като clean.
- `CLEAN_WITHIN_DECLARED_SCOPE` не доказва липса на обекти извън декларирания scope и не е BL-1/BL-2 holder-termination proof.
- E3(b) е отделно G1/G2 evidence; AW-4 е отделен G1/G2 evidence ред. Нито едното не е G0 prerequisite.

Тези положения не се маркират тук като окончателно приета policy. Те са source-derived baseline за review.

## 3. E2-D01…D12 disposition matrix

| ID | Основен вид работа | Какво може да се направи документално сега | Какво не може да се заключи без допълнителен вход | Статус |
|---|---|---|---|---|
| E2-D01 — Scratch/work roots и shared writable paths | **Lab facts + human scope acceptance** | Да се фиксират path-selection rules: explicit list, ownership target, recursion/symlink/mount-point semantics и поведение при непълна видимост. | Реалните principal scratch/work roots и всички shared writable paths не могат да се измислят от G0-3. Нужни са отделно разрешени read-only факти; после човек приема точния scope. | OPEN |
| E2-D02 — Nested/bind/overlay/dynamic mounts | **Design + Lab facts + human scope acceptance** | Да се дефинира какъв mount traversal contract е нужен и как всяка непроверена/променяща се mount view влияе на резултата. | Кои mount views реално съществуват и са видими в Lab; не може да се твърди coverage преди това. Dynamic race handling изисква ясно описан design и по-късна проверка. | OPEN |
| E2-D03 — Host/target namespaces | **Human scope decision + design + Lab visibility facts** | Да се опише namespace taxonomy, изрични включвания/изключвания и правило, че coverage се ограничава до действително видимите namespaces. | Точният host/target namespace inventory и procfs/mount/IPC/socket visibility в Lab. Не се разширява „целият `/proc`“ до недоказано host-wide coverage. | OPEN |
| E2-D04 — Process enumeration и UID attribution | **Designable now; runtime evidence later** | Да се дефинират enumeration/snapshot contract, RUID/EUID/SUID критерият, race classes и какво значи complete/incomplete scan. | Реалната надеждност/пълнота на избрания метод не се доказва от текста; измерването и тестовете принадлежат на по-късна разрешена фаза. | OPEN |
| E2-D05 — memfd, POSIX/SysV IPC, abstract AF_UNIX, message queues | **Designable now + visibility facts** | Да се зададе по тип обект какво е идентификатор, ownership/attribution критерий, race boundary и failure outcome. | Реалната видимост, namespace coverage и достъпните read-only интерфейси в Lab изискват факти; не се измисля enumeration capability. | OPEN |
| E2-D06 — `at`, `cron`, transient systemd | **Designable now + Lab inventory** | Да се дефинират семантиката на „unfinished“, релевантните owner отношения и fail-closed резултат при невъзможна проверка. | Реално използваните scheduler/transient механизми, подтипове и ownership факти в Lab. | OPEN |
| E2-D07 — Pending signals/timers | **Human decision first** | Да се подготвят две ясно разграничени формулировки: задължителна категория с точен scope или условна категория с изрични exclusions. | Не се превръща условното източниково изискване в задължително само по техническо предположение. Emo трябва да избере scope/остатъчния риск; после се уточнява методът. | OPEN |
| E2-D08 — Permission/visibility failures и races | **Designable now; visibility facts and runtime evidence later** | Да се дефинират failure taxonomy, snapshot boundary, race classes и правилото, че задължителна непроверена област не може да се отчете като clean. | Реалните permission/visibility ограничения и race behavior на Lab не се установяват от документа. Inventory е read-only и изисква отделно разрешение; тестовете са по-късни. | OPEN |
| E2-D09 — Timeout/budget и completion | **Design + human operational-cost decision + later measurement** | Да се дефинира completion contract: всички задължителни класове приключват или резултатът е INCOMPLETE/ERROR/TIMEOUT; да се опишат измерими timestamps/counters. | Конкретна timeout стойност не може да се измисли. Тя изисква решение за operational cost и по-късно измерване на реалната продължителност/натоварване. | OPEN |
| E2-D10 — Residual vs legitimate object; attribution uncertainty | **Design + human policy alignment** | Да се дефинират доказателствени полета, separation между observed object и attributed object, и отделният E2 `ATTRIBUTION_UNCERTAIN` резултат. | Не се прави автоматично mapping към R16 „impossible attribution“ или D6E `unattributed`/`conflicting`. Тези mappings и последствията изискват отделно съгласуване/приемане с D6E; реална attribution се доказва с evidence. | OPEN |
| E2-D11 — Privileges/visibility | **Designable minimum contract + authorized read-only facts** | Да се дефинира минималният read-only observer contract и кои visibility gaps задължително водят до non-clean result. Изрично да няма implicit permission escalation. | Реалните права и observer visibility в Lab; никаква промяна на права/ACL/mounts не следва от тази работа. | OPEN |
| E2-D12 — Root/M2 и други exclusions | **Human decision** | Да се документират точно източниковите exclusions и да не се обещава GP3/TD-2 prevention capability. | Само Emo може да приеме остатъчния риск и границата по G0-JA. Не може да се превърне в технически PASS. | OPEN |

## 4. Разделяне на E2 deliverables по фаза

### 4.1 G0 design package

Може да бъде подготвено документално, без да се твърди runtime proof:

- E2 result state machine и semantics за шестте предложени резултата.
- Fail-closed matrix за finding, incomplete, error, timeout и attribution uncertainty.
- Read-only / no-cleanup / no-termination / no-ledger-write authority boundary.
- Enumeration contracts и failure taxonomy за процеси, файлове, mounts, memory-backed objects, IPC, sockets и scheduler/transient objects.
- Declared-scope / actual-coverage evidence schema.
- Правило за non-clean outcome при липса на необходима visibility.
- Ясно отделяне на E2 evidence от BL-1/BL-2 recovery proof и D6E escalation policy.

Това са работни deliverables за review, не автоматично приети критерии.

### 4.2 Human decisions

Изискват изрично решение, а не техническо предположение:

- Точните граници на защитената surface и приемливите exclusions.
- Дали pending signals/timers са задължителни или условни.
- Приемането на root/M2 boundary по G0-JA.
- Приемането на остатъчния риск при невидими namespaces/обекти, ако такива exclusions останат.
- Operational-cost приемане на timeout/budget, след като има измерима основа.
- D6E attribution consequence/mapping решенията, ако се предлага общо поведение.

### 4.3 Отделно разрешена read-only Lab inventory

Може да установи факти, но сама по себе си не разрешава промени:

- Точните principal scratch/work roots и shared writable paths.
- Реалните mount points, nested/bind/overlay/tmpfs views и namespace visibility.
- Реалните process/procfs visibility граници.
- Реално използваните IPC/socket/scheduler/transient механизми и наличните read-only visibility interfaces.
- Текущите права/ACL/observer visibility, без промяната им.

Тази inventory не е разрешена от настоящия документ. Нужни са отделно изрично разрешение и тесен read-only scope. Не се изпълнява сега.

### 4.4 G1/G2 evidence — отделно

- E3(b): реални residual objects и negative controls.
- AW-4 / TD1-E3(a): inherited writable FD tests — отделен evidence ред.
- Други runtime tests/measurements само според одобрения phase plan и отделното разрешение.

Тези дейности не се връщат като G0 prerequisites.

## 5. Предложен ред за затваряне на E2 без паралелни теми

1. **Документален design pass:** формализиране на E2 result semantics, failure taxonomy, evidence record и per-class enumeration contracts, без да се задават измислени Lab paths/values.
2. **Human scope decisions:** отделно представяне на точките, които изискват Emo acceptance — особено D07 и D12, както и exclusions по D01–D03/D11.
3. **Permission gate:** ако точните path/namespace/visibility факти не могат да се установят от вече наличните документи, подготвя се отделно искане за read-only Lab inventory. До изрично разрешение не се изпълнява.
4. **Синхронизация:** обновяване на E2 specification и G0 register само след документален review; OPEN остава OPEN до изрично човешко приемане.
5. **По-късно:** E3(b) и останалите runtime evidence само в правилната фаза и след отделно разрешение.

## 6. Cross-layer invariants

- E2 не става BL-1/BL-2 recovery engine.
- E2 не доказва holder termination и не освобождава UID.
- E2 не задава самостоятелни K/W thresholds и не взема D6E `pool_unsafe` решения.
- E2 `ATTRIBUTION_UNCERTAIN` не се слива с R16 impossible attribution или D6E finding classes.
- E2 не пише/затваря Access Ledger и не създава втори exclusivity source of truth.
- Никакъв E2 result не разрешава cleanup, process termination, host restart, permission/ACL/mount change или Production действие.

## 7. Статус и ограничения

- E2-D01…D12 остават OPEN.
- G0-VAL-E2 остава OPEN.
- G0 остава OPEN; D6.6b остава NOT APPROVED.
- Този документ не одобрява E2 policy или остатъчен риск.
- Не е изпълнявана Lab/DB/runtime inventory, команда, тест или code change.
- Не е дадено разрешение за Claude execution, sandbox implementation, E3(b), AW-4, Phase 1C-1, Production, commit или push.

**Следващ конкретен ход:** завършване на G0 E2 design package в документите, като неясните Lab факти и човешки решения се оставят изрично отделени, а не се попълват по предположение.
