# Phase 1C-0 — VERIFY-AT-LEASE E2 Surface Specification (DRAFT 0.2)

**Статус:** WORKING DESIGN SPECIFICATION — NOT APPROVED.  
**G0:** OPEN. **D6.6b:** NOT APPROVED.  
**Свързан регистър:** `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_02.md`  
**Нормативна основа:** синхронизираните M2 и G0-3 (с R30-E1/DB1), G0 Closure Assessment A2 и съществуващата E2 Surface Specification Draft 0.1.  
**Обхват:** уточняване на източниково установената минимална E2 surface, класификация на резултатите и точен регистър на решенията, които още липсват.  
**Не е:** implementation specification, тестов протокол за изпълнение, доказателство за runtime покритие, разрешение за Lab операция или G0 approval.

---

## 1. Цел и място в G0

VERIFY-AT-LEASE E2 е G0 design criterion. При всяко предоставяне на UID (lease) трябва да има независима read-only проверка; състоянието `FREE` в Access Ledger е авторитет за exclusivity, но само по себе си не доказва чистота на UID.

G0 трябва да одобри точната проверявана surface и границите ѝ. Това одобрение не доказва, че проверката е имплементирана, изпълнена или пълна в Lab.

## 2. Задължително разграничение: E2 срещу E3(b) и AW-4

| Елемент | Значение | Фаза |
|---|---|---|
| VERIFY-AT-LEASE E2 | Дефинирана и одобрена проверявана surface, result classification и fail-closed критерии | G0 design criterion |
| VERIFY-AT-LEASE E3(b) | Тестове с реални остатъчни обекти и negative controls | G1/G2 evidence; OPEN / NOT EXECUTED |
| TD1-E3(a) / AW-4 | Тестове за наследени writable FD | Отделен G1/G2 evidence ред; не е G0 prerequisite |

E2 не се представя като тестван чрез E3(b). E3(b) не се връща обратно като G0 prerequisite. Изпълнението на E3(b) или AW-4 изисква отделно изрично разрешение.

## 3. Източниково установена минимална логическа surface

Следните класове са посочени в G0-3. Тук се фиксира само това, което източниците действително задават. Не се измислят пътища, namespace coverage или enumeration методи, които липсват в източниците.

### 3.1 Процеси

**Източниково установено изискване:**
- Проверяват се процесите в целия `/proc`, а не само процесите в cgroup на последния principal.
- Търси се съвпадение на target UID с real UID, effective UID или saved UID.

**Не е установено:**
- Методът за snapshot/enumeration и доказване на пълнота.
- Кои host/target PID namespaces и procfs views са задължителни.
- Как се обработват процеси, които се появяват или приключват по време на scan-а.
- Как се класифицира permission/visibility failure.

„Целият `/proc`“ не се разширява мълчаливо до всички host namespaces, ако методът не ги вижда. Точната видимост трябва да бъде декларирана и приета.

### 3.2 Файлове и директории

**Източниково установени области:**
- principal scratch/work root;
- shared writable locations;
- `/tmp`;
- `/var/tmp`;
- `/dev/shm`.

Проверяват се файлове и директории, собственост на target UID, в изрично изброените области. Находка не се почиства автоматично и UID не се предоставя.

**Не е установено:**
- Точният principal scratch/work root.
- Изчерпателният списък на shared writable locations.
- Дали има допълнителни runtime-specific paths.
- Правилото за recursion/subdirectories, symlinks и mount points под/през изброените пътища.
- Как се откриват динамични mount transitions по време на проверката.

Следователно `/tmp`, `/var/tmp` и `/dev/shm` са изрично назовани базови области, но сами по себе си не представляват окончателен allowlist или доказателство за достатъчна coverage.

### 3.3 Временни файлови системи и memory-backed обекти

**Източниково установени категории:**
- tmpfs;
- overlay mounts;
- bind mounts;
- memfd обекти;
- shared-memory (`shm`) обекти.

G0-3 посочва mount-ове с target-UID ownership или монтирани в namespace на UID, както и отворени memfd/shm обекти, свързани с UID.

**Не е установено:**
- Кои mount namespaces/views са задължителни.
- Как се обхождат nested, bind, overlay и динамично появяващи се mounts.
- Как се идентифицират memfd и shared-memory обектите и се установява ownership.
- Как се доказва, че enumeration не е пропуснал невидим обект.

Не се заявява host-wide coverage без изрично определен и доказуем namespace/mount обхват.

### 3.4 IPC и sockets

**Източниково установени категории:**
- SysV IPC;
- POSIX IPC;
- AF_UNIX sockets — pathname и abstract namespace;
- message queues, свързани с target UID.

**Не е установено:**
- Конкретният enumeration метод за всеки тип.
- Ownership/attribution правилата.
- Namespace coverage.
- Поведението при обект, който се създава, променя или изчезва по време на scan-а.

### 3.5 Scheduler и transient обекти

G0-3 посочва:
- unfinished `at` jobs;
- `cron` entries/jobs;
- transient systemd units;
- pending signals/timers там, където са приложими и проверими.

**Не е установено:**
- Кои `at`/`cron` обекти са задължителни и как се доказва пълнотата.
- Кои user/system transient units принадлежат на target UID.
- Какво точно означава „unfinished“ за всеки подтип.
- Дали pending signals/timers са задължителна E2 категория или условна категория и какво точно се проверява.

Не се представят signals/timers като напълно дефиниран задължителен клас, преди това да бъде изрично решено.

## 4. E2 result classification

Следните резултати са предложените от Draft 0.1 категории. Поведението е запазено като proposal/fail-closed design direction, а не като вече приета operational policy.

| Резултат | Значение | Предложено последствие |
|---|---|---|
| `CLEAN_WITHIN_DECLARED_SCOPE` | Всички задължителни области са проверени успешно; няма приписани остатъчни обекти | Само означава, че няма finding в декларираната и успешно проверена surface. Не доказва други lifecycle условия и не е универсална гаранция. |
| `RESIDUAL_FOUND` | Открит е обект, приписан на target UID | UID остава `QUARANTINED`; няма `FREE`/reissue и няма автоматично cleanup. |
| `INCOMPLETE` | Поне една задължителна област не е проверена докрай | Fail-closed; UID не се връща във `FREE`. |
| `ERROR` | Проверка или задължителен механизъм е върнал грешка | Fail-closed; UID не се връща във `FREE`. |
| `TIMEOUT` | Проверяването е надхвърлило приетия времеви бюджет | Fail-closed; UID не се връща във `FREE`. |
| `ATTRIBUTION_UNCERTAIN` | Находка съществува, но не може надеждно да бъде приписана или изключена за target UID | Fail-closed; UID остава unavailable. Точните attribution критерии и mapping към D6E finding classes остават OPEN. |

`CLEAN_WITHIN_DECLARED_SCOPE` не означава „няма остатъци никъде“. То означава единствено „няма открити остатъци в декларирания и успешно проверен обхват“.

## 5. Read-only и evidence contract

E2 е read-only. E2 не:
- изтрива файлове или директории;
- прекратява или freeze-ва процеси;
- затваря sockets или IPC обекти;
- премахва mounts;
- изтрива/отменя scheduler или transient обекти;
- променя permissions, ACL, users, systemd units или runtime конфигурация;
- пише/затваря Access Ledger или променя pool lifecycle.

Предложен минимален evidence record:

| Поле | Предназначение |
|---|---|
| lease/target UID идентификатор | Кой lease и UID са проверени |
| start/end timestamp | Времеви граници |
| E2 specification/version identifier | Коя версия на критерия е използвана |
| клас на проверка | Процеси, файлове, mounts/memory, IPC/sockets, scheduler/transient |
| деклариран обхват | Пътища, namespaces и подмножества, които е трябвало да бъдат проверени |
| реално проверен обхват | Какво действително е било достъпно и проверено |
| резултат по клас | Clean, residual, incomplete, error, timeout или attribution uncertain |
| finding count и класификация | Брой/вид находки с проследимост |
| visibility/permission errors | Ограничения, които могат да направят резултата непълен |
| overall result | Един от приетите крайни резултати |
| decision/action | Quarantine/fail-closed outcome; без автоматично cleanup |

Точната схема и persistence location не са зададени. Не се създава втори lifecycle source of truth: Access Ledger остава авторитетът за exclusivity; E2 evidence описва резултата от проверката и не променя самостоятелно ledger state.

## 6. E2 design decision register

Таблицата разделя източниково установеното от липсващото решение. „Може да се дефинира документално“ не означава, че вече е прието. Нито един ред не е затворен с предположение.

| ID | Въпрос | Какво е установено | Какво остава за G0 |
|---|---|---|---|
| E2-D01 | Scratch/work roots и shared writable paths | Категориите са назовани; `/tmp`, `/var/tmp`, `/dev/shm` са изрично посочени | Точните principal roots и shared paths; recursion и path inventory. Нужен е изчерпателен списък, не предположение. |
| E2-D02 | Nested/bind/overlay/dynamic mounts | Тези mount класове са в scope | Точният mount traversal, nested mount handling и динамичните промени; как се отчита непълна видимост. |
| E2-D03 | Host/target namespaces | Процесите не се ограничават до последния principal cgroup; target UID namespace е релевантен за mount scope | Изчерпателен namespace/procfs/mount/IPC/socket scope. Изрично да се посочи какво остава извън scope. |
| E2-D04 | Process enumeration и UID attribution | Целият видим `/proc`; real/effective/saved UID | Приет enumeration/snapshot метод, race handling и критерий за пълнота. |
| E2-D05 | memfd, POSIX/SysV IPC, abstract AF_UNIX, message queues | Категориите са изрично назовани | Метод и visibility/ownership критерий за всяка категория. |
| E2-D06 | `at`, `cron`, transient systemd | Тези категории са посочени | Задължителни подтипове, ownership и критерий за пълнота. |
| E2-D07 | Pending signals/timers | Посочени са условно: там, където са приложими и проверими | Човешко/design решение дали са задължителни; ако да — точен обхват и наблюдаемост. |
| E2-D08 | Permission/visibility failures и races | Непроверена задължителна област не може да се отчита като clean | Точните failure classes, snapshot boundary и как race/visibility gap се отразява в result. |
| E2-D09 | Timeout/budget и доказване на completion | `TIMEOUT` и `INCOMPLETE` са предложени резултати | Приет времеви budget, completion criterion и измерим evidence за приключване. Стойност не се измисля тук. |
| E2-D10 | Residual vs legitimate object; attribution uncertainty | `ATTRIBUTION_UNCERTAIN` е отделен резултат; UID не се освобождава при неяснота | Attribution evidence threshold, правила за legitimate/system objects и съвместим mapping с D6E класовете. |
| E2-D11 | Privileges/visibility | E2 не може да твърди coverage, която observer не вижда | Минималният read-only visibility/privilege contract и как липсата му води до fail-closed. Няма разрешение за промяна на права. |
| E2-D12 | Root/M2 и други exclusions | Текущата основа изключва root/M2 от защитната граница; GP3 не е гарантирана | Изрично човешко приемане по G0-JA и точно описание на останалите exclusions. |

## 7. Съгласуване с BL-1/BL-2 и D6.6b.e

1. E2 finding не е доказателство, че holder е прекратен.
2. E2 `CLEAN_WITHIN_DECLARED_SCOPE` не е BL-1/BL-2 recovery proof и не доказва, че стар writer не може да пише.
3. `RESIDUAL_FOUND`, `INCOMPLETE`, `ERROR`, `TIMEOUT` и `ATTRIBUTION_UNCERTAIN` не разрешават `FREE`/reissue.
4. E2 не изпълнява `recover_uncertain`, process termination, host restart, ledger close или cleanup.
5. Няма автоматично mapping от E2 `ATTRIBUTION_UNCERTAIN` към R16 „impossible attribution“ или към D6E `unattributed`/`conflicting` finding. Тези mappings остават отделни OPEN решения.
6. UID quarantine, `pool_unsafe`, unit stop, holder termination proof и ledger state са различни състояния/действия. E2 не ги слива и не получава authority за тях.

## 8. Граници и остатъчен риск

- E2 проверява само одобрената и декларирана surface.
- Успешна проверка не доказва отсъствие на обекти извън нея.
- Липса на права/видимост, race, непълен namespace scope или timeout не са clean резултат.
- E2 не е cleanup или prevention mechanism.
- `QUARANTINED` не е `FREE`; освобождаването изисква отделен одобрен lifecycle/recovery процес.
- Access Ledger остава единственият source of truth за exclusivity.
- Root/M2 са извън заявената защитна граница; G0-JA човешкото приемане остава отделно и OPEN.
- GP3 не се представя като гарантирана; TD-2 prevention capability не се твърди.

## 9. G0 readiness assessment

Draft 0.2 прави източниково установената логическа surface и липсващите решения по-ясни, но **не затваря G0-VAL-E2**.

Причини:
- D01–D03: exact path и namespace inventory липсва.
- D04–D06: enumeration/ownership методите не са дефинирани.
- D07: pending signals/timers scope не е решен.
- D08–D11: race, timeout, attribution и visibility criteria не са приети.
- D12: root/M2 boundary изисква отделно човешко приемане.
- E2 acceptance criteria и evidence contract все още изискват независимо review и изрично приемане.

Нито един от тези пропуски не се запълва с runtime предположение. Ако точните пътища или visibility boundaries изискват Lab inventory, това е отделна read-only техническа дейност, която изисква отделно изрично разрешение; настоящият документ не я изпълнява и не я разрешава.

## 10. Извън обхвата и забрани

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

## 11. Следваща документална стъпка

Следващият ход е независим review на E2-D01…E2-D12 и разграничаване на:
1. решения, които могат да бъдат затворени с дизайн и изричен acceptance criterion;
2. човешки решения за scope и остатъчен риск;
3. факти, които не могат да се установят без отделно разрешен read-only Lab inventory;
4. G1/G2 runtime evidence, което не е G0 prerequisite.

След това G0 Register се актуализира само с доказаното документално състояние. Не се стартира техническа работа по подразбиране.

## 12. Change / evidence log

- Draft 0.2 прецизира source-derived minimum surface без да измисля exact paths, namespaces, tools, privileges или timeout values.
- E2-D01…E2-D12 са представени като отделни OPEN решения с ясно разграничение между design, human acceptance и бъдещо runtime evidence.
- E2 result classification и read-only/evidence границите са запазени като предложения, не като одобрена operational policy.
- Разграничението E2 / E3(b) / AW-4 е запазено.
- Съгласувани са E2, BL-1/BL-2 и D6.6b.e без сливане на authority или lifecycle.
- Не са изпълнявани команди, тестове, DB/Lab/runtime операции или промени.
- Не е дадено G0 approval или разрешение за техническа работа.
