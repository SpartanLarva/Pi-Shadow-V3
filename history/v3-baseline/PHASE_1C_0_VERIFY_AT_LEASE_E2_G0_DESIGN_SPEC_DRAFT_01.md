# Phase 1C-0 — VERIFY-AT-LEASE E2 G0 Design Specification (DRAFT 0.1)

**Статус:** CANONICAL CONSOLIDATED WORKING DESIGN — NOT APPROVED.  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **D6.6b:** NOT APPROVED.  
**Предназначение:** единен документален източник за E2 G0 design criterion. Консолидира E2 Surface Specification Draft 0.3 и E2 G0 Design Contract Draft 0.1, като запазва source-derived изискванията и OPEN точките.  
**Нормативна основа:** G0-3 synchronized CN3/TD1; G0 Closure Assessment A2; E2 Surface Specification Draft 0.3; E2 G0 Design Contract Draft 0.1; E2 Independent Document Review Draft 0.1; G0 Decision & Criteria Register Draft 0.4.  
**Важно:** този документ не е приета operational policy, не е implementation specification, не е изпълним test protocol, не е runtime evidence и не разрешава Lab/DB/runtime работа.

---

## 1. Цел и позиция в G0

VERIFY-AT-LEASE E2 е G0 design criterion. При всяко UID lease трябва да има независима read-only проверка на изрично одобрената surface.

Access Ledger остава единственият source of truth за exclusivity. Състоянието `FREE` само по себе си не доказва, че UID е чист. E2 evidence описва резултата от проверката, но не създава втори lifecycle или exclusivity authority.

G0 трябва да одобри:
- точната проверявана surface и declared scope;
- границите на actual coverage;
- per-class observation, completeness, race и visibility-failure criteria;
- result classification и fail-closed semantics;
- evidence contract и authority boundaries;
- остатъчните рискове и exclusions.

Одобряването на този дизайн не доказва, че E2 е имплементиран, изпълнен или пълен в Lab.

## 2. Нормативен статус и терминология

Всички правила и резултати в този draft са **PROPOSED** до независимо review и изрично човешко приемане.

- **Source-derived requirement** — изрично присъства в G0-3 или в посочената източникова основа.
- **Proposed design rule** — формулирано е за review, но още не е прието.
- **OPEN** — липсва решение, доказателство или приемане; не се попълва по предположение.
- **Declared scope** — точният обхват, който одобреният критерий изисква да бъде проверен.
- **Actual coverage** — обхватът, който observer реално е успял да види и провери при конкретното изпълнение.
- **E2 observation/result** — фактите и класификацията, произведени от read-only проверката.
- **Downstream disposition/action** — последващо lifecycle решение/действие от отделен, изрично определен authority; E2 не го изпълнява.

Думите `CLEAN_WITHIN_DECLARED_SCOPE`, `RESIDUAL_FOUND`, `INCOMPLETE`, `ERROR`, `TIMEOUT` и `ATTRIBUTION_UNCERTAIN` са предложени резултатни класове, а не вече приета operational policy.

## 3. E2 срещу E3(b), AW-4 и recovery

| Елемент | Значение | Фаза / статус |
|---|---|---|
| VERIFY-AT-LEASE E2 | Одобрена read-only surface, result classification, fail-closed и evidence design | G0 design criterion; OPEN |
| VERIFY-AT-LEASE E3(b) | Тестове с реални остатъчни обекти и negative controls | G1/G2 evidence; OPEN / NOT EXECUTED; отделно изрично разрешение |
| TD1-E3(a) / AW-4 | Тестове за наследени writable FD на Access Ledger | Отделен G1/G2 evidence ред; OPEN / NOT EXECUTED; не е G0 prerequisite |
| BL-1 / BL-2 | Доказване, че стар holder вече не може да пише, и recovery lifecycle | Отделен recovery design/evidence; E2 не го замества |

E2 не се представя като тестван чрез E3(b). E3(b) и AW-4 не се връщат като G0 prerequisites. E2 clean резултат не е holder-termination proof и не разрешава `FREE`/reissue сам по себе си.

## 4. Source-derived minimum logical surface

Този раздел запазва категориите и връзките, установени в G0-3. Не добавя Lab-specific paths, namespaces, инструменти, привилегии или методи, които източниците не установяват.

### 4.1 Процеси

**Източниково установено:**
- Проверяват се процесите в целия видим `/proc`, а не само процесите в cgroup на последния principal.
- Търси се съвпадение на target UID с real UID, effective UID или saved UID.

**OPEN:**
- Snapshot/enumeration метод и доказване на пълнота.
- Задължителни PID namespaces и procfs views.
- Race handling при процеси, които започват или приключват по време на проверката.
- Permission/visibility failure класификация.
- Доказателствена граница за твърдение за coverage.

„Целият видим `/proc`“ не означава автоматично всички host namespaces или host-wide visibility.

### 4.2 Файлове и директории

**Източниково установено:**
- Проверяват се target-UID-owned файлове и директории в изрично изброени области.
- Назовани области: principal scratch/work root, shared writable locations, `/tmp`, `/var/tmp`, `/dev/shm`.

**OPEN:**
- Точните principal scratch/work roots.
- Изчерпателният списък на shared writable locations и евентуални runtime-specific paths.
- Recursion/subdirectory правила.
- Symlink и mount-point правила.
- Dynamic mount transition handling.
- Как се доказва пълнота при промяна на файловата система по време на проверката.

`/tmp`, `/var/tmp` и `/dev/shm` са изрично назовани базови области, но сами по себе си не са окончателен allowlist и не доказват достатъчна coverage.

### 4.3 Временни файлови системи и memory-backed обекти

**Източниково установено:**
- tmpfs и overlay/bind mounts с target-UID ownership или монтирани в namespace на UID;
- отворени memfd/shm обекти, свързани с UID.

**OPEN:**
- Задължителни mount namespaces/views.
- Nested, bind, overlay и динамично появяващи се mount traversal.
- Идентификация и ownership/attribution на memfd и shm.
- Visibility и completeness boundary за невидими или недостъпни обекти.
- Race handling при промяна на mount/object state по време на scan.

Не се заявява host-wide coverage без изрично определен и доказуем namespace/mount scope.

### 4.4 IPC и sockets

**Източниково установено:**
- SysV IPC;
- POSIX IPC;
- AF_UNIX sockets — pathname и abstract namespace;
- message queues, свързани със/собственост на target UID.

**OPEN:**
- Enumeration method за всеки тип.
- Ownership/attribution правила.
- Namespace coverage.
- Race handling при създаване, промяна или изчезване на обект по време на scan.
- Visibility и completeness evidence за всеки subtype.

### 4.5 Scheduler и transient обекти

**Източниково установено:**
- unfinished `at` jobs;
- `cron` entries/jobs;
- transient systemd units;
- pending signals/timers там, където са приложими и проверими.

**OPEN:**
- Задължителни `at`/`cron` подтипове и completeness criteria.
- Owner relation за user/system transient units.
- Значението на „unfinished“ за всеки subtype.
- Дали pending signals/timers са задължителна E2 категория или условна категория.
- Какво точно се проверява, ако категорията бъде приета като задължителна.

Pending signals/timers не се превръщат мълчаливо в задължителен клас. Решението остава E2-D07.

## 5. Declared scope и actual coverage

За всяко E2 изпълнение се разграничават и записват отделно:

- **Declared scope** — точният набор от paths, namespaces, object classes и subtypes, изискван от одобрения критерий.
- **Actual coverage** — това, което observer реално е успял да види и провери в конкретното изпълнение.

Предложени integrity rules:

1. Actual coverage не може мълчаливо да разширява declared scope.
2. Mandatory class set се определя единствено от изрично одобрения declared scope.
3. Нерешен клас не се изключва мълчаливо и не се отчита като успешно проверен.
4. Ако задължителна част от declared scope не е видима или не е проверена докрай, резултатът не може да бъде `CLEAN_WITHIN_DECLARED_SCOPE`.
5. Не се заявява host-wide coverage, ако observer не вижда и не проверява целия съответен host scope.
6. Declared scope и actual coverage трябва да бъдат сравними в evidence record; липсващата видимост се записва като ограничение, а не като липса на находки.

Точните paths, namespaces и visibility boundaries остават OPEN по E2-D01…D03/D11. Този документ не ги определя и не разрешава Lab inventory.

## 6. Общ per-class enumeration contract

За всеки одобрен задължителен клас документацията трябва да дефинира:

| Contract field | Изискване |
|---|---|
| Object class | Типът обект според source-derived E2 surface |
| Declared scope | Точни paths/namespaces/subtypes след изрично определяне и приемане |
| Target relation | Ownership, RUID/EUID/SUID, namespace relation или друг изрично обоснован критерий |
| Observation method | Конкретен read-only метод; остава OPEN, ако не е установен |
| Completeness boundary | Как се доказва, че класът е проверен докрай |
| Race boundary | Как се класифицира обект, който се появява, изчезва или променя по време на проверката |
| Visibility failure | Кога observer не може да твърди coverage |
| Evidence | Declared scope, actual coverage, findings и грешки, които се записват |
| Class result | Резултатът за класа според приетите result semantics |

Прилагането към петте source-derived групи е описано в §4. Конкретни инструменти, команди, API, privileges или Lab-specific методи не се предполагат от този логически договор.

## 7. Предложена E2 result classification

| Резултат | Предложено значение | Предложена последица / ограничение |
|---|---|---|
| `CLEAN_WITHIN_DECLARED_SCOPE` | Всички изрично одобрени задължителни класове и области са проверени успешно; няма attributed residual finding | Само „няма открити остатъци в декларирания и успешно проверен обхват“. Не е универсална гаранция и не е BL recovery proof. |
| `RESIDUAL_FOUND` | Открит е обект, приписан на target UID | UID не се счита за clean/available и не се предоставя повторно; source-derived G0-3 посоката е UID да остане `QUARANTINED`. E2 не извършва lifecycle transition. |
| `INCOMPLETE` | Поне една одобрена задължителна област не е проверена докрай | Не се отчита като clean; fail-closed посока — UID не се предоставя. |
| `ERROR` | Проверка или задължителен механизъм е върнал грешка | Не се отчита като clean; fail-closed посока — UID не се предоставя. |
| `TIMEOUT` | Проверката е надхвърлила приетия времеви budget | Не се отчита като clean; fail-closed посока — UID не се предоставя. Самият budget остава OPEN. |
| `ATTRIBUTION_UNCERTAIN` | Находка съществува, но не може надеждно да бъде приписана или изключена за target UID | Не се отчита като clean; fail-closed посока — UID остава unavailable. Attribution criteria/mapping остават OPEN. |

Тези значения и последствия са предложения за G0 review, а не приета operational policy.

### 7.1 Mandatory class set и CLEAN

`CLEAN_WITHIN_DECLARED_SCOPE` е допустим само ако:
- всеки клас, изрично определен като задължителен в одобрения declared scope, има успешно завършен резултат;
- declared scope и actual coverage са съпоставими;
- няма attributed residual finding;
- няма непокрита задължителна област, visibility gap или неразрешен race, който може да прикрие находка.

Нерешената задължителност на pending signals/timers не се решава от implementation convenience. Тя остава E2-D07 human/design decision. До приемането на точния mandatory class set няма основание за CLEAN спрямо недефинирана surface.

### 7.2 Overall-result aggregation

Едно изпълнение може да има различни per-class outcomes. Точният overall-result aggregation/precedence при едновременно настъпили различни outcomes остава **OPEN**.

Тази спецификация не въвежда:
- приоритет между различните non-clean outcomes;
- tie-break правило;
- silent fallback към CLEAN;
- автоматично mapping към R16 или D6E attribution classes.

До отделно review и изрично приемане няма прието aggregation правило.

## 8. E2 observation срещу downstream disposition

Това разграничение адресира F-01 от Independent Document Review.

### 8.1 E2 authority

E2 е read-only observer. Неговият изход е:
- observation evidence;
- per-class results;
- overall result според бъдещо прието aggregation правило;
- scope/coverage и visibility/error information.

E2 **не**:
- променя Access Ledger;
- извършва `QUARANTINED`/`FREE` lifecycle transition;
- извършва UID pool lifecycle operation;
- затваря ledger;
- изпълнява cleanup или recovery;
- прекратява или freeze-ва процеси;
- извършва host restart.

### 8.2 Fail-closed disposition boundary

G0-3 задава source-derived посока: при открит остатък UID остава `QUARANTINED`, не се връща във `FREE` и не се предоставя; решението за cleanup е човешко/операторско. При неуспех на самата проверка (грешка/timeout) UID не се предоставя.

Това е изискване за безопасния disposition outcome, а не делегиране на lifecycle authority на E2.

Точният компонент/owner, който:
- отказва/спира предоставянето при non-clean result;
- записва или поддържа съответното UID lifecycle state;
- удостоверява downstream disposition;
остава **OPEN** и изисква изрично определяне и приемане. Тази спецификация не измисля owner, не създава нов компонент и не дава authority по подразбиране.

### 8.3 Evidence separation

E2 observation/result evidence се държи концептуално отделно от downstream disposition/action evidence.

Поле с име `decision/action` не трябва да внушава, че E2 е взел или изпълнил lifecycle решение. Точната evidence schema, persistence location, owner, reviewer и връзката между двата вида evidence остават OPEN.

## 9. Предложен E2 observation evidence record

Следните са предложени логически полета, не одобрена schema:

| Field | Purpose |
|---|---|
| lease/target UID identifier | Кой lease и UID са проверени |
| start/end timestamp | Времеви граници на E2 изпълнението |
| E2 specification/version identifier | Коя одобрена версия на критерия е използвана |
| class of check | Процеси, файлове, mounts/memory, IPC/sockets, scheduler/transient |
| declared scope | Какво е трябвало да бъде проверено |
| actual checked scope | Какво действително е било достъпно и проверено |
| result per class | Резултат за всеки клас |
| finding count/classification | Брой и вид находки с проследимост |
| visibility/permission errors | Ограничения, които могат да направят резултата непълен |
| overall result | Един от приетите крайни резултати след приемане на aggregation rule |

Това е E2 observation evidence. Downstream disposition/action evidence, ако бъде одобрено, е отделен запис/слой и не се дефинира тук.

Точната schema, persistence location, retention/integrity contract и owner/reviewer roles остават OPEN. Не се създава втори source of truth за exclusivity или lifecycle.

## 10. Read-only authority boundary

E2 няма право да:
- изтрива файлове или директории;
- прекратява, freeze-ва или сигнализира процеси;
- затваря sockets или IPC обекти;
- премахва mounts;
- изтрива/отменя scheduler или transient objects;
- променя permissions, ACL, users, systemd units или runtime configuration;
- пише/затваря Access Ledger;
- променя UID pool lifecycle;
- извършва `recover_uncertain`, holder termination или host restart.

Finding, non-clean result, UID quarantine, unit stop, `pool_unsafe`, holder termination proof и ledger state са различни понятия/действия. E2 не ги слива и не получава authority за тях.

## 11. Cross-layer boundaries

### 11.1 BL-1 / BL-2

- E2 finding не доказва, че holder е прекратен.
- `CLEAN_WITHIN_DECLARED_SCOPE` не доказва, че стар writer не може да пише.
- E2 не изпълнява `recover_uncertain`, process termination или host restart.
- UID не се връща във `FREE`, докато отделният одобрен recovery lifecycle не установи необходимото доказателство.

### 11.2 D6.6b.e

- E2 не задава K/W thresholds.
- E2 не определя D6E attribution mapping.
- E2 не взема `pool_unsafe` или unit-stop решения.
- E2 `ATTRIBUTION_UNCERTAIN` не се слива с R16 „impossible attribution“ или D6E `unattributed`/`conflicting`.

### 11.3 Access Ledger

Access Ledger остава единственият source of truth за exclusivity. E2 не пише/затваря ledger и не създава паралелен lifecycle authority.

### 11.4 Root/M2 и prevention claims

Root/M2 остават извън заявената защитна граница в текущата основа; изричното човешко приемане по G0-JA остава OPEN. GP3 не се представя като гарантирана, а TD-2 prevention capability не се твърди.

## 12. E2 decision register — OPEN items

| ID | Област | Какво остава OPEN за G0 |
|---|---|---|
| E2-D01 | Scratch/work roots и shared writable paths | Изчерпателни principal/shared paths; recursion, symlink, mount-point и path inventory rules |
| E2-D02 | Nested/bind/overlay/dynamic mounts | Mount traversal, nested/dynamic mount handling и visibility boundary |
| E2-D03 | Host/target namespaces | Изричен PID/procfs, mount, IPC/socket namespace scope и exclusions |
| E2-D04 | Process enumeration и UID attribution | Concrete enumeration/snapshot method, race handling и completeness evidence |
| E2-D05 | memfd, POSIX/SysV IPC, abstract AF_UNIX, message queues | Per-type enumeration, visibility и ownership/attribution criteria |
| E2-D06 | `at`, `cron`, transient systemd | Required subtypes, ownership и „unfinished“ semantics |
| E2-D07 | Pending signals/timers | Human decision дали са mandatory или conditional; точен scope и observability, ако са mandatory |
| E2-D08 | Permission/visibility failures и races | Failure taxonomy, snapshot/race boundary и non-clean classification |
| E2-D09 | Timeout/budget и completion | Приет budget, completion criterion и измерима operational-cost основа |
| E2-D10 | Residual vs legitimate object; attribution uncertainty | Attribution evidence threshold, legitimate/system object rules и отделно D6E alignment |
| E2-D11 | Privileges/visibility | Minimum read-only observer contract и реалните observer visibility facts |
| E2-D12 | Root/M2 и други exclusions | Изрично човешко приемане на root/M2 boundary и останалите exclusions по G0-JA |

Допълнителни cross-cutting OPEN точки:
1. Overall-result aggregation/precedence.
2. Evidence schema/persistence location и separation на observation от downstream disposition.
3. Owner/reviewer roles и lifecycle authority за non-clean outcomes.

Нито един от тези редове не се затваря от този draft.

## 13. G0 acceptance checklist — предложени критерии

Следните точки са checklist за бъдещ review; не са приети:

- [ ] За всеки задължителен object class има изрично declared scope и точна граница на actual coverage.
- [ ] Mandatory class set е изрично определен; няма мълчаливо изключване на нерешен клас.
- [ ] За всеки клас има documented target relation/ownership criterion или изрично описана unresolved attribution граница.
- [ ] За всеки клас са дефинирани observation method, completeness, race и visibility-failure semantics или OPEN зависимостта е изрично приета като ограничение.
- [ ] Шестте result semantics са изрично прегледани и приети.
- [ ] Overall-result aggregation е дефиниран или остава изрично ограничение с човешко приет риск; няма silent clean path.
- [ ] E2 observation evidence schema и persistence boundary са одобрени.
- [ ] Downstream disposition/action evidence е отделено от E2 observation; authority owner е изрично определен.
- [ ] Read-only/no-cleanup/no-termination/no-ledger-write boundary е приета.
- [ ] E2/BL-1/BL-2/D6E boundaries и липсата на автоматично attribution mapping са запазени.
- [ ] Root/M2 exclusions и остатъчният риск са изрично решени по G0-JA.
- [ ] Ако точните Lab paths/namespaces/visibility facts са необходими за финалния scope, те са получени само чрез отделно разрешена read-only inventory; inventory findings са приети от човека, а не автоматично превърнати в policy.

## 14. Извън обхвата и забрани

Този документ не разрешава:
- Claude execution или sandbox implementation;
- команди, тестове или операции в Lab;
- DB/ledger промени, `close` или `close(aborted)`;
- `recover_uncertain`;
- process termination, SIGTERM/SIGKILL, freeze или host restart;
- systemd, root, UID, permissions, ACL, mount или kernel промени;
- cleanup/deletion на residual objects или evidence;
- E2/E3(b), AW-4 или H3 fault injection;
- Production операции;
- commit/push;
- Phase 1C-1.

## 15. Change / traceability log

- Консолидира source-derived E2 surface от Surface Specification Draft 0.3.
- Запазва declared-scope/actual-coverage, per-class enumeration и result-integrity структурата от Draft 0.3.
- Запазва read-only authority boundary и G0 acceptance checklist от Design Contract Draft 0.1.
- Адресира F-01: E2 result е отделен от lifecycle transition; exact downstream owner остава OPEN.
- Адресира F-02: E2 observation evidence е отделено от downstream disposition/action evidence; schema/persistence остава OPEN.
- Адресира F-03: mandatory class set се определя само от изрично одобрения declared scope; pending signals/timers остават предмет на E2-D07.
- Запазва по-пълната G0-3 формулировка за tmpfs/overlay/bind mount ownership/namespace и отворени memfd/shm обекти.
- Не затваря E2-D01…D12 или cross-cutting OPEN точките.
- Не променя G0, G0-VAL-E2 или D6.6b статусите.
- Не са изпълнявани команди, тестове, DB/Lab/runtime операции или промени.
- Не е дадено разрешение за техническа работа, Phase 1C-1, Production, commit или push.

**Заключение:** това е първата консолидирана канонична E2 G0 design draft. Тя премахва дублирането като посочва един E2 design source, изяснява observation срещу disposition и запазва всички неразрешени въпроси като OPEN. Не представлява human approval или G0 closure.
