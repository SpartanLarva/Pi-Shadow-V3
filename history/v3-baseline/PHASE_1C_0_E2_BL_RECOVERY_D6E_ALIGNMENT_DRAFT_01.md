# Phase 1C-0 — E2 / BL-1-BL-2 / D6.6b.e Alignment Note (DRAFT 0.1)

**Статус:** WORKING ALIGNMENT NOTE — NOT APPROVED.  
**G0:** OPEN. **D6.6b:** NOT APPROVED.  
**Свързани документи:**
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_SURFACE_SPEC_DRAFT_01.md`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_01.md`
- `PHASE_1C_0_D6_6b_G0_CLOSURE_ASSESSMENT_A2.md`
- синхронизираните M2 и G0-3 документи.

**Предназначение:** да фиксира интерфейсите и нерешените зависимости между E2, BL-1/BL-2 recovery и D6.6b.e. Това е документален анализ, не нова архитектура и не разрешение за имплементация.

---

## 1. Основно разграничение на отговорностите

| Механизъм | Отговорност | Какво НЕ трябва да прави |
|---|---|---|
| VERIFY-AT-LEASE E2 | Read-only откриване и класификация на остатъчни обекти в одобрената повърхност при UID lease | Не почиства обекти; не прекратява процеси; не освобождава UID самостоятелно; не замества pool lifecycle или ledger authority |
| BL-1/BL-2 recovery | Определя кога и при какви доказателства uncertain/D-state holder може да бъде възстановен, прекратен или обезсилен | Не приема, че `recover_uncertain` е безопасно, ако изисква lock, който старият holder още държи; не освобождава UID без доказателство, че старият writer вече не може да пише |
| D6.6b.e | Определя auto-stop, quarantine, `pool_unsafe`, прагове, attribution failure и evidence preservation | Не превръща неуспешен stop или неясна attribution в успешно приключване; не изтрива evidence; не приема непроверен `ledger close` като безопасен |

**Инвариант за съгласуване:** E2 може да произведе сигнал/резултат за остатъчно състояние; lifecycle и recovery решенията остават в съответните им слоеве. Нито E2, нито D6.6b.e създават паралелен source of truth за exclusivity. Ledger-ът остава единственият авторитет за изключителност според G0-3.

## 2. Състояния, които не трябва да се смесват

Текущите документи използват няколко близки, но различни понятия. За целите на review те трябва да останат отделни:

| Понятие | Отнася се до | Значение в този alignment |
|---|---|---|
| UID `QUARANTINED` | UID pool / повторно предоставяне на UID | UID не се връща във `FREE` и не се преиздава, докато не е изпълнен одобреният recovery lifecycle |
| `pool_unsafe` | Състояние на пула | По-широка fail-closed блокировка; точните тригери и reset/recovery правила остават G0-D6E въпрос |
| Experiment/unit stopped | Конкретен експеримент или systemd unit | Не доказва само по себе си, че всички процеси/holders са приключили или че UID може да бъде освободен |
| Ledger `close` | Access Ledger / claim lifecycle | Операция с отделен authorization и state contract; допустимостта при неубиваем unit е OPEN / NOT VERIFIED |
| `recover_uncertain` | Операторско възстановяване на uncertain claim/holder | Не може да се изпълни чрез предположение за налична ключалка или завършил стар writer |

Наличието на едно от тези състояния не трябва автоматично да се интерпретира като доказателство за друго.

## 3. Съгласуван резултат от E2 към lifecycle

Следната таблица е предложен интерфейсен договор за review, основан на G0-3. Тя не определя имплементация.

| E2 резултат | Минимално безопасно следствие | Връзка с BL-1/BL-2 | Връзка с D6.6b.e |
|---|---|---|---|
| `CLEAN_WITHIN_DECLARED_SCOPE` | E2 не е открил остатък в декларирания и успешно проверен обхват. Това не е доказателство за всички останали lifecycle условия. | Не доказва, че uncertain/D-state holder е прекратен или че стар writer не може да пише. | Не отменя auto-stop/pool safety условията, ако те са задействани по друга причина. |
| `RESIDUAL_FOUND` | UID остава `QUARANTINED`; не се връща във `FREE`; няма автоматично почистване. | Recovery протоколът трябва да определи човешката/операторската последователност и доказателството за невъзможност старият holder да пише. | Finding/attribution трябва да се запазят като evidence; правилата за натрупване към `pool_unsafe` са отделно OPEN. |
| `INCOMPLETE` / `ERROR` / `TIMEOUT` | Fail-closed: UID не се предоставя и не се връща във `FREE`. | Неуспешна проверка не доказва, че старият holder е изчезнал. | Трябва да има определено поведение при невъзможна attribution/непълна проверка; точните D6E правила остават OPEN. |
| `ATTRIBUTION_UNCERTAIN` | Предложено fail-closed поведение; не се освобождава UID въз основа на неясна attribution. | Recovery изисква отделен критерий за доказване, не предположение. | D6E трябва да дефинира дали и кога attribution failure задейства `pool_unsafe`; прагът/правилото още не са приети. |

**Ключово:** `CLEAN_WITHIN_DECLARED_SCOPE` не е recovery proof. E2 е само една входна проверка; то не замества доказването, че старият holder вече не може да пише.

## 4. BL-1/BL-2 — recovery граница

Източниците определят следните нерешени случаи:

1. Кога операторското `recover_uncertain` е възможно.
2. Кога е необходимо реално прекратяване на процеса.
3. Кога остава само рестарт на хоста.
4. Какви са V2 последствията от host restart.
5. Как се доказва, че старият holder вече не може да пише.
6. Как се процедира при holder в D-state, когато операторската операция изисква същата L/ключалка.

От това следва минимално изискване за recovery decision tree:

- **Не е доказано, че holder е приключил:** UID остава недостъпен за повторно предоставяне.
- **`recover_uncertain` изисква lock, който може да е задържан от стария holder:** операцията не се представя като достъпно recovery действие, докато не е дефиниран безопасен път за този случай.
- **Реално прекратяване е необходимо:** трябва да има конкретна предпоставка, действие, stop condition и доказателство за край на стария writer.
- **Нужно е host restart:** преди него трябва да е описан V2 impact и да е изяснено кой има право да го разреши; този документ не дава такова разрешение.
- **Не може да се докаже, че старият holder не може да пише:** UID не се връща във `FREE`.

Това е рамка за завършване на recovery документа, не финален протокол. Конкретните критерии за доказване, D-state/kernel измерванията и V2 последствията остават OPEN. Runtime измерванията са по-късна работа и изискват отделно разрешение.

## 5. D6.6b.e — граници, които E2 не решава

В историческите R16/R17 материали има предложения за:
- dead-man state и operator ACK след non-orderly termination;
- P-EFF проверки преди launch/resume;
- stop на unit при thread-level failure;
- `QUARANTINED` за засегнат UID;
- `pool_unsafe` при повторение над праг или невъзможна attribution;
- запазване на output каталог/evidence;
- ограничено `close(aborted)` за неубиваем unit.

Това са предложения/дизайнерски посоки от историческите документи, не автоматично приети текущи решения. Съгласно A2/M2 D6.6b.e остава OPEN.

### 5.1 K/W и quarantine threshold

Не са приети:
- стойностите на K и W;
- прагът на `QUARANTINED`;
- точната семантика при достигане на прага;
- точните условия за `pool_unsafe`;
- reset/recovery и човешкият owner на тези състояния.

E2 не трябва да въвежда свои K/W прагове или самостоятелна pool policy. Неговият резултат трябва да бъде потребен от одобрения D6E/lifecycle договор.

### 5.2 Attribution failure

D6E трябва да дефинира точните последствия, когато:
- E2 открие обект, но не може да го припише надеждно;
- D6E не може да припише thread-level failure;
- наблюдаваното състояние не позволява да се установи дали обектът принадлежи на target UID.

До приемане на това правило attribution uncertainty не трябва да се превръща мълчаливо в clean или в разрешение за повторно предоставяне. Предложението в E2 е fail-closed, но общата D6E политика и тригерите за `pool_unsafe` остават за review.

### 5.3 Ledger `close` — изрично нерешен конфликт

Историческите материали съдържат различни формулировки:
- Q8: Q не пише в Access Ledger; достъпът се прекратява чрез pidfd, lease expiry и смърт на процеса; launcher-ът не записва close.
- По-късно R16/R17 предложение: единствено изключение е `close(aborted)` за неубиваем unit, при отделен договор; предложеното основание е преход `RUNNING → CLOSED_ABORTED`, без освобождаване на claims и без resume при `pool_unsafe`.

Същите материали отбелязват, че правото на launcher-а за close е `PROPOSED`, OS границата е `NOT VERIFIED`, а допустимостта на ledger close от текущото claim състояние е `NOT VERIFIED`.

Следователно този alignment **не избира** между двете политики и не приема изключението. Преди G0-D6E approval трябва да има един непротиворечив договор, който изрично определя:
1. дали close е забранен или е тясно изключение;
2. кой principal има право да го извърши;
3. допустимите ledger/claim състояния и точния `launch_id`/target;
4. защо операцията не може да създаде ALLOW или да освободи claim;
5. поведението при `pool_unsafe`, неубиваем unit и остарял/кеширан ledger state;
6. доказателството и тестовете, които ще се изискват по-късно.

Докато това не бъде решено, E2 и recovery не трябва да приемат ledger close като част от автоматичното си поведение.

### 5.4 Evidence preservation

Минималният общ принцип, подкрепен от G0-3 и регистъра:
- E2 е read-only;
- residual finding води до quarantine, не до автоматично cleanup;
- stop/quarantine не трябва да изтрива evidence или lineage;
- операторското почистване е отделно човешко действие;
- точният каталог, ledger close и lifecycle на evidence трябва да бъдат дефинирани в D6E, без E2 да създава втори authority.

## 6. Предложени acceptance criteria за съгласуване

Това са draft критерии, не приети решения:

| ID | Предложен критерий | Собственик на окончателния дизайн/решение |
|---|---|---|
| ALIGN-01 | E2 резултатът никога самостоятелно не освобождава UID и не замества pool/ledger lifecycle. | E2 + pool lifecycle |
| ALIGN-02 | Residual, incomplete, error, timeout и attribution-uncertain резултатите не се третират като clean; UID остава fail-closed според одобрения lifecycle. | E2 + D6E |
| ALIGN-03 | `CLEAN_WITHIN_DECLARED_SCOPE` не се използва като доказателство, че стар D-state/uncertain holder е прекратен. | E2 + BL-1/BL-2 |
| ALIGN-04 | Нито `recover_uncertain`, нито host restart се представят като универсален recovery път; всеки отказен клас има предпоставки, действие, stop condition и proof requirement. | BL-1/BL-2 |
| ALIGN-05 | UID не се връща във `FREE`, докато е възможен жив стар writer или липсва доказателство, че вече не може да пише. | BL-1/BL-2 + pool lifecycle |
| ALIGN-06 | `QUARANTINED`, `pool_unsafe`, experiment/unit stopped и ledger `close` имат отделни дефиниции и преходи; няма неявна еквивалентност. | D6E + pool/ledger owners |
| ALIGN-07 | K/W, quarantine threshold, attribution failure и stop triggers са изрично дефинирани и човешки приети преди G0 closure. | D6E |
| ALIGN-08 | Ledger `close` остава забранен, освен ако отделен непротиворечив authorization/state contract не бъде изрично приет; текущият материал не е достатъчен за приемане на изключение. | D6E + ledger contract |
| ALIGN-09 | Stop/quarantine не изтрива evidence/lineage; cleanup е отделна операторска дейност. | D6E + evidence lifecycle |

## 7. Отворени въпроси за следващия документален цикъл

| ID | Въпрос | Необходим резултат |
|---|---|---|
| BL-D01 | Какви са точните recovery класове за operator recovery, process termination и host restart? | Recovery decision tree |
| BL-D02 | Какво точно доказва, че старият holder вече не може да пише? | Проверим proof criterion, без runtime claim преди G1/G2 |
| BL-D03 | Как се обработва D-state holder, когато `recover_uncertain` изисква същата L? | Изричен stop/alternate recovery path |
| BL-D04 | Какви V2 услуги/процеси се засягат от host restart и кой може да го разреши? | V2 impact criteria; без изпълнение |
| D6E-D01 | Какви са точните K/W стойности и quarantine threshold? | Приети параметри и обосновка |
| D6E-D02 | Кои събития задействат `pool_unsafe`, включително attribution failure? | Пълна trigger matrix |
| D6E-D03 | Какво е допустимото поведение при thread-level failure и неубиваем unit? | Stop/freeze/hold lifecycle |
| D6E-D04 | Ledger `close`: забрана или ограничено изключение? | Единен authorization/state contract |
| D6E-D05 | Как се пазят output catalog, evidence и lineage при stop/quarantine/recovery? | Evidence preservation lifecycle |
| ALIGN-D01 | Как се предава E2 резултатът към D6E/pool lifecycle без втори source of truth? | Data contract и owner на всеки преход |

## 8. Какво остава извън този документ

- Не се решава дали да се приеме detection-only Tier D или да се премине към Tier P.
- Не се затваря BL-3/GP3 и не се твърди prevention capability.
- Не се приемат CN-3 роли или policy.
- Не се създават conditional G0 records по M2 §2б.
- Не се задават конкретни K/W стойности или timeout стойности.
- Не се разрешава `ledger close`, cleanup, process termination, host restart или промяна на systemd.
- Не се изпълняват T31–T33 или други тестове.

## 9. Предложен следващ ход

Преди да се финализира E2, подготви отделен **BL-1/BL-2 Recovery Decision Tree Draft**, защото E2 може да открие residual, но не може да определи безопасния recovery път. След това D6.6b.e може да бъде синхронизиран спрямо вече дефинираните recovery състояния и отделния ledger close contract.

Това е последователност на документалната работа, не одобрение на дизайна или разрешение за техническо изпълнение.

---

## Change / evidence log

- Създаден като документален alignment draft 0.1.
- E2, BL-1/BL-2 и D6.6b.e са разделени по отговорности.
- Историческите R16/R17 предложения са маркирани като предложения, не като приети решения.
- Конфликтът Q8 срещу предложеното `close(aborted)` изключение е оставен OPEN.
- Не са изпълнявани команди, тестове, DB/Lab/runtime операции или промени.
- Не е дадено G0 approval или разрешение за техническа работа.
