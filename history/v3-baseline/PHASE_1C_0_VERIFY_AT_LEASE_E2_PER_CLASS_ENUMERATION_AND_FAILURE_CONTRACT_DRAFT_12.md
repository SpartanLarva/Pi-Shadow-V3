# Phase 1C-0 — VERIFY-AT-LEASE E2 Per-Class Enumeration & Failure Contract (DRAFT 0.12)

**Статус:** WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED.  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **D6.6b:** NOT APPROVED.  
**Обхват:** E2-D04, E2-D05, E2-D06 и E2-D08; допълва, но не заменя canonical `VERIFY-AT-LEASE E2 G0 Design Specification Draft 0.1`.  
**Свързани документи:** canonical E2 G0 Design Specification Draft 0.1; E2 Human Decision Sheet Draft 0.5 (pointer-only worksheet; no human decision accepted); E2 Consistency Review Draft 0.2; G0 Decision & Criteria Register Draft 0.20 (working pointer-sync candidate); Master Continuity R7.1 (working continuity candidate); E2/BL/D6E Alignment Note Draft 0.1.  
**Вид работа:** документален дизайн. Не е implementation specification, executable test protocol, Lab inventory или runtime evidence.

---

## 1. Цел и граници

Този документ предлага per-class contracts за:
- E2-D04 — process enumeration и UID attribution;
- E2-D05 — memfd, POSIX/SysV IPC, AF_UNIX sockets и message queues;
- E2-D06 — `at`, `cron` и transient systemd;
- E2-D08 — permission/visibility failures и races.

Целта е за всеки клас да се дефинира какво трябва да бъде наблюдавано, каква връзка с target UID е необходима, кога наблюдението е пълно, кога е непълно и какво evidence трябва да остане.

Този документ НЕ:
- избира конкретни команди, библиотеки, API или executable implementation;
- твърди, че настоящият Lab observer има нужните privileges или namespace visibility;
- задава точните paths, namespaces или subtype inventory;
- решава дали pending signals/timers са задължителни (E2-D07);
- задава timeout/budget (E2-D09);
- приема attribution thresholds или legitimate-object policy (E2-D10);
- задава privileges (E2-D11);
- избира overall-result precedence;
- определя downstream lifecycle owner, persistence location или Access Ledger действия;
- разрешава E2/E3(b), AW-4, Lab inventory, тестове, DB/runtime операции или промени.

Всички правила по-долу са PROPOSED до независимо review и изрично човешко приемане.

## 2. Непроменяеми инварианти

1. **Read-only:** observer само наблюдава и записва собственото си observation evidence. Не сигнализира, спира, freeze-ва или прекратява процеси; не изтрива/променя обекти; не затваря sockets/IPC; не променя mounts, permissions, ACL, scheduler entries, systemd units, ledger или UID lifecycle.
2. **Declared scope first:** класове и subtypes са задължителни само ако са изрично включени в одобрения declared scope. Нерешен клас не се пропуска мълчаливо.
3. **Actual coverage is explicit:** всяко наблюдение отчита какво действително е било видимо и проверено. „Няма намерени обекти“ не е доказателство за пълнота.
4. **No unsupported host-wide claim:** видимостта в конкретен procfs/namespace не се представя като видимост във всички host namespaces.
5. **No false CLEAN:** permission/visibility failure, incomplete enumeration или неразрешен race в задължителна област не могат да бъдат интерпретирани като липса на находки.
6. **No lifecycle authority:** E2 резултатът не извършва `QUARANTINED`/`FREE`, reissue, ledger close или pool lifecycle transition. Downstream owner остава OPEN.
7. **No recovery inference:** нито clean резултат, нито липсата на процес в един snapshot доказва, че стар holder не може повече да пише. BL-1/BL-2 остават отделни.
8. **Evidence preservation:** observation evidence и downstream disposition/action evidence са отделни записи/отговорности. Този документ не избира persistence location.

## 3. Общ per-class record contract

За всяка комбинация от E2 run и задължителен class/subtype се предлага следният логически запис:

| Поле | Значение |
|---|---|
| `run_id` | Идентификатор на E2 observation run |
| `lease_id` / target UID | Lease и UID, за които се извършва проверката |
| `class_id` / `subtype_id` | Точен object class и subtype |
| `declared_scope_ref` | Версия/идентификатор на одобрения declared scope |
| `declared_scope_item` | Очакваната path/namespace/subtype граница |
| `actual_coverage` | Реално наблюдаваната граница за този клас |
| `observation_window` | Начало и край на наблюдението |
| `enumeration_method_id` | Идентификатор на одобрения метод; не се задава тук |
| `target_relation` | Доказателствено установената UID/ownership/attribution връзка с target UID; namespace visibility се записва отделно като характеристика на observation scope и сама по себе си не доказва attribution |
| `completeness_result` | Независим факт за пълнотата на обхождането; стойностите и доказателственият праг се приемат отделно |
| `race_result` | Независим факт за наблюдавани промени/races; стойностите и доказателственият праг се приемат отделно |
| `visibility_errors` | Permission, namespace, traversal или други visibility ограничения |
| `finding_refs` | Проследими находки, без да се смесват с downstream действия |
| `class_result` | Един от предложените per-class outcomes в §7.2; не се смесва с отделните completeness/race измерения |
| `unresolved_dependency_refs` | Препратки към OPEN semantic/design dependencies, задължителни когато `class_result = SEMANTICS_UNRESOLVED`; логическо evidence поле, не приета schema |
| `evidence_integrity` | Версия/идентификатор за проверка на целостта на evidence |

Това е логически proposal, не schema. `completeness_result` и `race_result` са отделни наблюдавани измерения; `class_result` е отделна класификация от предложения vocabulary в §7.2. `SEMANTICS_UNRESOLVED` не заменя и не понижава действително установеното `completeness_result = COMPLETE`; то записва отделната невъзможност да се направи надеждна no-finding класификация при нерешена outcome-relevant семантика. Когато този outcome се използва, `unresolved_dependency_refs` трябва да сочи конкретната OPEN зависимост. Точните стойности, типове, сериализация и правилото за извеждане на `class_result` от наблюдаваните измерения остават за review/приемане; тук не се въвежда скрито mapping правило. Persistence, retention, integrity mechanism, owner и reviewer остават OPEN по cross-cutting evidence item / HD-E2-07.

Не се записва downstream `decision/action` като част от E2 result record. Ако бъде одобрено downstream действие, то трябва да има собствен evidence record и препратка към `run_id`/result, без E2 да го произвежда или удостоверява.

## 4. E2-D04 — Process enumeration and UID attribution

**Статус на раздела:** USER-CONFIRMED FOR DOCUMENTARY INTEGRATION — WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED.  
**Обхват на промяната:** само E2-D04. Приемането на текста не затваря E2-D04 и не представлява одобрение на G0, G0-VAL-E2 или D6.6b.  
**Граница на потвърждението:** USER-CONFIRMED FOR DOCUMENTARY INTEGRATION се отнася до базовия E2-D04 Process contract, интегриран в §4 с Draft 0.4. Формулировката на §4.3, т. 1 е owner-specified correction по F-01 (Draft 0.6) и не е отделно user-confirmed решение. Това потвърждение не е пълно техническо одобрение на E2-D04 или на Draft 0.9/0.10.

### 4.1 Източникови изисквания и граница на установеното

Canonical E2 Design Specification установява следните изисквания:
- Проверяват се процесите в целия видим `/proc`, а не само процесите в cgroup на последния principal.
- Target UID се съпоставя с real UID, effective UID или saved UID (RUID/EUID/SUID).

Тези изисквания не установяват сами по себе си host-wide visibility, задължителен PID namespace inventory, конкретен snapshot/enumeration метод или точна race semantics. „Целият видим `/proc`“ не означава автоматично видимост във всички host namespaces.

### 4.2 Process candidate и target-relation evidence

За всеки наблюдаван process candidate се записва, доколкото одобреният read-only метод позволява:
- process identity в рамките на наблюдавания procfs view;
- UID tuple: RUID, EUID и SUID;
- кой/кои UID атрибути съвпадат с target UID;
- procfs/PID namespace view, в който процесът е наблюдаван;
- observation window;
- дали identity и UID evidence са били четими и взаимно съгласувани.

**Предложено правило за candidate:** процесът е E2 finding candidate, ако поне един от RUID/EUID/SUID съвпада с target UID в наблюдавания view.

Това правило идентифицира candidate за последваща класификация. То не е само по себе си окончателна target attribution, доказателство за residual object или основание за downstream action. Атрибуцията и оценката на legitimate/system role остават в обхвата на E2-D10 и съответното човешко решение; този раздел не добавя threshold или exemption.

Identity и UID tuple трябва да бъдат обвързани с един и същ наблюдаван процес и observation window. Несъгласувани или противоречиви факти се запазват, а не се разрешават чрез предположение.

### 4.3 Enumeration и observation contract

Одобреният метод трябва да:
1. enumerates every process entry in the complete /proc view that the approved observation context is required to expose. Enumeration must not be restricted to the last principal's cgroup or any subset of entries in that /proc view. The approved observation context and mandatory PID namespace/procfs views, including the visibility baseline against which the complete /proc view is assessed, remain OPEN under E2-D03/E2-D11. A restricted or unavailable view or entry must be recorded as a visibility/coverage limitation under §4.5; it must not redefine or reduce declared scope and cannot support COMPLETE/CLEAN where it prevents checking a required view or entry.
2. отчита реално видимите entries, както и всяка недостъпна или нечетима entry;
3. извлича process identity и UID tuple чрез read-only наблюдение;
4. различава process exit, PID reuse и промяна на credentials, доколкото одобреният метод позволява това;
5. запазва observation window и границата на snapshot consistency;
6. документира actual coverage спрямо declared scope;
7. не заявява atomic snapshot или host-wide coverage без отделно доказателство за съответната гаранция.

Тук не се избира конкретен OS interface, команда, API, инструмент, privilege или Lab-specific метод.

### 4.4 Race и identity consistency

Процес, който изчезва преди прочитането на задължителните identity/UID полета, или при който identity/UID информацията се променя несъвместимо по време на наблюдението, се запазва като race/unstable observation.

Ако такъв race може да скрие или промени target-UID finding set в задължителния scope, Process class не може да бъде CLEAN. Точната класификация между предложените non-clean per-class outcomes остава предмет на приетия result vocabulary и отделния aggregation design.

Повторно сканиране може да бъде разгледано като design option, но само по себе си:
- не доказва атомарен snapshot;
- не премахва възможността за краткотраен процес между наблюденията;
- не доказва пълнота само защото две обхождания са еднакви.

**Изрична времева граница:** този proposal не твърди, че enumeration може да открие процес, който се появява и приключва изцяло между наблюденията и никога не става видим за одобрения метод. `COMPLETE` може да означава единствено пълнота спрямо изрично приетия procfs/PID view, метода и observation semantics. То не означава атомарен snapshot или доказателство за отсъствие на всеки краткотраен процес през целия времеви интервал. Ако методът не може да установи дали race е скрил target-UID процес в задължителния scope, резултатът не може да бъде CLEAN. Точната допустима времева граница остава OPEN.

### 4.5 Completeness, visibility и coverage

Process class може да бъде `COMPLETE` само ако:
- declared procfs/PID namespace scope е изрично известен;
- всички задължителни process entries в този scope са отчетени;
- задължителните identity/UID полета са достъпни или всяка липса е изрично класифицирана;
- няма unresolved race, който може да промени target-UID finding set;
- actual coverage е документирана и съпоставима с declared scope.

Нечетим `/proc` entry, ограничен procfs view, липса на необходима namespace visibility, прекъсване на enumeration или неразрешен race не се интерпретират като доказателство, че процесът не съществува или че target UID не присъства.

`COMPLETE` е ограничено до приетия scope, view, метод и observation semantics. Не е host-wide или continuous-time гаранция.

**Completeness и attribution certainty (gate).** Enumeration completeness и semantic/attribution certainty са отделни измерения. Пълна enumeration на приетия Process scope сама по себе си не установява, че target-UID finding set е пълен, докато UID namespace/mapping или process-versus-thread credential semantics остават неразрешени (§4.7; E2-D03/E2-D11).

**Fail-closed trigger за OPEN семантични зависимости.** Докато релевантна UID namespace/mapping или process-versus-thread credential dependency е OPEN, и нейната приложимост към одобрения declared scope е потвърдена или не може да бъде установена чрез прието evidence/rule, Process class не може да бъде класифициран като `COMPLETE_NO_FINDING` и не може да подкрепя CLEAN. Това е консервативното interim правило; не се изисква observer-ът да доказва контрафактически, че зависимостта със сигурност ще промени finding set. Отсъствието на видим candidate не доказва, че зависимостта е неприложима или безвредна.

Изключение може да се разглежда само когато изрично прието техническо правило и доказателство за конкретния declared scope установяват, че нерешената зависимост не може да промени target-UID finding set. Такова scope-specific доказателство не затваря автоматично общата OPEN dependency и не разширява гаранцията извън точно посочения scope, observation context и метод. Ad hoc преценка на observer, липса на наблюдаван пример или предположение не са достатъчни. Никой observer не може сам да приеме UID mapping, enumeration unit или credential semantics.

Когато enumeration е завършила, няма видим finding candidate, но gate-ът блокира no-finding класификацията, предложеното per-class състояние е `SEMANTICS_UNRESOLVED` (§4.6 и §7.2). `completeness_result = COMPLETE` се запазва като факт; `class_result` не се подменя с `INCOMPLETE`, `NOT_OBSERVABLE` или `RACE_UNRESOLVED`. Ако има finding candidate, той остава `COMPLETE_WITH_FINDING`, а target attribution се записва отделно и се разглежда по E2-D10/HD-E2-03.

За всеки `SEMANTICS_UNRESOLVED` record се запазват поне: конкретната OPEN dependency reference; declared scope/specification reference; какво е наблюдавано и какво остава неразрешено; evidence-based обяснение защо приложимостта на dependency към declared scope не може да бъде изключена чрез вече прието правило/evidence; дали има изрично прието правило, което доказва invariance; и препратка към техническата оценка/review, ако такава съществува. Не се изисква observer-ът да доказва контрафактически, че dependency със сигурност би променила finding set. Това е предложено evidence minimum, не окончателна schema или persistence contract.

Този документ не назначава формален reviewer, не разпределя нова техническа decision authority и не приема самата семантика. Cross-cutting owner/reviewer authority остава OPEN по Register/HD-E2-07. Поради това към текущия статус няма наличен operational path за използване на изключението: то може да се приложи едва след изрично определяне и приемане на reviewer/technical acceptance authority и процедурата за приемане на техническото правило. Дотогава се прилага fail-closed trigger-ът по-горе. Нито една от тези промени не задава overall-result precedence или aggregation.

### 4.6 Предложени per-class outcomes за Process

За Process class се използва предложеното в общия §7.2 per-class vocabulary:
- `COMPLETE_NO_FINDING` — целият одобрен Process scope е проверен и няма finding candidate; не се използва, когато gate-ът за completeness и attribution certainty в §4.5 не позволява това;
- `COMPLETE_WITH_FINDING` — целият одобрен Process scope е проверен и има поне един finding candidate;
- `INCOMPLETE` — част от задължителния scope не е проверена докрай;
- `NOT_OBSERVABLE` — задължителният scope не е достъпен за observer;
- `RACE_UNRESOLVED` — времевата промяна не позволява надеждна класификация.
- `SEMANTICS_UNRESOLVED` — enumeration е завършила (`completeness_result = COMPLETE`), но няма видим finding candidate и нерешена, outcome-relevant identity/UID comparison семантика не позволява надеждна no-finding класификация. Използва се само когато са изпълнени условията на Process gate-а в §4.5; не означава непълна enumeration, липса на observer visibility или temporal race.

Това са предложени per-class стойности, не нови overall E2 outcomes и не са operational policy. За Process class `SEMANTICS_UNRESOLVED` е допустим само при условията на §4.5; употребата му за други класове не се подразбира и изисква отделен subtype/class contract. `COMPLETE_WITH_FINDING` не означава автоматично `RESIDUAL_FOUND`; candidate attribution се разглежда отделно по E2-D10. Нито един от тези outcomes не се обявява за приет чрез тази редакция. Нито един от тези outcomes не заобикаля gate-а за completeness и attribution certainty в §4.5.

#### 4.6.1 Adversarial scenario matrix — Process class

| Сценарий | Наблюдавани факти / unresolved condition | Предложен `class_result` | CLEAN |
|---|---|---|---|
| 1 | Enumeration е завършила; няма candidate; приложимите comparison semantics са приети и разрешени | `COMPLETE_NO_FINDING` | Възможен само ако всички останали CLEAN gates са изпълнени |
| 2 | Enumeration е завършила; няма candidate; релевантна UID/thread dependency е OPEN и е приложима или приложимостта не може да се установи | `SEMANTICS_UNRESOLVED` с `completeness_result = COMPLETE` | Забранен |
| 3 | Enumeration е завършила; има candidate; target attribution не е надеждно установена | `COMPLETE_WITH_FINDING` плюс отделно unresolved attribution evidence | Забранен |
| 4 | Задължителна част от declared scope не е проверена докрай; няма candidate в наблюдаваната част | `INCOMPLETE` | Забранен |
| 5 | Enumeration е завършила; има candidate; target relation/object-role evidence е достатъчно за reliable residual attribution по приетите правила | `COMPLETE_WITH_FINDING` плюс отделно attribution evidence | Забранен |
| 6 | Enumeration е завършила; няма candidate; след изрично определяне/приемане на reviewer authority и acceptance procedure, прието техническо правило и scope-specific evidence доказват, че OPEN dependency не е приложима или не може да промени finding set за този точен scope | `COMPLETE_NO_FINDING` | Възможен само ако всички останали CLEAN gates са изпълнени; общата OPEN dependency не се затваря автоматично |

Тази матрица проверява Process semantic-gate representability; тя не е изчерпателен списък на всички per-class outcomes. `NOT_OBSERVABLE` и `RACE_UNRESOLVED` остават отделните outcomes, дефинирани в §4.6. Ако едновременно са налице няколко non-clean условия (например unresolved race и unresolved semantics), независимите completeness/race/visibility/semantic факти се запазват отделно. Този proposal не задава per-class precedence или tie-break за извеждане на единичен `class_result`; правилото за derivation остава OPEN по §3 и отделния aggregation/design review. Никое съвпадение на условия не може да подкрепи CLEAN. За сценарии 3 и 5 точната overall classification остава subject to E2-D10/HD-E2-03 и отделната aggregation decision HD-E2-05.

### 4.7 OPEN зависимости за E2-D04

E2-D04 остава OPEN до дефиниране, доказване и review на:
- точния PID/procfs namespace scope и задължителните views;
- одобрения observation context (E2-D03/E2-D11), в рамките на който се оценява „complete /proc view“;
- задължителните PID namespace/procfs views (E2-D03);
- visibility baseline, спрямо която се оценява complete `/proc` view (E2-D03/E2-D11);
- UID namespace/mapping, в който наблюдаваният UID кортеж (RUID/EUID/SUID) се интерпретира и сравнява с target UID (E2-D03/E2-D11, където е приложимо);
- единицата на изброяване и credential evidence — process или thread/task, включително дали разликите в credentials на ниво thread са релевантни за приетия observation model;
- concrete read-only enumeration/snapshot method;
- process identity и PID reuse handling;
- credential-change и race boundary;
- completeness evidence и допустимите visibility gaps;
- точната граница на `COMPLETE` спрямо приетия метод и observation semantics.

Approved observation context, mandatory PID namespace/procfs views и visibility baseline остават OPEN; E2-D03 и E2-D11 остават OPEN. Тук не се избира конкретен namespace, visibility baseline, privilege или implementation method.

Допълнително остават OPEN:
- Приета техническа основа и evidence rule за оценка дали OPEN UID mapping или process/thread credential semantics могат да променят target-UID finding set, включително допустимите доказателства за scope-specific invariance.
- Формален reviewer/technical acceptance owner за тази оценка и за разрешаване на семантичните зависимости; ролите остават OPEN и не се назначават от този proposal.

Този документ не попълва тези точки с предположения и не разрешава Lab inventory.

### 4.8 Read-only и authority boundary

E2-D04 описва само наблюдение и evidence. Той не разрешава и не извършва:
- signal, termination, freeze или промяна на процес;
- промяна на permissions, credentials, namespaces, mounts или systemd;
- cleanup или промяна на наблюдавани обекти;
- Access Ledger write/close или UID lifecycle transition;
- quarantine, release, reissue или recovery;
- Lab/DB/runtime inventory или execution.

Downstream disposition owner остава OPEN. E2 остава read-only observer.

### 4.9 Статус след тази редакция

- E2-D04 остава **OPEN**.
- G0 и G0-VAL-E2 остават **OPEN**.
- D6.6b остава **NOT APPROVED**.
- Текстът е изрично потвърден от потребителя за документална интеграция. Това потвърждение не представлява техническо одобрение на E2-D04, operational policy или G0.
- Потвърждението се отнася до базовия E2-D04 Process contract в §4 (Draft 0.4). Т. 1 на §4.3 е owner-specified correction по F-01 (Draft 0.6), а не отделно user-confirmed решение. Това не е пълно техническо одобрение на E2-D04 или на Draft 0.9/0.10.
- Не се променят E2-D05, E2-D06, E2-D08, E2-D10, Human Decision Sheet или Register.

## 5. E2-D05 — Memory-backed objects, IPC, sockets and message queues

### 5.1 Източникова основа

Canonical E2 Design Specification назовава:
- отворени memfd/shm обекти, свързани с UID;
- SysV IPC;
- POSIX IPC;
- AF_UNIX sockets — pathname и abstract namespace;
- message queues, свързани със/собственост на target UID.

Източниците не дефинират точните kernel/user-space interfaces, namespace coverage, ownership rules за всеки subtype или enumeration method.

### 5.2 Общ subtype contract

За всеки subtype в одобрения declared scope трябва да се дефинират отделно:

1. **Object identity:** как се идентифицира обектът без да се разчита само на повторно използваемо име/път.
2. **Target relation:** кой доказуем атрибут свързва обекта с target UID — owner UID, creator UID, process reference или друга source-grounded връзка. Namespace membership/visibility сама по себе си описва къде обектът може да бъде наблюдаван; тя не доказва ownership или връзка с target UID, освен ако отделно приет subtype-specific evidence не установи такава връзка.
3. **Visibility domain:** в кои IPC/mount/user namespaces и object registries се извършва наблюдението.
4. **Enumeration boundary:** кои обекти са включени и кои са извън declared scope.
5. **Lifecycle/race boundary:** как се записва обект, създаден, изтрит, преименуван, затворен или променен по време на наблюдението.
6. **Completeness evidence:** как се доказва, че всички обекти в приетия scope са били разгледани.
7. **Attribution uncertainty:** какво се случва, когато видимост има, но връзката с target UID е недостатъчна.

Наличието на pathname, име или познат identifier само по себе си не доказва ownership. Липсата на pathname не доказва липса на обект, особено за abstract или memory-backed обекти.

### 5.3 Per-subtype requirements

| Subtype | Минимален design contract | Не може да се приема без доказателство |
|---|---|---|
| memfd | Идентичност на memory-backed object; връзка към процес/UID; namespace/FD visibility; lifetime/race boundary | Че всички memfd обекти са видими от един filesystem path или че pathname scan ги покрива |
| POSIX shm | Одобрен subtype inventory; object identity; owner/creator/consumer relation; mount/namespace scope; unlink/lifetime semantics | Че файлово име само по себе си доказва всички live references или пълнота |
| SysV shared memory | Segment identity; owner/creator/attachment relation; IPC namespace scope; enumeration completeness | Че един namespace view показва всички host segments |
| SysV message queues | Queue identity; owner/creator relation; IPC namespace scope; pending/live semantics | Че ownership може да се изведе само от име или че queue е непременно residual |
| POSIX message queues | Name/object identity; owner relation; namespace/mount visibility; lifetime/race semantics | Че pathname traversal покрива всички обекти и namespace views |
| AF_UNIX pathname sockets | Socket identity; filesystem path scope; owner/process relation; mount namespace and unlink/lifetime semantics | Че path scan доказва всички active socket references |
| AF_UNIX abstract sockets | Abstract identity; network namespace scope; owner/process attribution; observation window | Че filesystem scan може да открие или изключи abstract sockets |

Таблицата задава какво трябва да бъде дефинирано; не твърди, че съответният механизъм е наличен или наблюдаем в Lab. Ако даден subtype не може да бъде наблюдаван с достатъчна видимост, той не може да бъде silently marked COMPLETE.

### 5.4 Proposed finding vs attribution

Предлага се да се разделят две стъпки:
- **Object observed:** обектът е наблюдаван в declared scope.
- **Target relation established:** има достатъчно evidence за връзка с target UID според отделно приетия attribution criterion.

Ако обект е наблюдаван, но target relation не може да бъде установена или изключена, той не се изхвърля от evidence и не се маркира като clean. Той се записва като attribution-uncertain candidate; крайната класификация и последствията остават E2-D10/HD-E2-03.

Този proposal не въвежда mapping към D6E `unattributed`/`conflicting` или R16 „impossible attribution“.

### 5.5 Completeness и races

Per-subtype class result не може да бъде COMPLETE, ако:
- задължителен namespace/object registry не е видим;
- enumeration прекъсне или върне permission/visibility error;
- обект се променя/изчезва в критичен момент и не може да бъде класифициран;
- не е доказана връзката между declared scope и actual coverage;
- subtype е пропуснат поради липса на implementation support.

При обект, който се появява/изчезва по време на scan, evidence трябва да запише наблюдавания lifecycle/race факт, а не да го третира като отсъстващ обект.

### 5.6 OPEN зависимости

E2-D05 остава OPEN до:
- точен subtype inventory в declared scope;
- per-subtype observation/identity method proposal;
- owner/creator/process attribution model;
- IPC, mount и network namespace visibility contract;
- lifecycle/race semantics;
- completeness и evidence contract.

## 6. E2-D06 — Scheduler and transient objects

### 6.1 Източникова основа

Canonical E2 Design Specification назовава:
- unfinished `at` jobs;
- `cron` entries/jobs;
- transient systemd units;
- pending signals/timers, където са приложими и проверими.

Pending signals/timers остават E2-D07 и не се включват като задължителни по този документ.

### 6.2 `at` jobs

Предложеният contract трябва да дефинира:
- кои `at` job states/subtypes са в declared scope;
- как се установява owner/target UID relation;
- какво означава „unfinished“ за всеки включен state;
- как се отчита job, който е в transition, изпълнява се или приключва по време на scan;
- как се доказва completeness на съответния scheduler view.

Не се приема, че всяка историческа или вече изпълнена job е residual. Не се дефинира „unfinished“ само чрез наличие на запис/файл без state semantics.

### 6.3 `cron`

Предложеният contract трябва да разграничи:
- user-specific entries;
- system-level entries, ако са включени в declared scope;
- активни scheduler definitions срещу исторически/log artifacts;
- owner/target UID relation;
- промяна на entry по време на observation window.

Точните subtypes и системни locations не се измислят тук. Те изискват source-grounded inventory и изрично declared scope.

### 6.4 Transient systemd units

Предложеният contract трябва да дефинира:
- кои transient unit types/states се включват;
- user manager срещу system manager scope;
- доказуема връзка към target UID (owner, invoking process, unit properties или друга приета relation);
- какво означава active, queued, failed, stopping, expired или друга state за целите на E2;
- как се обработват unit transitions по време на scan.

Не се приема, че всеки unit, видим в system manager, принадлежи на target UID. Не се приема и че user manager visibility доказва host-wide coverage.

### 6.5 Race/completeness

Ако scheduler entry/unit се създава, променя, стартира, завършва или изчезва по време на observation:
- записва се наблюдавания state и времевата граница;
- не се прави inference за state преди/след observation;
- ако промяната пречи да се установи дали задължителен обект е останал непроверен, class result е non-clean;
- E2 не отменя, спира или променя scheduler/unit обекта.

### 6.6 OPEN зависимости

E2-D06 остава OPEN до:
- точни `at`/`cron`/transient systemd subtypes;
- owner/target relation за всеки subtype;
- дефиниция на „unfinished“/relevant state;
- manager/namespace visibility;
- completeness и transition/race handling.

Pending signals/timers не се решават в този документ.

## 7. E2-D08 — Permission, visibility and race failure taxonomy

### 7.1 Предложени failure dimensions

Вместо една обща „scan failed“ категория се предлага всеки проблем да се записва по измерение:

| Dimension | Пример за наблюдаван проблем | Какво доказва | Какво НЕ доказва |
|---|---|---|---|
| Permission | Access denied / insufficient read access | Observer не е успял да прочете конкретния обект/поле | Че обектът не съществува |
| Namespace visibility | Не е наблюдаван или не е достъпен задължителен namespace/view | Actual coverage е по-тясна от declared scope | Че няма обекти извън видимия view |
| Enumeration failure | Източникът на enumeration е върнал грешка или прекъсване | Класът не е проверен докрай | Че частичният резултат е пълен |
| Object race | Обектът се е появил/изчезнал/променил по време на observation | Съществува времева несигурност за този обект | Че крайният snapshot представя цялото observation window |
| Identity/attribution failure | Липсват или си противоречат identity/owner атрибутите | Target relation не е установена надеждно | Че обектът е легитимен или несвързан |
| Scope mismatch | Declared item не е покрит от actual observation | Изискваната surface не е проверена | Че останалата проверена част компенсира пропуска |
| Observer interruption | Observer прекъсва/губи достъп преди completion | Run/class е непълен | Че последният записан partial result е CLEAN |

Това са proposed taxonomy dimensions. Точните error codes, mapping към шестте E2 result classes и aggregation остават предмет на review.

### 7.2 Предложени per-class outcomes

За всеки задължителен class/subtype се предлага:
- `COMPLETE_NO_FINDING` — проверен е целият одобрен scope, няма finding;
- `COMPLETE_WITH_FINDING` — проверен е целият scope и има поне един finding candidate;
- `INCOMPLETE` — част от scope не е проверена докрай;
- `NOT_OBSERVABLE` — задължителният scope не е достъпен за observer;
- `RACE_UNRESOLVED` — времевата промяна не позволява надеждна класификация.
- `SEMANTICS_UNRESOLVED` — enumeration е завършила, но нерешена outcome-relevant semantic dependency не позволява надеждна no-finding класификация; за Process class се прилагат конкретните условия на §4.5.

Тези стойности са предложения за per-class vocabulary, не нови глобални E2 outcomes и не са приети. `SEMANTICS_UNRESOLVED` не замества `completeness_result`; при този outcome завършената enumeration остава записана като `COMPLETE`. Употребата му извън Process class не се подразбира и изисква отделен class/subtype contract. Тези стойности не трябва да се смесват с шестте overall result classes. Mapping-ът към overall result се дефинира отделно в aggregation proposal и HD-E2-05.

### 7.3 Fail-closed proposal

Ако задължителен клас е `INCOMPLETE`, `NOT_OBSERVABLE`, `RACE_UNRESOLVED` или `SEMANTICS_UNRESOLVED`, E2 не може да произведе `CLEAN_WITHIN_DECLARED_SCOPE`. При `SEMANTICS_UNRESOLVED` фактическата enumeration completeness се запазва отделно; този outcome не се преименува на `INCOMPLETE`.

Ако има finding candidate, но target attribution е неясна, E2 не може да го изтрие/игнорира или да го представи като clean. Той запазва observation evidence и оставя крайната attribution класификация на E2-D10/HD-E2-03. Candidate-level attribution uncertainty не се представя като `SEMANTICS_UNRESOLVED`, когато candidate съществува.

Точната overall-result precedence и downstream fail-closed enforcement owner остават OPEN. E2 не извършва quarantine/lifecycle transition.

### 7.4 Retry policy

Този документ не предлага автоматичен безкраен retry. Ако бъде разглеждан ограничен retry:
- трябва да има предварително определен брой/условие за опитите;
- всеки опит и причината за повторение се записват;
- изчерпването на retry budget не може да стане CLEAN;
- retry не трябва да скрива първоначалния race/visibility failure;
- retry не трябва да променя обектите или lifecycle state.

Точният retry budget е OPEN и зависи от E2-D09. До приемането му failure остава видим като non-clean evidence; не се допуска implicit retry loop.

## 8. Съпоставка с шестте E2 overall results

Тази таблица е само mapping proposal за review; не задава precedence при едновременно настъпили резултати.

| Per-class evidence / result condition | Възможно overall result | Ограничение |
|---|---|---|
| Всички задължителни класове са `COMPLETE_NO_FINDING`; actual coverage доказуемо покрива всеки задължителен item от одобрения declared scope; няма scope gap, unresolved race, visibility gap или `SEMANTICS_UNRESOLVED` | `CLEAN_WITHIN_DECLARED_SCOPE` | Само в одобрения scope; не е BL recovery proof |
| Поне един class е `COMPLETE_WITH_FINDING`, има candidate и отделното attribution/object-role evidence го класифицира като надеждно attributed residual finding по приетите правила | `RESIDUAL_FOUND` | E2 не извършва quarantine/cleanup/reissue |
| Непълен задължителен class/subtype (`INCOMPLETE`) | `INCOMPLETE` | Не е clean |
| Observer/enumeration error | `ERROR` или `INCOMPLETE` според бъдещото прието правило | Точното разграничение остава OPEN |
| Приет time budget е надхвърлен | `TIMEOUT` | Budget/completion contract остава E2-D09 |
| Поне един class е `COMPLETE_WITH_FINDING`, има candidate, но отделното target-attribution evidence не установява надеждна attribution | `ATTRIBUTION_UNCERTAIN` | Candidate-level attribution; няма автоматично mapping към D6E/R16 |
| Поне един задължителен Process class е `SEMANTICS_UNRESOLVED` | Не се задава direct overall mapping от този proposal | CLEAN е забранен; class evidence и OPEN dependency се запазват. Overall-result assignment/precedence остава OPEN по aggregation proposal / HD-E2-05. |

Не се задава приоритет между тези резултати. Ако повече от едно условие е вярно, всички per-class facts се запазват; overall aggregation остава отделна OPEN точка.

## 9. Предложен evidence minimum за D04–D06/D08

За всяка находка или failure:
- run/lease/target UID reference;
- class/subtype;
- object identity или стабилен observation reference, ако е достъпен;
- declared scope item и actual coverage;
- observation start/end;
- target relation и атрибутите, върху които се основава;
- enumeration/completeness state;
- race/visibility/permission failure dimension;
- raw observation reference или минимални доказателствени полета, достатъчни за независим review;
- classification status и причината;
- метод/specification version.

Не се записват секрети или несвързани данни извън необходимото за evidence. Точният data minimization, schema, persistence, retention/integrity и reviewer contract остават cross-cutting OPEN / HD-E2-07.

## 10. OPEN register impact

| ID | Предложено покритие от този документ | Какво остава OPEN |
|---|---|---|
| E2-D04 | Process target relation, enumeration/completeness, identity/UID observation, race/visibility contract; proposed `SEMANTICS_UNRESOLVED` state and interim fail-closed trigger for unresolved UID/thread semantics | PID/procfs namespaces, concrete method, actual visibility, accepted race semantics, UID mapping and process/thread credential semantics, evidence-backed invariance rule, formal reviewer/technical acceptance authority |
| E2-D05 | Per-subtype contracts за memfd, POSIX/SysV IPC, AF_UNIX pathname/abstract, message queues | Точен subtype inventory, namespace views, конкретни methods, attribution thresholds |
| E2-D06 | `at`, `cron`, transient systemd contract; pending signals/timers изключени от решението тук | Subtypes, owner relation, unfinished/state semantics, manager visibility |
| E2-D08 | Failure dimensions, expanded proposed per-class vocabulary including `SEMANTICS_UNRESOLVED`, fail-closed no-CLEAN rule | Accepted vocabulary, exact mapping, aggregation/precedence, measurable completion/retry budget |
| Cross-cutting evidence | Предложен минимален logical record | Final schema, persistence, retention/integrity, owner/reviewer |
| HD-E2-03 | Разграничава observed object от established target relation | Human acceptance на attribution/risk policy след пълно предложение |
| HD-E2-04 | Не задава timeout/retry value | Изисква отделен completion/cost proposal и измервателен план |
| HD-E2-05 | Не задава overall precedence | Изисква пълен aggregation proposal и human decision |

Този документ не затваря нито един E2-D ред и не променя HD-E2-01…08.

## 11. Независим review checklist

Reviewer трябва да провери:
- [ ] Всеки клас/subtype е traceable към source-derived E2 surface.
- [ ] Няма unsupported claim за host-wide, namespace-wide или atomic snapshot coverage.
- [ ] Process UID relation включва RUID/EUID/SUID и не се смесва с economic/production decision.
- [ ] Пълна enumeration с нула candidates и нерешена outcome-relevant UID/thread semantics има изрично `SEMANTICS_UNRESOLVED` представяне; `completeness_result = COMPLETE` се запазва.
- [ ] Шестте adversarial scenarios имат еднозначни per-class classifications без неразрешено overall precedence.
- [ ] Process PID reuse, exit/change races са изрично адресирани.
- [ ] Всеки IPC/socket/memory subtype има отделен identity, ownership, namespace, lifetime и completeness contract.
- [ ] Pathname и abstract AF_UNIX sockets не се третират като еднакво видими.
- [ ] `at`, `cron` и transient systemd не се смесват в общ неясен „scheduler“ клас.
- [ ] „unfinished“ и unit/job state не са измислени без subtype-specific semantics.
- [ ] Permission/visibility failures никога не се третират като липса на обект.
- [ ] Race/incomplete/semantics-unresolved не може да доведе до CLEAN.
- [ ] При `SEMANTICS_UNRESOLVED` действителното enumeration completeness остава отделно записано; няма двусмислено null или претоварване на `INCOMPLETE`/`ATTRIBUTION_UNCERTAIN`.
- [ ] OPEN semantic dependency не се обявява за безвредна от observer; scope-specific invariance изисква изрично прието техническо правило и evidence.
- [ ] §8 не смесва per-class outcomes с candidate-level attribution и не въвежда overall precedence.
- [ ] E2 остава read-only и не изпълнява lifecycle/ledger действия.
- [ ] Няма automatic mapping към D6E/R16 и няма BL recovery inference.
- [ ] Няма нов source of truth или нов component, предложен само за удобство.
- [ ] OPEN dependencies и human decisions остават видими.

## 12. Следващи стъпки

1. Draft 0.10 adversarial review и Draft 0.11 targeted follow-up review са завършени в посочения ограничен обхват; резултатите и ограниченията им са записани в §§22–23 и в текущия Register/Master. Следващата стъпка е owner documentary review на синхронизирания кандидатен комплект: Per-Class Draft 0.12, Register Draft 0.20, Human Decision Sheet Draft 0.5 и Master R7.1. Този review е за навигация, provenance и съгласуваност на документите; не е техническо одобрение, human acceptance или G0 closure. E2-D04 остава OPEN.
2. При review findings — минимални корекции само в този proposal; не се променя canonical E2 spec без доказана нужда.
3. Отделно разработване на E2-D09 completion/budget proposal, E2-D10 attribution proposal, overall aggregation proposal, evidence schema/persistence proposal и existing downstream authority proposal.
4. E2-D01…D03/D11 inventory-dependent scope остава отделно и изисква изрично разрешение за read-only Lab inventory.
5. След завършен design/review пакет се актуализира Register; human decisions остават на Emo.

## 13. Статус и ограничения

- E2-D04…D06 и D08 остават OPEN; този документ е PROPOSED / NOT APPROVED.
- E2-D01…D03, D07, D09…D12 остават OPEN.
- Трите cross-cutting OPEN точки остават OPEN.
- HD-E2-01…HD-E2-08 остават OPEN.
- G0-VAL-E2 остава OPEN; G0 остава OPEN; D6.6b остава NOT APPROVED.
- Не е извършвана Lab/DB/runtime inventory, команда, тест, code change или operational action.
- Не е дадено разрешение за Claude execution, sandbox implementation, E2/E3(b), AW-4, Lab inventory, permissions/mount/systemd/root действия, Production, commit/push или Phase 1C-1.

**Заключение:** документът превръща E2-D04…D06 и D08 от общи OPEN теми в конкретни, reviewable per-class contracts, без да твърди непроверена Lab capability или да взема човешки решения. Това е документален напредък, не runtime доказателство и не G0 closure.

## 14. Draft 0.2 change log — independent review corrections

Draft 0.2 incorporates only the concrete documentary findings from the independent review of Draft 0.1 against:
- canonical `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md`;
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_01.md`;
- current `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_07.md`;
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_CONSISTENCY_REVIEW_DRAFT_02.md`.

Corrections:
1. **Coverage direction:** §8 requires actual coverage to cover every mandatory item in the approved declared scope. Containment of actual coverage within declared scope is not sufficient for CLEAN.
2. **Per-class record semantics:** completeness and race are separate observation dimensions; `class_result` is the proposed per-class classification. No unapproved mapping rule is introduced.
3. **Process temporal boundary:** the proposal explicitly disclaims detection of a process that appears and exits entirely between observations and is never visible to the approved method. COMPLETE is bounded by the accepted view/method/observation semantics, not an atomic or continuous-time guarantee.
4. **Namespace versus attribution:** namespace membership is treated as visibility/scope information, not by itself proof of target-UID ownership or relation.

No implementation method, command, API, Lab capability, privilege, exact path/namespace inventory, timeout, retry budget, attribution threshold, overall precedence, downstream owner, persistence location or operational policy has been selected.

These corrections do not close E2-D04…D06 or D08, do not change HD-E2-01…08, do not close any cross-cutting item, and do not change G0/G0-VAL-E2/D6.6b status. No Lab/DB/runtime work or execution authority is implied.


## 15. Draft 0.3 change log — target_relation terminology clarification

Draft 0.3 makes one narrowly scoped clarification in §3:
- `target_relation` now means an evidence-established UID/ownership/attribution relation to the target UID.
- Namespace visibility is recorded separately as an observation-scope characteristic and is not, by itself, attribution evidence.

This aligns the §3 logical record description with the explicit distinction already stated in §5.2. No schema, attribution threshold, subtype rule, implementation method, result mapping, status, or authority boundary is changed.

E2-D04…D06 and D08 remain OPEN. HD-E2-01…08 and all cross-cutting items remain OPEN. G0-VAL-E2 remains OPEN; G0 remains OPEN; D6.6b remains NOT APPROVED. No Lab/DB/runtime work or execution authority is implied.


## 16. Draft 0.4 change log — E2-D04 Process contract integration

Draft 0.4 integrates the E2-D04 Process Enumeration and UID Attribution Contract proposal explicitly confirmed by the user for documentary integration into §4. The integration is limited to §4 and preserves the remaining Draft 0.3 content.

Changes in §4:
1. **Source-derived boundary:** retains the requirements to inspect all processes in the visible `/proc` and compare target UID against RUID/EUID/SUID, while explicitly preserving the limits on host-wide visibility, namespace inventory, snapshot method and race semantics.
2. **Candidate versus attribution:** states that a match on any of RUID/EUID/SUID creates a Process finding candidate only; it does not establish final attribution, residual status or downstream action. E2-D10 remains the separate attribution workstream.
3. **Enumeration and evidence:** requires accounting for visible and unreadable entries, process identity and UID tuple, observation window, declared scope and actual coverage, without selecting an OS interface, command, API, privilege or Lab-specific method.
4. **Race and temporal boundary:** preserves process exit, PID reuse and credential-change uncertainty; repeated scans are not treated as proof of an atomic snapshot; a process that appears and exits entirely between observations and is never visible to the accepted method is outside the claimed detection guarantee.
5. **Completeness and visibility:** `COMPLETE` is bounded by the accepted procfs/PID view, method and observation semantics. Unreadable entries, restricted views, missing namespace visibility, interruption and unresolved races are not treated as evidence of absence and cannot support CLEAN where they could hide a target-UID process in mandatory scope.
6. **Per-class outcomes:** references the existing proposed §7.2 vocabulary without creating new overall outcomes or deciding aggregation/precedence. `COMPLETE_WITH_FINDING` is not automatically `RESIDUAL_FOUND`.
7. **Authority boundary:** confirms E2-D04 remains read-only and adds no lifecycle, ledger, cleanup, termination, recovery, Lab, DB or runtime authority.

No change was made to §§1–3 or §§5–15. No E2-D04 OPEN dependency was closed. E2-D05, E2-D06, E2-D08, E2-D10, HD-E2-01…08, G0-VAL-E2 and G0 statuses remain unchanged; D6.6b remains NOT APPROVED. The text is user-confirmed for documentary integration only and is not approval of the technical contract or operational policy.

No Lab/DB/runtime inventory, command, test, code change, operational action, commit or push was performed.

## 17. Draft 0.5 change log — terminology correction of the E2-D04 confirmation wording

Draft 0.5 changes only the wording that described the owner's confirmation of the E2-D04 §4 text: "accepted" / "user-accepted" is replaced by "user-confirmed for documentary integration" in the §4 section status, §4.9 and §16, so that the confirmation cannot be read as technical approval. The title is advanced to Draft 0.5 and this change log is added. No technical requirement, per-class outcome, OPEN dependency, status or authority boundary is changed; §§1–3 and §5–15 are unchanged from Draft 0.4. E2-D04, E2-D05, E2-D06, E2-D08, E2-D10, HD-E2-01…08, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED.

No Lab/DB/runtime inventory, command, test, code change, operational action, commit or push was performed.

## 18. Draft 0.6 change log — E2-D04 finding F-01 (§4.3, item 1)

Draft 0.6 changes one semantic requirement only: §4.3, item 1. The previous wording enumerated entries "in the explicitly declared procfs/PID namespace scope" and did not carry the canonical requirement (E2 G0 Design Specification Draft 0.1, §4.1: the whole visible `/proc`, not only the last principal's cgroup) into the enumeration contract. The new wording requires enumeration of every process entry in the complete `/proc` view that the approved observation context is required to expose; forbids restriction to the last principal's cgroup or any subset of that view; keeps the approved observation context, the mandatory PID namespace/procfs views and the visibility baseline OPEN under E2-D03/E2-D11; and requires a restricted or unavailable view or entry to be recorded as a visibility/coverage limitation under §4.5 that does not redefine or reduce declared scope and cannot support COMPLETE/CLEAN where it prevents checking a required view or entry.

Finding F-01 was assessed by the owner as PARTIALLY CONFIRMED — MODERATE (a documentary gap in carrying the canonical requirement into the enumeration method), not MAJOR. The text of item 1 is the owner-specified wording. The title is advanced to Draft 0.6 and this change log is added. Draft 0.5 is preserved unchanged. No host-wide visibility claim, privilege, OS interface, namespace view or method is introduced. E2-D03, E2-D04, E2-D05, E2-D06, E2-D08, E2-D10, E2-D11, HD-E2-01…08, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED. The E2-D04 §4 text is user-confirmed for documentary integration only; Draft 0.6 has no independent technical review.

No Lab/DB/runtime inventory, command, test, code change, operational action, commit or push was performed.

## 19. Draft 0.7 change log — minimal corrections from the documentary review of Draft 0.6

Draft 0.7 makes two minimal documentary corrections to Draft 0.6, following findings 1 and 2 of the documentary review of Draft 0.6 (PASS WITH MINOR FINDINGS). No other finding is addressed.

1. **§4.7 — OPEN dependencies.** Adds explicit OPEN dependencies for the approved observation context, the mandatory PID namespace/procfs views, and the visibility baseline against which the complete `/proc` view is assessed. E2-D03 and E2-D11 remain OPEN. No namespace, visibility baseline, privilege or implementation method is selected.
2. **§4 and §4.9 — scope of USER-CONFIRMED.** States that "user-confirmed for documentary integration" refers to the base E2-D04 Process contract integrated into §4 (Draft 0.4); that the §4.3 item 1 wording in Draft 0.6 is an owner-specified correction for F-01 and not a separate user-confirmed decision; and that F-01 passed a focused review, which is not full technical approval of E2-D04 or of Draft 0.7.

The title is advanced to Draft 0.7 and this change log is added. Draft 0.6 is preserved unchanged. §§1–3, the remainder of §4, and §§5–18 are unchanged; no result vocabulary, aggregation, privilege, scope, authority or operational policy is changed. E2-D03, E2-D04, E2-D05, E2-D06, E2-D08, E2-D10, E2-D11 and all other E2-Dxx, HD-E2-01…08, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; Draft 0.7 remains WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED and has no independent technical review as a whole.

No Lab/DB/runtime inventory, command, test, code change, operational action, upload, commit or push was performed. Register Draft 0.17 and Master R6.8 are not changed; pointer synchronization is a separate step.

## 20. Draft 0.8 change log — two OPEN dependency additions in §4.7

Draft 0.8 makes two additions to §4.7 (OPEN dependencies for E2-D04), following findings F-1 and F-2 of the documentary review of Draft 0.7 (PASS WITH MINOR FINDINGS):

1. **F-1:** the UID namespace/mapping in which the observed UID tuple (RUID/EUID/SUID) is interpreted and compared with the target UID is added as an explicit OPEN dependency (E2-D03/E2-D11, where applicable).
2. **F-2:** the unit of enumeration and credential evidence — process versus thread/task, including whether thread-level credential differences are relevant to the approved observation model — is added as an explicit OPEN dependency.

Neither issue is technically resolved. No namespace, mapping, conversion rule, enumeration unit, OS-specific method, implementation or policy decision is made, and no assumption is introduced that threads must or must not be independently enumerated.

The title is advanced to Draft 0.8 and this change log is added. Draft 0.7 is preserved unchanged. All other content of Draft 0.7 is unchanged, including §4.2, §4.3, §4.5, the result vocabulary, aggregation and mapping, and all privilege, visibility, lifecycle, ledger, cleanup and production authority boundaries. All E2-Dxx, HD-E2-01…08, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; Draft 0.8 remains WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED and has no independent technical review as a whole.

No Lab/DB/runtime inventory, command, test, code change, operational action, upload, commit or push was performed. The canonical E2 Design Specification, Register, Master and Human Decision Sheet are not changed.

## 21. Draft 0.9 change log — completeness / attribution-certainty gate and status wording

Draft 0.9 makes two minimal documentary corrections to Draft 0.8, following findings F-04 and F-05 of the challenge review of Draft 0.8 (PASS WITH MINOR FINDINGS):

1. **F-04 (MODERATE):** §4.5 now states explicitly that enumeration completeness and attribution certainty are separate, and that where unresolved UID namespace/mapping or process-versus-thread credential semantics could change the target-UID finding set, the Process class must not be classified as `COMPLETE_NO_FINDING` and must not support CLEAN. §4.6 cross-references this gate in the `COMPLETE_NO_FINDING` entry and in the closing paragraph. No new outcome, status, mapping rule, precedence rule or aggregation is introduced; the five per-class outcomes and their meanings are otherwise unchanged.
2. **F-05 (NIT):** the two operative references to Draft 0.7 in the §4 status/boundary paragraph and in §4.9 now refer to Draft 0.8. Historical references and the change-log entries in §§19–20 are unchanged.

UID mapping, namespace, enumeration unit and credential semantics are not decided; they remain OPEN under §4.7 and E2-D03/E2-D11. The title is advanced to Draft 0.9 and this change log is added. Draft 0.8 is preserved unchanged. §§1–3 and §§5–20 are unchanged. All E2-Dxx, HD-E2-01…08, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; Draft 0.9 remains WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED and has no independent technical review as a whole.

No Lab/DB/runtime inventory, command, test, code change, operational action, upload, commit or push was performed. The canonical E2 Design Specification, Register, Master and Human Decision Sheet are not changed.

## 22. Draft 0.10 change log — E2-D04 representational gap, semantic gate and mapping consistency

Draft 0.10 makes a focused documentary correction following the adversarial review of Draft 0.9 and the subsequent architectural adjudication. It does not replace the canonical E2 G0 Design Specification Draft 0.1 and does not approve any design or policy.

1. **F-01 — per-class representational gap.** Adds proposed `SEMANTICS_UNRESOLVED` to the per-class vocabulary for the specific Process state where enumeration completed, no finding candidate is visible, and unresolved outcome-relevant semantics prevent a defensible no-finding classification. The logical record adds `unresolved_dependency_refs`. `completeness_result = COMPLETE` remains independently recorded; the new class outcome does not redefine enumeration as incomplete. This is a proposed logical contract, not an accepted schema or implementation.
2. **F-02 — gate trigger and authority boundary.** Replaces an unassigned counterfactual trigger with a conservative interim fail-closed rule: while a relevant UID mapping or process/thread credential dependency is OPEN and applicability is confirmed or cannot be established from accepted evidence/rules, `COMPLETE_NO_FINDING` and CLEAN are prohibited. An exception requires an explicitly accepted technical rule and scope-specific evidence demonstrating invariance. The observer cannot self-certify semantic harmlessness. This document does not appoint a reviewer or assign formal technical acceptance authority; those cross-cutting roles remain OPEN.
3. **F-03 — §8 mapping clarity.** Revises the table's left column to distinguish per-class outcomes from candidate-level target attribution. `ATTRIBUTION_UNCERTAIN` is associated with an existing candidate represented by `COMPLETE_WITH_FINDING` plus separate unresolved attribution evidence. `SEMANTICS_UNRESOLVED` receives no direct overall-result mapping in this proposal; CLEAN is prohibited and overall aggregation/precedence remains OPEN.
4. **F-04 — traceability.** Updates the current header references to the available pointer-sync candidates and corrects operative Draft 0.8 references in §4/§4.9 to the correct predecessor/current lineage. Historical change-log references remain unchanged.
5. **Scope and authority preservation.** No overall E2 result is added; no precedence or aggregation is set; no UID mapping, namespace, process/thread semantics, method, privilege, evidence persistence, downstream owner, or policy is accepted. E2 remains read-only. E2-D04…D06 and D08 remain OPEN; HD-E2-01…08 and all cross-cutting items remain OPEN; G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED.

Draft 0.9 is preserved unchanged. Sections outside the targeted record contract, E2-D04 gate/outcomes/dependencies, §7.2–§7.3, §8, §10–§12, current status wording and document pointers are retained from the extracted Draft 0.9 source. The historical change log §§14–21 is preserved; its statements describe the historical versions and reviews, not approval of Draft 0.10.

**Review status:** Draft 0.10 is a WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED. This revision has not yet received independent review. The architectural adjudication and this revision are not independent reviewer sign-off or human acceptance.

No Lab/DB/runtime inventory, command, test, code change, operational action, permission change, upload to Project/Lab, commit or push was performed. No execution authority is granted.

## 23. Draft 0.11 change log — ADV-02 evidence wording and co-occurring conditions

Draft 0.11 makes a narrow documentary correction following Gemini's independent adversarial audit of Draft 0.10 (PASS WITH FINDINGS, 2026-12-13).

1. **ADV-02 (MINOR) — §4.5 evidence wording.** Replaces wording that could be read as requiring a counterfactual assessment of whether an OPEN dependency would change the finding set. The evidence minimum now asks for an evidence-based explanation of why applicability to the declared scope cannot be excluded using an already accepted rule/evidence. It explicitly preserves the prior rule that the observer is not required to prove a counterfactual change.
2. **ADV-02 (MINOR) — §4.6.1 scenario boundary.** Clarifies that the six-row matrix is scoped to the Process semantic gate, not an exhaustive listing of all per-class outcomes; `NOT_OBSERVABLE` and `RACE_UNRESOLVED` remain governed by §4.6. It also states that when multiple non-clean conditions co-occur, independent evidence dimensions are preserved and no per-class precedence/tie-break is introduced; derivation of a single `class_result` remains OPEN under §3 and the separate aggregation/design review.
3. **ADV-01 (MODERATE) — accepted as OPEN / deferred, no scope expansion.** The finding concerns E2-D05 subtype ownership/attribution contracts, which remain explicitly OPEN under §§5.2–5.6. Draft 0.10 already states that `SEMANTICS_UNRESOLVED` use outside Process is not implied and requires a separate class/subtype contract. This revision does not silently extend the Process-specific outcome or decide E2-D05 semantics. Before any E2-D05 subtype can be classified `COMPLETE_NO_FINDING`, its subtype-specific target-relation/attribution criteria and the no-false-CLEAN rule must be addressed in the E2-D05 contract. This is a deferred design requirement, not a claim that the current E2-D05 contract is complete.
4. **ADV-03 (MINOR) — pointer synchronization remains separate.** Register Draft 0.18 and Master R6.9 are not edited by this revision. Their pointers to Draft 0.9 remain a pending documentary synchronization item; no status or authority is changed.

Draft 0.10 is preserved unchanged. This revision does not approve E2-D04/E2-D05, any E2 design, G0-VAL-E2, G0 or D6.6b. All relevant OPEN / NOT APPROVED statuses remain unchanged. No implementation, Lab/DB/runtime inventory, test, permission change, operational action, Project upload, commit or push was performed.


## 24. Draft 0.12 change log — documentary pointer and next-step synchronization

Draft 0.12 makes only documentary navigation updates following the owner documentary review of the Draft 0.11 / Register 0.19 / Sheet 0.4 / Master R7.0 candidate set. The header's current related-document pointers now identify Register Draft 0.20, Human Decision Sheet Draft 0.5 and Master R7.1. §12 no longer requests the already-completed Draft 0.10 adversarial review; it records the bounded reviews as completed and identifies owner documentary review of the synchronized four-document candidate set as the next step. Historical change-log entries, including the references to Draft 0.10/0.11 and earlier Register/Master versions, are retained unchanged.

No technical semantics, class outcomes, evidence requirements, dependency, reviewer authority, human decision, status, scope or execution permission is changed. E2-D04 and E2-D05 remain OPEN; all E2-Dxx and HD-E2-01…08 remain OPEN; G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED. This document remains WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED. No Lab/DB/runtime inventory, implementation, test, permission change, operational action, commit or push was performed.
