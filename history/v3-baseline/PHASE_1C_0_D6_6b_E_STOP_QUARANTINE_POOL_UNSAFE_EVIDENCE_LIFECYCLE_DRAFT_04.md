# Phase 1C-0 — D6.6b.e Stop / Quarantine / pool_unsafe / Evidence Lifecycle (DRAFT 0.4)

**Статус:** WORKING DESIGN DRAFT — NOT APPROVED.  
**G0:** OPEN. **D6.6b:** NOT APPROVED.  
**Обхват:** документално дефиниране на D6.6b.e — автоматично спиране, quarantine, `pool_unsafe`, attribution failure и запазване на evidence.  
**Не е:** изпълним runbook, implementation specification, runtime evidence, G0 approval или разрешение за техническа работа.

**Версия:** 0.4 — корекция на хронологичната атрибуция между R23 и R24-B в §8.2 след независим преглед спрямо историческия review trail. Няма промяна на архитектурната посока, човешките решения, разрешенията или статуса на G0/D6.6b.

## 1. Цел и нормативна основа

Този документ развива реда `G0-D6E` от G0 Decision & Criteria Register и синхронизира D6.6b.e с:

- E2 / BL-1-BL-2 / D6.6b.e Alignment Note;
- BL-1 / BL-2 Recovery Decision Tree;
- VERIFY-AT-LEASE E2 Surface Specification;
- M2 и синхронизирания G0-3;
- G0 Closure Assessment A2;
- историческия R16–R30/R30-E1 design/review trail и approval-criteria consolidation C1/C2.

M2 определя D6.6b.e като G0 design/decision условие: необходими са точни правила за auto-stop и evidence preservation. Реалните измервания/тестове са отделни downstream evidence дейности и не се представят като изпълнени. R30/R30-E1 и C1/C2 не променят този статут.

Текстът по-долу разделя: 1. правила и ограничения, подкрепени от наличните източници; 2. предложени интерфейси/критерии за review; 3. решения и параметри, които остават OPEN.

Нищо в този draft не става прието само поради включването му тук.

### 1.1 Статус на човешките позиции, предложенията и доказателствата

Този документ използва следното разграничение, за да не превръща подкрепена архитектурна посока в оперативно разрешение:

| Класификация                                | Какво означава тук                                                                                                                                        |
|---------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Човешки подкрепена посока / ограничение** | Изрично подкрепена е посоката или защитното ограничение, но не непременно пълният operational contract.                                                   |
| **По-късно изрично ограничение**            | По-късно човешко решение стеснява допустимото тълкуване и има предимство пред по-ранно общо одобрение на посоката.                                        |
| **Design proposal**                         | Предложение в R16–R30; само по себе си не е човешко приемане или право за изпълнение.                                                                     |
| **Conditionally accepted design**           | Прието е само при посочените условия; не означава runtime proof или разрешение за имплементация.                                                          |
| **Runtime evidence**                        | Само действително изпълнен тест върху съответния реален път/среда може да подкрепи runtime твърдение. Референтен модел не заменя реалния broker/launcher. |

**Конкретно за D6.6b.e:**

- В историческия review на R16 е подкрепена посоката за DENY и stop на целия unit при thread-level verification failure; запазването на evidence и неповторното използване на `QUARANTINED` UID също са подкрепени ограничения.
- По-късно, в G0-1 review, е заявено изрично: автоматично спиране на работещи експерименти не се приема без точни правила и независим преглед. Това е действащата граница за тълкуване на по-ранната подкрепа.
- Следователно горното е **подкрепена посока и защитни ограничения**, а не одобрена trigger matrix, auto-stop authority или разрешение за автоматично спиране на работещи експерименти.
- R16 escalation към `pool_unsafe`, R16 freeze/lease/close предложенията и R17 `close(aborted)` остават design proposals, освен където по-късните review решения изрично са приели отделен дизайн аспект.
- Нито R30/R30-E1, нито approval-criteria consolidation C1/C2 превръщат D6.6b.e в APPROVED. C1/C2 разделят приети design decisions, доказуеми резултати и работа, която още изисква имплементация/изпитване.

## 2. Отговорност и граници

| Компонент / механизъм                  | Отговорност                                                                                    | Не трябва да прави                                                                                              |
|----------------------------------------|------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| Experiment supervisor / stop mechanism | Да реагира на одобрените stop triggers и да докладва резултата от stop опита                   | Да представя изпратен сигнал или спрян unit като доказателство, че всички holders са приключили                 |
| UID pool lifecycle                     | Да управлява `FREE`, `QUARANTINED` и повторното предоставяне на UID според одобрения lifecycle | Да освобождава UID, докато е възможен стар writer или липсва приет recovery proof                               |
| `pool_unsafe` policy                   | Да блокира опасни pool операции при одобрени глобални/системни условия                         | Да се използва като втори ledger или като неясен заместител на конкретно lifecycle състояние                    |
| Access Ledger                          | Единствен авторитет за exclusivity според G0-3                                                 | Да бъде заобикалян от E2, supervisor или pool state                                                             |
| VERIFY-AT-LEASE E2                     | Read-only откриване и класификация на остатъци в декларираната surface                         | Да чисти обекти, да прекратява процеси или самостоятелно да освобождава UID                                     |
| BL-1 / BL-2 recovery                   | Да дефинира recovery пътя и proof, че старият holder вече не може да пише                      | Да приема `recover_uncertain`, termination или host restart за безопасни без съответния договор и доказателства |
| Evidence lifecycle                     | Да запазва outputs, findings, lineage и recovery/stop evidence                                 | Да изтрива или презаписва evidence при stop, quarantine или recovery                                            |

**Основен инвариант:** D6.6b.e координира stop/quarantine реакцията, но не създава паралелен source of truth за exclusivity. Ledger-ът остава единственият authority за exclusivity.

## 3. Състояния, които трябва да останат различни

| Състояние / събитие       | Значение                                                                          | Какво НЕ доказва                                                         |
|---------------------------|-----------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| Stop requested            | Изпратено е искане за спиране                                                     | Че процесът/holder-ът е приключил                                        |
| Stop command acknowledged | Получено е потвърждение от конкретния stop интерфейс                              | Че няма останали процеси, наследници или write capability                |
| Unit stopped              | Конкретният unit е отчетен като спрян                                             | Че всички holders са прекратени или UID може да бъде освободен           |
| Holder termination proven | Изпълнен е отделно одобрен proof criterion за невъзможност старият holder да пише | Само по себе си не променя ledger state без одобрения recovery lifecycle |
| UID `QUARANTINED`         | UID не е наличен за повторно предоставяне                                         | Че целият pool е unsafe или че ledger claim е затворен                   |
| `pool_unsafe`             | По-широка fail-closed блокировка на pool operations                               | Че ledger е затворен, claim е освободен или holder е прекратен           |
| Ledger `close`            | Промяна на авторитетния ledger/claim lifecycle                                    | Не може да се подразбира от stop, quarantine или `pool_unsafe`           |
| Evidence preserved        | Наличните доказателства са запазени за audit/review                               | Че stop/recovery е успешен                                               |

Нито едно от тези състояния не трябва да се извежда автоматично от друго без изрично дефиниран и одобрен преход.

## 4. Stop-trigger model — категории за review

Наличните източници изискват D6.6b.e да дефинира точните auto-stop правила, но не предоставят приети K/W стойности, quarantine threshold или пълна trigger matrix. Следващата таблица е инвентар на trigger категориите за review, а не приета политика.

| Trigger ID | Категория / наблюдение                             | Какво може да се заключи                                                                                                                                                                                                   | Draft реакция за review                                                                                                                                                                                                                                                               | Какво остава OPEN                                                                                                                                                                                                    |
|------------|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D6E-T01    | Thread-level verification failure                  | R16 описва DENY на заявката, stop на целия unit, `QUARANTINED` и запазване на output catalog; човешкият review подкрепя тази посока, но по-късно изрично отказва автоматично спиране без точни правила и независимо review | **Подкрепена посока, НЕ одобрена оперативна политика:** DENY + whole-unit stop + `QUARANTINED` + evidence preservation са посоката за дефиниране. Не се активира автоматично, докато trigger scope, authority, stop mechanism, failure outcomes и независимият review не бъдат приети | Кои проверки/failure класове; точният trigger и authority; дали stop е автоматичен и при кои условия; stop/freeze/termination proof; кой прави независимия review; без inference `unit stopped` → holder termination |
| D6E-T02    | Stop failure / stop не може да бъде потвърден      | Искането за stop не е равнозначно на termination                                                                                                                                                                           | Да не се маркира като успешно спрян; UID остава недостъпен според BL lifecycle; evidence/alert                                                                                                                                                                                        | Повторения, timeout, supervisor policy, escalation и критерий за доказване                                                                                                                                           |
| D6E-T03    | E2 `RESIDUAL_FOUND`                                | Открит е residual object в E2 surface                                                                                                                                                                                      | UID `QUARANTINED`; без автоматично cleanup/reissue                                                                                                                                                                                                                                    | Attribution и lifecycle за освобождаване; дали/кога влияе на `pool_unsafe`                                                                                                                                           |
| D6E-T04    | E2 `INCOMPLETE`, `ERROR` или `TIMEOUT`             | Проверяването не е доказало clean резултат в целия задължителен обхват                                                                                                                                                     | Fail-closed; UID не се предоставя/връща във `FREE`                                                                                                                                                                                                                                    | Повторна проверка, timeout budget, escalation и pool-wide impact                                                                                                                                                     |
| D6E-T05    | Невъзможна / непълна / противоречива attribution   | R16 изрично посочва **невъзможната attribution** като основание за `pool_unsafe`; частична и противоречива attribution не са отделно картографирани в историческото правило                                                | **Историческо R16 предложение:** невъзможна attribution → `pool_unsafe`. За partial/conflicting/uncertain cases: fail-closed, evidence preservation и без автоматично стесняване на scope; точният mapping остава OPEN                                                                | Дефиниция за „невъзможна“ attribution; доказателствен праг; правила за partial/conflicting attribution; кои случаи са pool-wide; audit evidence                                                                      |
| D6E-T06    | Повтарящи се failures / праг                       | R16 предлага `pool_unsafe` при повторение над праг; конкретните K/W стойности и точната им семантика са оставени OPEN                                                                                                      | **Историческо R16 предложение:** повторение над определения праг → `pool_unsafe`. Не се въвежда праг или counter в тази версия                                                                                                                                                        | Дали K/W са точното представяне на историческия праг; значения, window, counter scope, reset, inclusivity, източник на брояча и точна реакция                                                                        |
| D6E-T07    | Uncertain holder / L-STALL / `CLOSE_INDETERMINATE` | Стар writer може още да е активен; close outcome е неопределен                                                                                                                                                             | Fail-closed; UID не се връща във `FREE`; следва BL-1/BL-2 decision tree                                                                                                                                                                                                               | Точният сигнален contract и дали/кога това води до `pool_unsafe`                                                                                                                                                     |
| D6E-T08    | Ledger/pool state inconsistency                    | Състоянията не могат да бъдат съгласувани по одобрения contract                                                                                                                                                            | Спиране на засегнатите операции; без самостоятелно ledger repair/close                                                                                                                                                                                                                | Авторитетна reconciliation процедура, owner, evidence и допустими transitions                                                                                                                                        |
| D6E-T09    | Evidence persistence/catalog failure               | Не може да се потвърди запазването на задължителните outputs/evidence                                                                                                                                                      | Да не се представя операцията като нормално приключила; запазване на наличното и fail-closed според бъдещия критерий                                                                                                                                                                  | Какво е задължително evidence, резервен път, retry/timeout и pool impact                                                                                                                                             |

### 4.0a R16 thread-failure модел — подкрепена посока срещу неодобрена оперативна политика

R16 описва следната design последователност:

1.  Thread-level проверка се проваля → заявката получава DENY.
2.  Спира се целият unit, а не само отделната нишка.
3.  UID се поставя в `QUARANTINED`; output catalog/evidence се запазва.
4.  При повторение над праг **или** невъзможна attribution се предлага заключване на `pool_unsafe`.

Историческият човешки review подкрепя като правилна **посоката** за DENY и whole-unit stop при thread-level verification failure, както и ограниченията за запазване на evidence и неповторно използване на `QUARANTINED` UID.

Това обаче не е окончателно приемане на изпълнимата политика. По-късното G0-1 review изрично заявява, че автоматично спиране на работещи експерименти не се приема без точни правила и независим преглед. Следователно:

- DENY / whole-unit stop / quarantine / evidence preservation са подкрепената проектна посока;
- конкретните автоматични trigger-и, обхватът, правото за stop, методът stop/freeze и доказването на резултата остават OPEN;
- R16 „повторение над праг“ и „невъзможна attribution“ → `pool_unsafe` остават предложения, не приети pool policy;
- числени прагове, K/W, counting window и reset не се извеждат от текста;
- R16 freeze/lease/close за неубиваем unit не се приема като разрешен преход; ledger close се разглежда отделно в §8.

R16 не доказва реалното поведение на systemd/broker. T31–T33 и последващите T34–T36 не се превръщат в доказателства само защото са описани в design документите.

### 4.1 Забранени inference-и

- `stop requested` ≠ `unit stopped`.
- `unit stopped` ≠ holder termination proof.
- supervisor timeout, signal или `.uncertain` marker ≠ доказателство, че holder е мъртъв.
- E2 `CLEAN_WITHIN_DECLARED_SCOPE` ≠ BL recovery proof.
- `QUARANTINED` ≠ `pool_unsafe`.
- `pool_unsafe` ≠ ledger `close`.
- `CLOSE_INDETERMINATE` ≠ `CLOSED`.
- Evidence write/catalog error ≠ разрешение за cleanup или изтриване на предишните evidence.

## 5. Предложен stop lifecycle

Това е логически lifecycle за review. Не задава команди, сигнали, systemd свойства или timeout стойности.

1.  **Trigger observed** — компонентът записва първоначалното събитие и неговия source.
2.  **Trigger classified** — събитието се класифицира по одобрена trigger matrix; неясната attribution не се превръща в clean.
3.  **Stop decision** — приетото правило определя дали се спира експериментът, по-широк набор от операции или pool activity.
4.  **Stop requested** — изпраща се разрешеното stop искане; запазва се точният резултат от командата/интерфейса.
5.  **Stop outcome classified** — `ACKNOWLEDGED`, `FAILED`, `TIMED_OUT` или `UNKNOWN` могат да бъдат разглеждани като проектни категории, но окончателните им дефиниции и използване изискват review.
6.  **Quarantine / pool gate** — засегнатият UID не се връща във `FREE`; `pool_unsafe` се задава само при изрично приет trigger и transition.
7.  **Recovery handoff** — ако има uncertain/D-state holder, следва BL-1/BL-2; D6E не измисля собствен recovery path.
8.  **Evidence closeout** — всички налични stop, trigger, finding и recovery evidence се запазват; closeout status не се представя като ledger close.
9.  **Human/operator review** — действията по recovery, cleanup, termination или host restart остават отделни и изискват съответните одобрения.

**Важно:** този lifecycle не определя автоматично кой има право да изпълни stop, кои сигнали се изпращат или дали stop failure води до pool-wide блокировка. Това са G0 design decisions.

## 6. `QUARANTINED` и `pool_unsafe` — отделни договори

### 6.1 UID `QUARANTINED`

**Човешки подкрепени ограничения:**

- `QUARANTINED` UID не се преизползва, докато няма одобрен lifecycle и доказателство, че старият writer вече не може да пише.
- Evidence/output catalog се запазва; quarantine не е основание за cleanup или изтриване.
- E2 residual/incomplete/error/timeout или unresolved holder не дават основание UID да се върне във `FREE`.

**Исторически R16 предложения, които НЕ са оперативно одобрени:**

- работещият unit се спира;
- неубиваемият unit се замразява;
- за неубиваем unit се обсъждат lease/ledger `close`;
- при достигане на quarantine threshold се отказват нови launch.

По-късното G0-1 review изрично не приема автоматично спиране на работещи експерименти без точни правила и независимо review. Следователно stop/freeze/threshold не се третират като разрешени автоматични преходи. R17 `close(aborted)` и следващите close revisions са отделни design договори, не разрешение за D6E да записва в ledger.

Допълнителни lifecycle ограничения, съвместими с BL-1/BL-2 и E2:

- UID не се връща във `FREE` поради timeout, stop acknowledgement, unit status или E2 clean резултат.
- При residual finding, incomplete/error/timeout или unresolved holder UID остава недостъпен до изпълнение на одобрения lifecycle.
- Премахването на quarantine изисква дефинирани предпоставки, доказателства и изрично разрешен transition.
- Няма автоматично почистване на residual objects.

Точният quarantine threshold, counting scope, reset, stop/freeze authority и условията за излизане от quarantine остават OPEN.

### 6.2 `pool_unsafe`

`pool_unsafe` е по-широка pool-level fail-closed блокировка. R16 вече предлага два конкретни escalation случая:

1.  повторение над определения праг;
2.  невъзможна attribution.

Това са **исторически предложения**, не приета политика. В наличния запис не са определени точните стойности, K/W mapping, counting window, counter scope, quarantine threshold или reset contract.

Преди G0 approval трябва да бъдат дефинирани:

- точната семантика на двата исторически escalation случая и дали има допълнителни trigger-и;
- дали ефектът е per-UID, per-experiment, per-worker или pool-wide;
- какво означава „невъзможна attribution“ и как се различава от partial/conflicting attribution;
- K/W семантика, стойности, counting window, counter scope, inclusivity и reset;
- отделният quarantine threshold и последствието му — отказ на нови launch;
- reset/recovery условията и кой може да ги разреши;
- как се предотвратяват launch/resume, докато pool-ът е unsafe;
- как се доказва, че reset не заобикаля unresolved holder или ledger inconsistency.

Не се въвежда числен праг или неописан counter в този draft.

## 7. Attribution failure

D6.6b.e трябва да различава поне следните случаи:

1.  **Attributed finding** — обектът/отказът е надеждно свързан с конкретен UID/experiment/worker.
2.  **Partially attributed finding** — част от връзката е известна, но не е достатъчна за безопасно ограничаване на обхвата.
3.  **Unattributed finding** — съществува finding, но owner/experiment не може да бъде установен.
4.  **Conflicting attribution** — различни наблюдения дават несъвместима принадлежност.

Предложено правило за review: нито един от случаите 2–4 не се третира като clean или като основание за автоматично освобождаване. Историческият R16 изрично свързва **невъзможната attribution** с `pool_unsafe`; той не задава отделно последствие за partial/conflicting attribution.

**E2 mapping — задължително разграничение:** E2 `ATTRIBUTION_UNCERTAIN` е резултат от E2 проверка и означава, че находката не може надеждно да бъде приписана или изключена за target UID. Той **не е автоматично еквивалентен** на R16 термина „невъзможна attribution“. До приемане на D6E mapping E2 `ATTRIBUTION_UNCERTAIN` води само до предложеното fail-closed следствие: UID не се предоставя/връща във `FREE`, finding и границите на видимостта се запазват; не се заключва автоматично `pool_unsafe` само въз основа на етикета E2.

Точната граница между R16 impossible attribution, E2 `ATTRIBUTION_UNCERTAIN`, partial/conflicting attribution, quarantine scope и условието за `pool_unsafe` трябва да бъдат изрично приети.

Не се допуска автоматично разширяване към целия pool без дефиниран trigger; също така не се допуска мълчаливо стесняване до един UID, когато доказателствата не оправдават това.

## 8. Ledger `close`, L-STALL и data-delivery serialization — R17–R30-E1

### 8.1 R17: тесният `close(aborted)` proposal

R16 съдържа противоречие между Q8 („Q не пише в Access Ledger“) и предложението `close` за неубиваем unit. R17 формулира проектно изключение:

- Q по подразбиране не пише в Access Ledger.
- Единственото предложено изключение е `close(aborted)` за неубиваем unit.
- `close(complete)`, `resume`, `launch`, `release` и останалите операции са забранени в този контекст.
- Предложеният target е правилният `launch_id` в ledger state `RUNNING`; close преминава към `CLOSED_ABORTED` и сам по себе си не освобождава claims.

Това е **R17 design proposal**, не прието authorization право. Историческият review оставя правото на launcher-а като PROPOSED и OS границата като NOT VERIFIED. D6E не извършва и не разрешава `close(aborted)`.

### 8.2 R18–R24: freshness, атомарност, L-STALL и BL-1

R18/R19 първоначално формулират B-FRESH и linearization за бъдещ broker. По-късните revisions прецизират и ограничават този модел:

- **R22:** Variant S е приет като design посока — обща изключителна L, атомарна проверка/решение/close чрез един serialization boundary; при `now >= E` `close(aborted)` е недопустим (`CLOSE_NOT_REQUIRED`, без ledger запис). Това е дизайн, не реална реализация. L-liveness при зависнал `fsync` остава блокиран.
- **R23:** BA (ограничен отговор към заявка) се отделя от BC (ограничено завършване на close). BC изрично **не се обещава**. Вместо BC се предвижда ограничено съобщаване `CLOSE_INDETERMINATE`; това не е доказателство за ledger state.
- **R24-B:** уточнява три различни случая за резултата при L-STALL: отчет от жив вътрешен supervisor; наблюдение от независим външен наблюдател, което води до fail-closed/alert, но не е отчет към Q; и липса на отчет до крайния срок, която по дефиниция се отчита като `QUIESCE_INCOMPLETE` / `CLOSE_INDETERMINATE` — fail-closed състояние, а не доказателство за ledger state или запис.
- **R24 (други уточнения):** BA е условна за жив и планиран broker; клиентският deadline е отделен. INV-L4 забранява на L-LIVE/L-STALL компонентите да освобождават/заменят L или да прекратяват holder с цел освобождаване на L. Dead-man механизмът от D6.6b.p е отделен; негово евентуално прекратяване на launcher не освобождава L, докато процесът действително не приключи. D-state може да остави L заета.
- **BL-1:** човешки подкрепената посока е без BC, с приемане на `CLOSE_INDETERMINATE`/L-STALL като възможен остатък. Точният operator/recovery protocol остава OPEN.

Тези разграничения са съвместими с D6E, но не дават на D6E право да извършва ledger write, force-unlock, holder termination или recovery.

### 8.3 R25–R30-E1: access е exposure + data delivery, не само проверка

Не трябва да се третира R18/R19 B-FRESH като пълния актуален access contract. R26 и следващите ревизии коригират модела спрямо Phase 1C-0 R5:

- При `DENY` няма exposure запис.
- При `ALLOW` авторитетното решение е трайният запис на exposure; предварителният `resolve_claim()` е само preflight, не право за предаване.
- Избраният дизайн е **Q**: един `READ` води до `DENY` или `DATA` със sealed memfd; няма самостоятелен ALLOW token.
- **H2** — държане на L до broker-side E4b (`sendmsg`) — е прието условно като design посока. То цели нула E4b след линеаризацията на close; не гарантира, че клиентът няма по-късно да получи вече предадения FD (E4c).
- За Phase 1C е приет memfd-only дизайн; stream е UNSUPPORTED без fallback. R29 предлага и получава review acceptance за AF_UNIX `SOCK_SEQPACKET`, едно READ на едно съобщение и един FD в DATA отговор. E4b е успешен `sendmsg` с резултат, равен на пълната дължина на съобщението.
- R27/R28 уточняват `t3a` (L придобита), `t3b` (авторитетно DENY решение) и `t3c` (durable exposure commit за ALLOW); R28 въвежда broker-generated `corr_id` и lifecycle на memfd. R29 уточнява транспортния и DENY формат.
- R30/R30-E1 уточняват, че ALLOW/exposure може да включва 0…n записи според вече експонираното покритие; за ALLOW линеаризацията е `t3c`, а T36 използва `(seq, head)` плюс независим replay oracle за покритието. Това е проверка на състоянието и реда, не безусловно доказателство срещу всяка временна намеса от конкурентен писател. CN3-X остава предложение, не приета политика.

**Граница на твърденията:** E4b е broker-side предаване; E4c е получаване от клиента. Дизайнът не твърди, че може да отмени вече предаден FD или да гарантира кога клиентът ще го получи/използва. H2, memfd, transport и exposure договорите остават дизайн/условни решения до реалната имплементация и тестове.

### 8.4 Последствия за D6E

- D6E не извършва и не разрешава ledger `close`, `close(aborted)`, exposure append или data delivery.
- D6E не третира stop, quarantine, `pool_unsafe`, `CLOSE_INDETERMINATE` или `QUIESCE_INCOMPLETE` като ledger close.
- `CLOSE_INDETERMINATE` и `QUIESCE_INCOMPLETE` са fail-closed/reporting outcomes; липсата на отчет не е положително доказателство за ledger state и не е запис от процес.
- Не се допуска автоматично освобождаване на claim или UID вследствие на stop, quarantine, `pool_unsafe` или предложен `close(aborted)`.
- При L-STALL няма автоматично lock stealing, lock replacement, journal replacement или termination на holder с цел освобождаване на L.
- G0 трябва да приеме един непротиворечив authorization/state contract за close и да дефинира интерфейса му към D6E/BL-1/BL-2. Runtime поведението на broker/launcher/store и реалното READ → exposure → memfd → sendmsg остават NOT VERIFIED до разрешените по-късни доказателства.

**Статус:** close authority остава NOT AUTHORIZED за D6E; BC остава OPEN; L-liveness при зависнал `fsync`, H3, реалният broker/store път и T34–T36 остават OPEN/NOT EXECUTED.

## 9. Evidence preservation lifecycle

### 9.1 Минимални категории за запазване

Предложен evidence catalog за review:

| Категория                   | Минимално съдържание                                                                               |
|-----------------------------|----------------------------------------------------------------------------------------------------|
| Trigger                     | Trigger ID, source component, observed condition, timestamp                                        |
| Identity / attribution      | UID, experiment/launch/worker identifiers, attribution status и ограничения                        |
| Stop attempt                | Stop request time, target, mechanism identifier/version, result/ack/error/timeout                  |
| Process/holder observations | Наблюденията, които са налични; ясно разграничение между signal, unit status и termination proof   |
| E2 result                   | E2 version, declared/checked scope, per-class results, findings и visibility errors                |
| Pool lifecycle              | UID state преди/след, quarantine reason, pool-level state и transition source                      |
| Ledger reference            | Идентификатор/състояние, прочетени по одобрения read contract; без неразрешен write/close          |
| Recovery                    | BL recovery class, decision, authorization reference, proof result и нерешени ограничения          |
| Outputs                     | Output catalog, paths/identifiers, checksums/version metadata ако съществуват в одобрения contract |
| Review/audit                | Operator/human decision, timestamp, rationale, approval reference и последващи действия            |

Това е предложен минимум за review, не утвърдена schema или нов persistence store.

### 9.2 Правила за запазване

- Stop, quarantine, `pool_unsafe` и recovery не изтриват предходни evidence или lineage.
- Нови наблюдения се свързват с trigger/experiment/UID/recovery context, доколкото идентификаторите са налични.
- Не се презаписва неуспешен резултат с по-късен успешен резултат така, че първоначалният отказ да изчезне.
- Cleanup на residual objects е отделно човешко действие след lifecycle/evidence review; то не е част от E2 или автоматичния stop.
- Липсващо или повредено evidence се отчита като evidence failure, а не като успешно приключване.
- Persistence location, schema, retention и integrity механизмите остават за отделен contract; този draft не създава паралелен source of truth.

## 10. Reset, unquarantine и връщане към нормална работа

Следните действия не трябва да се извеждат автоматично от timeout или stop acknowledgement:

- UID `QUARANTINED` → `FREE`;
- `pool_unsafe` → normal/ready;
- повторен launch/resume;
- ledger `close` или claim release;
- cleanup на residual objects.

За всеки преход G0 трябва да дефинира: 1. кой е decision/authorization owner; 2. кои предварителни условия трябва да са изпълнени; 3. какъв proof се изисква; 4. как се проверява ledger/pool consistency; 5. как се запазва предишното evidence; 6. какво е поведението при липсващ, противоречив или остарял proof.

BL-1/BL-2 proof contract остава задължителен, когато е възможен стар writer. E2 clean не може да го замести.

## 11. Предложени G0 acceptance criteria

Всички критерии по-долу са **PROPOSED / NOT APPROVED**.

| ID       | Предложен критерий                                                                                                                                                                                                                                                                                                   | Необходимо за G0 |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| D6E-AC01 | Всеки auto-stop trigger е изрично изброен, с source, scope, classification и действие; няма implicit trigger semantics.                                                                                                                                                                                              | Да               |
| D6E-AC02 | Stop requested, stop acknowledged, unit stopped и holder termination proven са отделни състояния.                                                                                                                                                                                                                    | Да               |
| D6E-AC03 | Неуспешен/непотвърден stop не се представя като успешна termination; UID не се освобождава без BL proof.                                                                                                                                                                                                             | Да               |
| D6E-AC04 | Всеки trigger определя дали ефектът е per-UID, per-experiment, per-worker или pool-wide.                                                                                                                                                                                                                             | Да               |
| D6E-AC05 | K/W, counting window, thresholds, reset и quarantine threshold са точни, обосновани и изрично приети; няма placeholder или неявна стойност.                                                                                                                                                                          | Да               |
| D6E-AC06 | Attribution failure има изрично поведение; uncertain/conflicting attribution никога не се третира като clean.                                                                                                                                                                                                        | Да               |
| D6E-AC07 | `QUARANTINED` и `pool_unsafe` имат отделни дефиниции, trigger-и, scope и recovery/reset transitions.                                                                                                                                                                                                                 | Да               |
| D6E-AC08 | Q8/R17 `close(aborted)`, R22 CS-L-C/Variant S, R23 BA/BC/L-STALL, R24 INV-L4/dead-man boundary и R26–R30-E1 exposure→E4b serialization са съгласувани в един тесен authorization/state contract. D6E няма самостоятелно право за ledger close/exposure/data delivery; E4c и runtime доказателствата са разграничени. | Да               |
| D6E-AC09 | Stop/quarantine/recovery запазват outputs, evidence и lineage; cleanup е отделна човешка операция.                                                                                                                                                                                                                   | Да               |
| D6E-AC10 | Evidence failure, persistence failure и непълна attribution имат определено fail-closed поведение и audit trail.                                                                                                                                                                                                     | Да               |
| D6E-AC11 | E2, BL recovery, pool lifecycle и ledger имат ясни input/output граници без дублиране на authority.                                                                                                                                                                                                                  | Да               |
| D6E-AC12 | Stop/recovery правила не твърдят, че runtime е тестван; G1/G2 evidence е отделено от G0 criterion approval.                                                                                                                                                                                                          | Да               |

## 12. Отворени решения и липсващи параметри

| ID      | OPEN въпрос                                                                                                                                                                        | Защо е необходим                                                                                                                                    |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| D6E-O01 | Кой е пълният trigger catalog и кои trigger-и са критични?                                                                                                                         | Без него auto-stop поведението е непълно                                                                                                            |
| D6E-O02 | Какво точно означават K и W, какъв е counting scope/window и кои са стойностите?                                                                                                   | Не може да се определи повторяемост или праг                                                                                                        |
| D6E-O03 | Какъв е quarantine threshold и как се различава от `pool_unsafe` trigger?                                                                                                          | Нужна е недвусмислена pool policy                                                                                                                   |
| D6E-O04 | Кои събития са per-UID, per-experiment, per-worker или pool-wide?                                                                                                                  | Избягва необосновано стесняване/разширяване на блокировката                                                                                         |
| D6E-O05 | Какви са точните stop states, retry limits, deadlines и terminal outcomes?                                                                                                         | Нужен е bounded и измерим lifecycle                                                                                                                 |
| D6E-O06 | Кога stop failure/uncertain holder води до `pool_unsafe`?                                                                                                                          | Не трябва да се извежда от предположение                                                                                                            |
| D6E-O07 | Как се обработват thread-level failure и failure на supervisor-а?                                                                                                                  | Нужни са конкретни ownership и fallback правила                                                                                                     |
| D6E-O08 | Как се решава attribution failure и какъв е точният quarantine scope?                                                                                                              | Няма безопасно автоматично решение без критерий                                                                                                     |
| D6E-O09 | Единен close/access contract през R17–R30-E1: дали и при какви условия `close(aborted)` е разрешен; owner и state; CS-L-C/Variant S; BA/BC/L-STALL; E4b serialization; E4c граница | R17 close authority остава PROPOSED; BC остава OPEN; H2 е условно приет дизайн; реалният broker/store/OS път е NOT VERIFIED                         |
| D6E-O10 | Кой е точният evidence catalog, persistence location, retention и integrity contract?                                                                                              | Запазването трябва да е проверимо, без нов source of truth                                                                                          |
| D6E-O11 | Как се разрешава reset/unquarantine и кой го одобрява?                                                                                                                             | Защита срещу автоматично връщане към работа                                                                                                         |
| D6E-O12 | Как се съгласува D6E с D6.6b.p ACK/dead-man, BL-1/BL-2 и R24 уточнението за обхвата на INV-L4?                                                                                     | Избягва противоречиви stop/recovery transitions; ACK/операторският канал и recovery proof остават OPEN                                              |
| D6E-O13 | Как точно E2 `ATTRIBUTION_UNCERTAIN` се съпоставя с R16 „невъзможна attribution“ и останалите attribution класове?                                                                 | Без точен mapping не може да се заключи автоматично `pool_unsafe`; fail-closed UID quarantine/unavailability остава отделно от pool-wide escalation |

## 13. Отделяне на G0 решения от по-късни доказателства

**G0:** дефиниране и изрично одобрение на trigger matrix, state transitions, K/W и quarantine semantics, attribution policy, ledger close policy и evidence preservation criteria.

**G1/G2:** реално доказване на поведението на stop механизмите, worker/thread failures, pool transitions, evidence persistence и негативни контроли според одобрените тестови планове и отделните разрешения.

T31–T36 са описани като тестови планове, но не са доказателство за реалния runtime. Историческата консолидация отчита H0 + T33 върху референтен модел с 27 PASS и 7 BLOCKED; това не е реалният READ → exposure → memfd → sendmsg път и не доказва runtime изолация. T34–T36 остават неизпълнени; BLOCKED не е PASS. Sandbox резултатите не заместват повторното изпълнение върху реалния Lab runtime, което изисква отделно разрешение. Този документ не разрешава нито едно изпълнение.

## 14. Извън обхвата и забрани

Този документ не разрешава:

- Claude execution или sandbox implementation;
- команди, тестове или операции в Lab;
- DB/ledger промени или `ledger close`;
- `recover_uncertain`;
- process termination, SIGTERM/SIGKILL или host restart;
- systemd, root, UID, permissions, ACL, mount или kernel промени;
- cleanup/deletion на residual objects или evidence;
- T31–T36, E2/E3(b), AW-4 или H3 fault injection;
- Production операции;
- commit/push;
- Phase 1C-1.

## 15. Следващи документални стъпки

1.  Независим review на разграничението: R16 thread-level stop като подкрепена посока срещу по-късното G0-1 ограничение за автоматично спиране без точни правила и независимо review.
2.  Финализиране на точния D6E trigger/authority matrix; K/W, quarantine threshold, повторение и reset остават OPEN, докато не бъдат дефинирани и приети.
3.  Изрично E2→D6E mapping за `ATTRIBUTION_UNCERTAIN`, без автоматично приравняване към R16 „невъзможна attribution“.
4.  Независим review на close/access границата спрямо R17–R30-E1, включително D6.6b.p dead-man, BL-1/BL-2, E4b/E4c и H2 условността.
5.  Актуализация на G0 Register само след review; човешкото приемане остава отделно. Не се възлагат Claude execution или runtime действия.

## Change / evidence log

- Версия 0.1 е коригирана до draft 0.2 чрез съпоставка с R16/R17 и R18/R19.
- Версия 0.2 е коригирана до draft 0.3 с изрично разграничение между човешки подкрепена посока за thread-level failure и по-късното ограничение срещу автоматично спиране без точни правила и независимо review.
- E2 `ATTRIBUTION_UNCERTAIN` е отделено от R16 „невъзможна attribution“; няма автоматично mapping към `pool_unsafe`.
- Раздел 8 е синхронизиран с R17–R30-E1: `close(aborted)`, Variant S/CS-L-C, BA/BC/L-STALL, INV-L4/dead-man, durable exposure, Q/H2, E4b/E4c, t3a/b/c и R30 0…n exposure/oracle уточнения.
- Версия 0.4 поправя само атрибуцията: R23 = BA/BC и липса на обещание за BC; R24-B = трите reporting случая и дефиницията на `QUIESCE_INCOMPLETE` при липса на отчет до срока.
- T31–T36 са разграничени от runtime proof; H0 + T33 референтният модел (27 PASS / 7 BLOCKED) не е представен като реален runtime резултат.
- K/W, quarantine threshold, trigger authority, attribution mapping, ACK/recovery и reset не са измислени; остават OPEN.
- Evidence preservation остава отделено от cleanup и не създава нов source of truth.
- Не са изпълнявани команди, тестове, DB/Lab/runtime операции или промени.
- Не е дадено G0 approval или разрешение за техническа работа.
- Draft 0.4 е хронологична/източникова корекция; няма промяна в човешките решения или статуса.
