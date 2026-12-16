# Phase 1C-0 — D6.6b.e Trigger / Authority Matrix (DRAFT 0.3)

**Статус:** WORKING DESIGN DRAFT — NOT APPROVED.  
**G0:** OPEN. **D6.6b:** NOT APPROVED.  
**Тип:** документална матрица за review; не е operational policy, runbook или implementation specification.  
**Обхват:** D6.6b.e — trigger classification, DENY, UID quarantine, unit stop, `pool_unsafe`, attribution, authority boundaries и evidence preservation.

## 1. Цел

Този документ превръща trigger категориите от `PHASE_1C_0_D6_6b_E_STOP_QUARANTINE_POOL_UNSAFE_EVIDENCE_LIFECYCLE_DRAFT_04.md` в отделна матрица, която може да бъде прегледана ред по ред.

Матрицата трябва да отговори отделно на следните въпроси:

1. Какво точно е наблюдавано и кой компонент го е установил?
2. Какво следва веднага за конкретната заявка/достъп?
3. Какъв е допустимият UID lifecycle резултат?
4. Има ли основание за stop на unit?
5. Има ли изрично основание за pool-wide `pool_unsafe`?
6. Кой има право да вземе/изпълни решението?
7. Какво evidence трябва да се запази?
8. Какво остава OPEN и какво доказателство е необходимо?

Нито едно историческо design предложение не става оперативно разрешение само защото е включено в матрицата.

## 2. Нормативни граници

### 2.1 Human-supported direction и по-късно ограничение

- Историческият R16 review подкрепя посоката при thread-level verification failure: заявката да получи DENY, целият unit да бъде спрян, UID да бъде поставен в `QUARANTINED`, а output catalog/evidence да бъде запазен.
- По-късното G0-1 решение изрично ограничава тълкуването: автоматично спиране на работещи експерименти не се приема без точни правила и независим преглед.
- Следователно R16 е подкрепена проектна посока, но не е завършена trigger matrix, stop authority или разрешение за автоматично спиране.
- R16 предложенията за `pool_unsafe` при повторение над праг или невъзможна attribution са предложения. Няма приети K/W стойности, counting window, threshold или reset contract.
- R15 Q-протоколът за спиране на вече работещите invocations при `pool_unsafe` се третира тук като историческо design предложение, а не като текущо разрешение за автоматично termination.

### 2.2 Непроменяеми разграничения

| Събитие / състояние | Не означава |
|---|---|
| Detection / finding | Автоматично разрешение за stop или pool-wide escalation |
| `DENY` за заявка | Че unit е спрян или holder е прекратен |
| Stop requested / acknowledged | Holder termination proof |
| Unit stopped | Че всички writers са приключили |
| UID `QUARANTINED` | `pool_unsafe` или ledger close |
| `pool_unsafe` | Ledger close, claim release или holder termination |
| `CLOSE_INDETERMINATE` / `QUIESCE_INCOMPLETE` | Потвърден ledger state |
| E2 `CLEAN_WITHIN_DECLARED_SCOPE` | BL-1/BL-2 recovery proof |
| Evidence preserved | Успешен stop/recovery |

Access Ledger остава единственият source of truth за exclusivity. D6E не създава втори ledger и няма самостоятелна ledger write/close власт.

## 3. Термини за authority

Тези нива са аналитични категории за преглед, а не вече разпределени права.

| Ниво | Действие | Текущо положение |
|---|---|---|
| A0 — Observe / report | Запис на finding, source, timestamp, attribution и видимост | Може да бъде дефинирано от съответния read-only observer; конкретните owners са за потвърждение |
| A1 — Request DENY | Отказ на конкретна заявка/READ според broker contract | Broker contract-ът определя решението; D6E не създава самостоятелен data-access път |
| A2 — UID unavailable / `QUARANTINED` | UID не може да бъде reissued | Защитната посока е подкрепена; точният state owner и преходи изискват приемане |
| A3 — Unit stop / freeze / termination | Спиране на работещ experiment unit | Не е разрешено автоматично без точни правила и независим преглед; termination proof е отделен |
| A4 — `pool_unsafe` | Pool-wide fail-closed блокировка | R16 escalation основанията са предложения; trigger, latch owner, scope и reset OPEN |
| A5 — Ledger operation | `close`, `close(aborted)`, claim release или exposure write | D6E няма право; R17 `close(aborted)` е proposal, не authorization |
| A6 — Recovery / reset / cleanup | `recover_uncertain`, unquarantine, pool reset, residual cleanup | Изисква отделен одобрен lifecycle и proof; не се извежда от timeout или stop acknowledgement |

Не се присвоява A3/A4/A5 право на supervisor, broker, launcher или pool manager само поради техническата им роля. Конкретният authority owner и независимият reviewer остават OPEN.

## 4. Trigger / authority matrix

**Статуси в таблицата:**
- **SUPPORTED DIRECTION** — подкрепена проектна посока, но не активна оперативна политика.
- **HISTORICAL PROPOSAL** — историческо предложение, което изисква изрично приемане.
- **FAIL-CLOSED CONSTRAINT** — защитно ограничение, което не разрешава по-широка операция.
- **OPEN** — липсва приет trigger, scope, authority или transition.

| ID | Наблюдаван trigger | Източник / доказателствено значение | Незабавен достъп / заявка | UID / unit реакция | `pool_unsafe` | Authority и статус |
|---|---|---|---|---|---|---|
| D6E-T01 | Thread-level verification failure | R16 описва failure на thread-level проверката | R16 посочва DENY за засегнатата заявка | Whole-unit stop + UID `QUARANTINED` + output catalog preservation са подкрепената посока; не се изпълняват автоматично преди точни правила и независим review | Не следва само от единичния thread failure; повторение над праг е отделен исторически proposal | DENY — според broker contract; stop authority, точен trigger scope, stop mechanism и reviewer OPEN |
| D6E-T02 | Stop failure / stop не може да бъде потвърден | Stop request/ACK не доказва termination | Не се превръща в ALLOW; приложимият broker contract продължава да решава заявките | UID остава unavailable според BL lifecycle; следва BL-1/BL-2 recovery classification; без автоматично FREE | Няма прието автоматично mapping към `pool_unsafe` | Fail-closed constraint; retry/deadline/escalation и owner OPEN |
| D6E-T03 | E2 `RESIDUAL_FOUND` | E2 открива остатъчен обект в декларираната surface | E2 не предоставя достъп и не прави cleanup | UID → `QUARANTINED`; без cleanup и reissue | Не се заключва автоматично само заради residual finding | UID quarantine direction; точна attribution и unquarantine proof OPEN |
| D6E-T04 | E2 `INCOMPLETE`, `ERROR` или `TIMEOUT` | E2 не е доказал clean резултат в целия деклариран обхват | Fail-closed; липсата на доказателство не се третира като clean | UID остава unavailable; без FREE/reissue | Pool-wide escalation не е дефинирана само от E2 failure | Fail-closed constraint; timeout budget, повторна проверка и escalation OPEN |
| D6E-T05 | Attribution classification: attributed / partially attributed / unattributed / conflicting; отделно R16 impossible-attribution proposal и E2 `ATTRIBUTION_UNCERTAIN` | D6E §7 дефинира четири finding класа: attributed, partially attributed, unattributed и conflicting. R16 „impossible attribution“ е отделен исторически escalation термин; E2 `ATTRIBUTION_UNCERTAIN` е отделен резултат от E2 проверката. | Нито един неясен/непълен клас не се третира като clean или като основание за стесняване на scope без доказателство. При надеждно attributed finding не се задава отделна реакция само от класа attribution; следва приложимият приет trigger и доказателственият му scope. | Finding и границите на видимостта се запазват. При partial/unattributed/conflicting или E2 uncertain UID не се освобождава, докато принадлежността/липсата на остатък не може безопасно да бъде установена по одобрен lifecycle. | R16 „impossible attribution“ → `pool_unsafe` остава историческо предложение. Няма прието mapping към D6E `unattributed finding` или E2 `ATTRIBUTION_UNCERTAIN`; partial/conflicting също нямат приети pool последствия. | Pool escalation OPEN; дефиниции, доказателствен праг и отделни mappings изискват review/acceptance |
| D6E-T06 | Repeated failures above threshold | R16 предлага escalation при повторение над праг | Не се създава допълнителен достъп; broker contract остава авторитетен | Quarantine scope и stop последствията не се извеждат без приет праг и scope | `pool_unsafe` е историческо предложение; K/W, window, counter scope, inclusivity и reset не са определени | HISTORICAL PROPOSAL; стойности и authority OPEN |
| D6E-T07 | Uncertain holder / L-STALL / `CLOSE_INDETERMINATE` / `QUIESCE_INCOMPLETE` | R23/R24-B разграничават bounded reporting от доказателство за close; сигналите за stall не доказват смърт на holder | Broker fail-closed: DENY; без read без L и без cache според design contract | UID не се връща във FREE; BL-1/BL-2 recovery; INV-L4 забранява lock stealing/replacement или termination с цел освобождаване на L | Няма автоматично pool-wide mapping без приет trigger | DENY/reporting design; BC не се обещава; принудително termination/recovery е отделно operator решение и остава OPEN |
| D6E-T08 | Ledger / pool state inconsistency | Несъответствие между авторитетните lifecycle състояния | Засегнатите операции се fail-close; няма самостоятелен repair | Без автоматично FREE, reconciliation write или claim release | Точният mapping към `pool_unsafe` трябва да следва авторитетния ledger/pool contract; D6E не го измисля | Ledger owner остава единствен authority; reconciliation и recovery procedure OPEN |
| D6E-T09 | Evidence persistence / output catalog failure | Не може да се потвърди запазване на задължителните outputs/evidence | Операцията не се отчита като нормално приключила | Наличните evidence се запазват; без cleanup или презаписване на първоначалния failure | Pool-wide последствие не е определено | Fail-closed/evidence preservation direction; required catalog, alternate persistence, retry и scope OPEN |

### 4.1 Изрични правила срещу автоматична ескалация

1. Единичен `RESIDUAL_FOUND` не означава `pool_unsafe`.
2. D6E `unattributed finding`, R16 „impossible attribution“ и E2 `ATTRIBUTION_UNCERTAIN` са различни категории/термини; mapping между тях не е приет. Partial и conflicting attribution също остават отделни класове.
3. Stop timeout/ACK не доказва holder termination и сам по себе си не разрешава `pool_unsafe`, `close` или FREE.
4. `CLOSE_INDETERMINATE` / `QUIESCE_INCOMPLETE` не са ledger state и не разрешават close/recovery.
5. Thread-level failure има подкрепена посока за whole-unit stop, но автоматичното изпълнение остава блокирано до точни правила и независим review.
6. R16 repeat threshold и impossible attribution остават предложения до отделно човешко приемане.
7. Няма автоматично разширяване от per-request към per-unit, per-UID или pool-wide без изричен trigger и scope.
8. Няма автоматично стесняване до един UID, когато attribution доказателствата не оправдават това.

## 5. State transition / authority guard matrix

| От | Към | Условие, което трябва да бъде доказано | Забранен inference |
|---|---|---|---|
| Finding observed | Classified finding | Source, timestamp, attribution и visibility ограничения са записани | Finding ≠ автоматичен stop |
| Request pending | DENY | Решение по broker/access contract | DENY ≠ unit stopped |
| UID active | `QUARANTINED` | Приет trigger и определен lifecycle owner | Stop ACK ≠ quarantine clearance |
| Stop requested | Unit stopped | Отделен надежден unit-state резултат | Stop request/ACK ≠ holder termination |
| Unit stopped | Holder termination proven | BL-1/BL-2 proof contract; старият holder вече не може да пише | Unit stopped ≠ no writer |
| UID `QUARANTINED` | FREE | Одобрен recovery lifecycle + доказателство + ledger/pool consistency | E2 clean/timeout ≠ FREE |
| Pool normal | `pool_unsafe` | Изрично приет pool-wide trigger и latch transition | Локален finding ≠ pool-wide |
| `pool_unsafe` | Normal/ready | Изрично приет reset authority, proof и evidence retention | Timeout/restart ≠ reset |
| Ledger RUNNING | CLOSED_ABORTED | Само ако отделният ledger authorization contract бъде приет и изпълнен от упълномощения компонент | D6E не разрешава `close(aborted)` |
| Evidence retained | Cleanup permitted | Отделен човешки lifecycle/evidence review | Quarantine ≠ cleanup permission |

## 6. Независим преглед и човешки решения

Преди D6E да стане G0-одобрена политика, трябва да бъдат определени и приети:

- точният trigger catalog и изчерпателните source условия;
- trigger severity и scope: request / worker / unit / UID / pool;
- кои действия са само DENY/report, кои са quarantine и кои биха спрели работещ unit;
- точният authority owner за A2/A3/A4, без да се делегира implicit право;
- независимият reviewer за stop policy и как се доказва, че review е извършен;
- failure outcome, ако stop mechanism не успее или резултатът е неизвестен;
- условията, при които е допустима pool-wide блокировка;
- reset/unquarantine owner и задължителният proof;
- evidence catalog и retention/integrity contract.

**Не се приема** автоматично спиране на работещи експерименти преди точните правила и независимия преглед. Това ограничение има предимство пред по-ранно общо одобрение на архитектурната посока.

## 7. Параметри, които остават OPEN

Не се попълват по предположение:

| Параметър | Текущ статус |
|---|---|
| K / W | OPEN — значенията и стойностите не са установени като приети |
| Counting window | OPEN |
| Counter scope / source | OPEN |
| Threshold inclusivity (`>` срещу `>=`) | OPEN |
| Quarantine threshold | OPEN |
| Stop retry count / retry policy | OPEN |
| Stop deadline / timeout | OPEN |
| Stop terminal outcomes | OPEN |
| Attribution evidence threshold | OPEN |
| D6E attributed / partially attributed / unattributed / conflicting class definitions and consequences | OPEN |
| R16 „impossible attribution“ → D6E finding-class mapping | OPEN |
| E2 `ATTRIBUTION_UNCERTAIN` → D6E finding-class mapping | OPEN |
| Pool-wide escalation scope | OPEN |
| `pool_unsafe` latch owner / persistence / reset | OPEN |
| Unit stop/freeze/termination authority | OPEN |
| Independent reviewer identity/role | OPEN |
| Unquarantine / recovery proof | OPEN |

## 8. Предложени acceptance criteria за G0

Всички критерии са **PROPOSED / NOT APPROVED**.

| ID | Критерий | G0 |
|---|---|---|
| D6E-MX-AC01 | Всеки trigger има source, наблюдаем condition, classifier и evidence contract | Да |
| D6E-MX-AC02 | За всеки trigger е определен scope: request, worker, unit, UID или pool | Да |
| D6E-MX-AC03 | DENY, quarantine, stop, termination proof и `pool_unsafe` са отделни действия/състояния | Да |
| D6E-MX-AC04 | Автоматичният stop на работещ unit е забранен, докато точните правила и независимият review не бъдат приети | Да |
| D6E-MX-AC05 | K/W, threshold, window, counter scope, quarantine threshold и reset са изрични или изрично изключени с прието основание | Да |
| D6E-MX-AC06 | Impossible / partial / conflicting / E2 uncertain attribution имат отделни дефиниции и последствия | Да |
| D6E-MX-AC07 | R16 pool escalation предложенията не се третират като приета политика без human acceptance | Да |
| D6E-MX-AC08 | Authority owner е изрично зададен за DENY, quarantine, stop, pool latch, ledger и recovery | Да |
| D6E-MX-AC09 | Неуспешен/неизвестен stop не се представя като termination proof и не освобождава UID | Да |
| D6E-MX-AC10 | `pool_unsafe` reset и unquarantine изискват отделен proof, authority и evidence retention | Да |
| D6E-MX-AC11 | D6E не пише в Access Ledger и не извършва `close`, exposure append или data delivery | Да |
| D6E-MX-AC12 | Evidence preservation е задължително; cleanup е отделна човешка операция | Да |

## 9. Отворени въпроси за следващия review

1. Кои точно R16 trigger формулировки трябва да останат в D6E matrix, и кои са собственост на upstream journal/pool-integrity contract?
2. Как R16 „impossible attribution“ се съпоставя с D6E `unattributed finding`, без да се слива с E2 `ATTRIBUTION_UNCERTAIN` или с partial/conflicting finding?
3. Кой е авторитетният owner на UID quarantine transition и къде се записва transition evidence, без да се създава втори source of truth?
4. Има ли основание за pool-wide escalation при stop failure, E2 incomplete или evidence persistence failure, или те остават per-UID fail-closed до отделно решение?
5. Какъв е точният relationship между quarantine threshold и R16 repeat-above-threshold proposal?
6. Как се дефинира независимият review преди всяко разрешено автоматично спиране?
7. Кой има право да reset-не `pool_unsafe`, да unquarantine UID и да разреши cleanup, и какъв proof е задължителен?

Тези въпроси не се решават в тази версия.

## 10. Източници и проследимост

### Project documents

- `PHASE_1C_0_D6_6b_E_STOP_QUARANTINE_POOL_UNSAFE_EVIDENCE_LIFECYCLE_DRAFT_04.md` — актуалната D6E.e рамка и trigger IDs T01–T09.
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_01.md` — G0-D6E decision/criteria row.
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_SURFACE_SPEC_DRAFT_01.md` — E2 read-only surface и E2 резултати.
- `PHASE_1C_0_E2_BL_RECOVERY_D6E_ALIGNMENT_DRAFT_01.md` — E2 / BL / D6E граници.
- `PHASE_1C_0_BL1_BL2_RECOVERY_DECISION_TREE_DRAFT_01.md` — recovery и holder proof ограничения.
- `PHASE_1C_0_D6_6b_G0_CLOSURE_REVIEW_MATRIX_M2(2).md` и синхронизираният G0-3 — G0 classification.

### Historical review trail

- `New Text Document.md`, около редове 11260–11369: R15 Q-protocol proposal и неговите ограничения; третира се като historical design proposal.
- `New Text Document.md`, около редове 11540–11594: R16 review — thread-level DENY/whole-unit-stop/quarantine/evidence direction и останалите OPEN параметри.
- `New Text Document.md`, около редове 12930–12969: R23 BA/BC, L-STALL и fail-closed поведение.
- `New Text Document.md`, около редове 15145–15189: G0-1 по-късното ограничение за автоматично спиране без точни правила и независим преглед.

Историческият transcript е доказателство за предишни формулировки и човешки позиции, не за текущо runtime състояние.

## 11. Извън обхвата и забрани

Този документ не разрешава:

- Claude execution или sandbox implementation;
- команди, тестове или операции в Lab;
- DB/ledger промени, `close` или `close(aborted)`;
- `recover_uncertain`;
- process termination, SIGTERM/SIGKILL, freeze или host restart;
- systemd, root, UID, permissions, ACL, mount или kernel промени;
- cleanup/deletion на residual objects или evidence;
- T31–T36, E2/E3(b), AW-4 или H3 fault injection;
- Production операции;
- commit/push;
- Phase 1C-1.

## 12. Статус и следваща стъпка

**Статус след Draft 0.3:**
- D6E trigger/authority matrix — DOCUMENTED FOR REVIEW, NOT APPROVED.
- G0 — OPEN.
- D6.6b — NOT APPROVED.
- K/W, thresholds, attribution mapping, authority owners, stop mechanism, reset и recovery — OPEN.
- Няма разрешение за implementation или runtime execution.

**Следваща документална стъпка:** независим ред-по-ред review на матрицата спрямо D6E Draft 0.4, G0 Register, E2 Surface, BL-1/BL-2 и историческия R16/G0-1 trail. След review се актуализира G0 Register; човешкото приемане остава отделна стъпка.

## Change / evidence log

- Draft 0.1 създава отделна trigger/authority матрица от вече съществуващите D6E-T01–T09.
- Draft 0.2 коригира T05: отделя D6E finding classes, R16 impossible-attribution proposal и E2 `ATTRIBUTION_UNCERTAIN`; не приема mapping между тях.
- Draft 0.3 уточнява, че самият attribution class не създава отделна реакция; тя следва приетия trigger и неговия доказателствен scope.
- Разделени са DENY, UID quarantine, unit stop, holder termination proof, `pool_unsafe`, ledger и recovery/reset authority.
- R16 thread-level stop е описан като подкрепена посока, ограничена от по-късното G0-1 решение.
- R16 repeat/impossible-attribution escalation е оставено като proposal; не са измислени K/W или прагове.
- R15 Q-protocol е маркиран като историческо design proposal, не като активно разрешение.
- D6E `unattributed`, R16 „impossible attribution“ и E2 `ATTRIBUTION_UNCERTAIN` са разделени; mappings остават OPEN.
- Не са изпълнявани команди, тестове, DB/Lab/runtime операции или промени.
- Не е дадено G0 approval или разрешение за техническа работа.
