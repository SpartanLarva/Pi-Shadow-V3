# Phase 1C-0 — VERIFY-AT-LEASE E2 G0 Design Contract (DRAFT 0.1)

**Статус:** WORKING DESIGN CONTRACT — NOT APPROVED.  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **D6.6b:** NOT APPROVED.  
**Източници:** G0-3 synchronized CN3/TD1; VERIFY-AT-LEASE E2 Surface Specification Draft 0.2; E2 Decision Disposition Matrix Draft 0.1; G0 Decision & Criteria Register Draft 0.3.  
**Предназначение:** първи документален design pass за E2 result semantics, per-class contract, fail-closed boundaries и evidence record. Не определя Lab-specific paths, namespaces, enumeration tools, privileges или timeout values, които липсват в източниците.

---

## 1. Статус и нормативна граница

VERIFY-AT-LEASE E2 е G0 design criterion. При всяко UID lease трябва да има независима read-only проверка. Access Ledger е source of truth за exclusivity; `FREE` само по себе си не доказва, че UID е чист.

Този документ формализира предложение за review. Той не е:
- приета operational policy;
- implementation specification или изпълним test protocol;
- доказателство за runtime coverage;
- разрешение за read-only Lab inventory;
- разрешение за E2/E3(b), AW-4, sandbox, Lab, DB, Production или Phase 1C-1 работа.

Всички критерии по-долу са **PROPOSED** до независимо review и изрично човешко приемане.

## 2. E2 run contract

За всяко UID lease едно E2 изпълнение трябва да има проследим контекст:

1. идентификатор на lease и target UID;
2. идентификатор/версия на одобрената E2 specification;
3. деклариран scope за всеки задължителен клас;
4. реално проверен scope за всеки клас;
5. резултат и evidence за всеки клас;
6. общ резултат, който не прикрива неуспешна или непълна задължителна проверка.

`FREE` в Access Ledger не замества E2. E2 от своя страна не става втори lifecycle authority и не променя ledger state.

### 2.1 Declared scope срещу actual coverage

- **Declared scope** е точният набор от paths, namespaces, object classes и подмножества, който одобреният критерий изисква да бъде проверен.
- **Actual coverage** е това, което observer реално е успял да види и провери при конкретното изпълнение.
- Двете стойности се записват отделно.
- Actual coverage не може мълчаливо да разшири declared scope.
- Ако задължителна част от declared scope не е видима или не е проверена докрай, резултатът не може да бъде `CLEAN_WITHIN_DECLARED_SCOPE`.
- Не се заявява host-wide coverage, ако observer не вижда и не проверява целия съответен host scope.

Точните paths, namespaces и visibility граници остават OPEN по E2-D01…D03/D11 и не се попълват тук.

## 3. Per-class enumeration contract

За всеки клас E2 трябва да описва един и същ логически договор, без да предполага конкретен инструмент:

| Contract field | Изискване за документацията |
|---|---|
| Object class | Кой тип обект се проверява според G0-3 |
| Declared scope | Точни paths/namespaces/subtypes, след като бъдат определени и приети |
| Target relation | Как се установява връзката с target UID: ownership, RUID/EUID/SUID, namespace relation или друг source-supported критерий |
| Observation method | Конкретният read-only метод; остава OPEN, ако не е установен от източниците |
| Completeness boundary | Какво означава, че този клас е проверен докрай |
| Race boundary | Как се класифицира обект, който се появява/изчезва/променя по време на проверката |
| Visibility failure | Кога observer не може да твърди coverage |
| Evidence | Какво се записва за scope, actual coverage, findings и грешки |
| Class result | Един от одобрените резултати; до приемането им класификациите остават предложения |

### 3.1 Процеси

Source-derived minimum:
- проверка на процесите в целия видим `/proc`, не само последния principal cgroup;
- съвпадение на target UID с real UID, effective UID или saved UID.

Не е зададено: snapshot/enumeration method, задължителни PID namespaces/procfs views, race handling при start/exit и доказване на пълнота. Не се твърди host-wide process visibility без доказателство.

### 3.2 Файлове и директории

Source-derived minimum:
- target-UID-owned objects в изрично изброени области;
- назовани области: principal scratch/work root, shared writable locations, `/tmp`, `/var/tmp`, `/dev/shm`.

Не е зададено: exact principal/shared path inventory, runtime-specific paths, recursion/subdirectory, symlink и mount-point правила, dynamic mount transition handling. Трите общи `/tmp`, `/var/tmp`, `/dev/shm` пътя не са окончателен allowlist и не доказват достатъчна coverage.

### 3.3 Mount и memory-backed objects

Source-derived classes:
- tmpfs;
- overlay mounts;
- bind mounts;
- memfd;
- shared-memory (`shm`) objects.

Не е зададено: mount namespace/view inventory, nested/dynamic mount traversal, memfd/shm identification и ownership method, доказване на липса на невидими обекти.

### 3.4 IPC и sockets

Source-derived classes:
- SysV IPC;
- POSIX IPC;
- AF_UNIX pathname sockets;
- AF_UNIX abstract sockets;
- message queues, свързани с target UID.

Не е зададено: enumeration method за всеки тип, ownership/attribution, namespace coverage и handling на обекти, които се променят по време на scan-а.

### 3.5 Scheduler и transient objects

Source-derived classes:
- unfinished `at` jobs;
- `cron` entries/jobs;
- transient systemd units;
- pending signals/timers — само „там, където са приложими и проверими“, докато не бъде взето изрично решение за задължителността им.

Не е зададено: точните подтипове, meaning на „unfinished“, owner relation за user/system transient units, completeness и дали signals/timers са задължителна категория.

## 4. Proposed result semantics

Шестте резултата са взети от E2 Surface Specification Draft 0.2. Значенията и последствията по-долу остават **предложени**, не са приета operational policy.

| Result | Proposed meaning | Proposed consequence |
|---|---|---|
| `CLEAN_WITHIN_DECLARED_SCOPE` | Всички задължителни области в declared scope са проверени успешно; няма attributed residual finding | Само „няма открити остатъци в декларирания и успешно проверен обхват“. Не е универсална гаранция и не е BL recovery proof. |
| `RESIDUAL_FOUND` | Открит е обект, приписан на target UID | UID остава `QUARANTINED`; няма `FREE`/reissue и няма автоматично cleanup. |
| `INCOMPLETE` | Поне една задължителна област не е проверена докрай | Fail-closed; UID не се връща във `FREE`. |
| `ERROR` | Проверка или задължителен механизъм е върнал грешка | Fail-closed; UID не се връща във `FREE`. |
| `TIMEOUT` | Проверката е надхвърлила приетия времеви budget | Fail-closed; UID не се връща във `FREE`. |
| `ATTRIBUTION_UNCERTAIN` | Находка съществува, но не може надеждно да бъде приписана или изключена за target UID | Fail-closed; UID остава unavailable. Attribution criteria/mapping остават OPEN. |

### 4.1 Result integrity rules

Предложени правила:
1. `CLEAN_WITHIN_DECLARED_SCOPE` е допустим само когато всеки задължителен клас има успешно завършен резултат и declared scope/actual coverage са съпоставими.
2. Непроверена задължителна област, visibility gap, permission error, scan race без определена безопасна класификация или недостигнат completion criterion не могат да бъдат прикрити като clean.
3. `RESIDUAL_FOUND`, `INCOMPLETE`, `ERROR`, `TIMEOUT` и `ATTRIBUTION_UNCERTAIN` не разрешават `FREE`/reissue.
4. Едно изпълнение може да има различни per-class outcomes. Точният overall-result aggregation/precedence при едновременно настъпили различни outcomes **не е определен в източниците и остава OPEN**. Не се измисля ред на приоритет.
5. Нито един резултат не доказва, че стар holder е прекратен или вече не може да пише.

## 5. Read-only authority boundary

E2 остава само наблюдателен слой. E2 няма право да:
- изтрива файлове или директории;
- прекратява, freeze-ва или сигнализира процеси;
- затваря sockets или IPC обекти;
- премахва mounts;
- изтрива/отменя scheduler или transient objects;
- променя permissions, ACL, users, systemd units или runtime configuration;
- пише/затваря Access Ledger;
- променя UID pool lifecycle;
- извършва `recover_uncertain`, holder termination или host restart.

Намерена находка, fail-closed result и UID quarantine са различни понятия. E2 не получава authority за unit stop, `pool_unsafe`, ledger close или recovery.

## 6. Proposed evidence record

Draft 0.2 предлага следните минимални полета. Точната schema и persistence location остават OPEN.

| Field | Purpose |
|---|---|
| lease/target UID identifier | Кой lease и UID са проверени |
| start/end timestamp | Времеви граници на проверката |
| E2 specification/version identifier | Коя версия на критерия е използвана |
| class of check | Процеси, файлове, mounts/memory, IPC/sockets, scheduler/transient |
| declared scope | Paths, namespaces и подмножества, които е трябвало да се проверят |
| actual checked scope | Какво действително е било достъпно и проверено |
| result per class | Резултат за всеки клас |
| finding count and classification | Брой/вид находки с проследимост |
| visibility/permission errors | Ограничения, които могат да направят резултата непълен |
| overall result | Един от приетите крайни резултати; aggregation rule остава OPEN |
| decision/action | Quarantine/fail-closed outcome; без автоматично cleanup |

Evidence record-ът описва E2 наблюдението. Той не се превръща във втори source of truth за exclusivity или lifecycle.

## 7. Cross-layer boundaries

- **BL-1/BL-2:** E2 finding не доказва holder termination. `CLEAN_WITHIN_DECLARED_SCOPE` не доказва, че стар writer не може да пише. E2 не изпълнява recovery.
- **D6.6b.e:** E2 не задава K/W thresholds, не прави attribution mapping и не взема `pool_unsafe`/unit-stop решения.
- **Access Ledger:** остава единственият source of truth за exclusivity; E2 не пише/затваря ledger.
- **E3(b):** реални residual objects и negative controls — отделно G1/G2 evidence, OPEN / NOT EXECUTED.
- **AW-4 / TD1-E3(a):** inherited writable FD tests — отделен G1/G2 evidence ред, OPEN / NOT EXECUTED; не е G0 prerequisite.
- **Root/M2:** остават извън заявената защитна граница в текущата основа; изричното човешко приемане по G0-JA остава OPEN. GP3/TD-2 prevention не се твърдят.

Няма автоматично mapping от E2 `ATTRIBUTION_UNCERTAIN` към R16 „impossible attribution“ или D6E `unattributed`/`conflicting`.

## 8. Proposed G0 acceptance checklist

Следните са критерии за бъдещ review, не приети решения:

- [ ] За всеки задължителен object class има изрично declared scope и точна граница на actual coverage.
- [ ] За всеки клас има documented target relation/ownership criterion или изрично отбелязана unresolved attribution граница.
- [ ] За всеки клас са дефинирани completeness, race и visibility-failure semantics.
- [ ] Шестте result semantics са изрично прегледани и приети.
- [ ] Overall-result aggregation е дефиниран или изрично оставен като ограничение с приет риск; няма silent clean path.
- [ ] Evidence record schema и persistence boundary са одобрени, без да се създава втори lifecycle authority.
- [ ] Read-only/no-cleanup/no-termination/no-ledger-write boundary е приета.
- [ ] E2/BL-1/BL-2/D6E границите и липсата на автоматично attribution mapping са запазени.
- [ ] Root/M2 exclusions и остатъчният риск са изрично решени по G0-JA.
- [ ] Точните Lab paths/namespaces/visibility facts, ако са нужни за окончателния scope, са получени само чрез отделно разрешена read-only inventory; inventory findings са приети от човека, а не автоматично превърнати в policy.

## 9. Оставащи OPEN решения

| ID | Какво остава OPEN след този design pass |
|---|---|
| E2-D01 | Exact principal scratch/work roots, shared writable paths, recursion/symlink/mount-point rules |
| E2-D02 | Mount traversal, nested/dynamic mount handling и visibility boundary |
| E2-D03 | PID/procfs, mount, IPC/socket namespace scope и exclusions |
| E2-D04 | Concrete enumeration/snapshot method, race handling и completeness evidence |
| E2-D05 | Per-type memfd/IPC/socket/message-queue enumeration, visibility и ownership |
| E2-D06 | Required scheduler/transient subtypes, ownership и „unfinished“ semantics |
| E2-D07 | Human decision дали pending signals/timers са задължителни или условни |
| E2-D08 | Exact permission/visibility/race failure classes и snapshot boundary |
| E2-D09 | Timeout budget, completion criterion и измерима operational-cost основа |
| E2-D10 | Attribution evidence threshold, legitimate/system object rules и отделно D6E alignment |
| E2-D11 | Minimum read-only privilege/visibility contract и реалните observer facts |
| E2-D12 | Изрично човешко приемане на root/M2 и останалите exclusions по G0-JA |

Отделно OPEN: overall-result aggregation/precedence; evidence schema/persistence location; точните owner/reviewer роли. Не се измислят стойности или отговорници.

## 10. Статус и забрани

- E2-D01…D12 остават OPEN.
- G0-VAL-E2 остава OPEN; G0 остава OPEN; D6.6b остава NOT APPROVED.
- Нито един result, acceptance criterion или authority boundary не е маркиран като приет.
- Не е изпълнявана Lab/DB/runtime inventory, команда или тест.
- Не е променян код, ledger, permissions, ACL, mounts, users, systemd или runtime.
- Не е дадено разрешение за Claude execution, sandbox implementation, E2/E3(b), AW-4, Phase 1C-1, Production, commit или push.

**Следващ ход:** независимо документално review на този design contract; след това синхронизация на E2 Surface Specification и G0 Register само по потвърдените текстови решения. Human decisions и Lab inventory остават отделни gates.
