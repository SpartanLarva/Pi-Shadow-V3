# Phase 1C-0 — D6.6b.e Stop / Quarantine / pool_unsafe / Evidence Lifecycle (DRAFT 0.1)

**Статус:** WORKING DESIGN DRAFT — NOT APPROVED.  
**G0:** OPEN. **D6.6b:** NOT APPROVED.  
**Обхват:** документално дефиниране на D6.6b.e — автоматично спиране, quarantine, `pool_unsafe`, attribution failure и запазване на evidence.  
**Не е:** изпълним runbook, implementation specification, runtime evidence, G0 approval или разрешение за техническа работа.

## 1. Цел и нормативна основа

Този документ развива реда `G0-D6E` от G0 Decision & Criteria Register и синхронизира D6.6b.e с:

- E2 / BL-1-BL-2 / D6.6b.e Alignment Note;
- BL-1 / BL-2 Recovery Decision Tree;
- VERIFY-AT-LEASE E2 Surface Specification;
- M2 и синхронизирания G0-3;
- G0 Closure Assessment A2.

M2 определя D6.6b.e като G0 design/decision условие: необходими са точни правила за auto-stop и evidence preservation. Реални измервания/тестове са отделни downstream evidence дейности и не се представят като изпълнени.

Текстът по-долу разделя:
1. правила и ограничения, подкрепени от наличните източници;
2. предложени интерфейси/критерии за review;
3. решения и параметри, които остават OPEN.

Нищо в този draft не става прието само поради включването му тук.

## 2. Отговорност и граници

| Компонент / механизъм | Отговорност | Не трябва да прави |
|---|---|---|
| Experiment supervisor / stop mechanism | Да реагира на одобрените stop triggers и да докладва резултата от stop опита | Да представя изпратен сигнал или спрян unit като доказателство, че всички holders са приключили |
| UID pool lifecycle | Да управлява `FREE`, `QUARANTINED` и повторното предоставяне на UID според одобрения lifecycle | Да освобождава UID, докато е възможен стар writer или липсва приет recovery proof |
| `pool_unsafe` policy | Да блокира опасни pool операции при одобрени глобални/системни условия | Да се използва като втори ledger или като неясен заместител на конкретно lifecycle състояние |
| Access Ledger | Единствен авторитет за exclusivity според G0-3 | Да бъде заобикалян от E2, supervisor или pool state |
| VERIFY-AT-LEASE E2 | Read-only откриване и класификация на остатъци в декларираната surface | Да чисти обекти, да прекратява процеси или самостоятелно да освобождава UID |
| BL-1 / BL-2 recovery | Да дефинира recovery пътя и proof, че старият holder вече не може да пише | Да приема `recover_uncertain`, termination или host restart за безопасни без съответния договор и доказателства |
| Evidence lifecycle | Да запазва outputs, findings, lineage и recovery/stop evidence | Да изтрива или презаписва evidence при stop, quarantine или recovery |

**Основен инвариант:** D6.6b.e координира stop/quarantine реакцията, но не създава паралелен source of truth за exclusivity. Ledger-ът остава единственият authority за exclusivity.

## 3. Състояния, които трябва да останат различни

| Състояние / събитие | Значение | Какво НЕ доказва |
|---|---|---|
| Stop requested | Изпратено е искане за спиране | Че процесът/holder-ът е приключил |
| Stop command acknowledged | Получено е потвърждение от конкретния stop интерфейс | Че няма останали процеси, наследници или write capability |
| Unit stopped | Конкретният unit е отчетен като спрян | Че всички holders са прекратени или UID може да бъде освободен |
| Holder termination proven | Изпълнен е отделно одобрен proof criterion за невъзможност старият holder да пише | Само по себе си не променя ledger state без одобрения recovery lifecycle |
| UID `QUARANTINED` | UID не е наличен за повторно предоставяне | Че целият pool е unsafe или че ledger claim е затворен |
| `pool_unsafe` | По-широка fail-closed блокировка на pool operations | Че ledger е затворен, claim е освободен или holder е прекратен |
| Ledger `close` | Промяна на авторитетния ledger/claim lifecycle | Не може да се подразбира от stop, quarantine или `pool_unsafe` |
| Evidence preserved | Наличните доказателства са запазени за audit/review | Че stop/recovery е успешен |

Нито едно от тези състояния не трябва да се извежда автоматично от друго без изрично дефиниран и одобрен преход.

## 4. Stop-trigger model — категории за review

Наличните източници изискват D6.6b.e да дефинира точните auto-stop правила, но не предоставят приети K/W стойности, quarantine threshold или пълна trigger matrix. Следващата таблица е инвентар на trigger категориите за review, а не приета политика.

| Trigger ID | Категория / наблюдение | Какво може да се заключи | Draft реакция за review | Какво остава OPEN |
|---|---|---|---|---|
| D6E-T01 | Thread-level failure | Има отказ в thread/worker контекста; attribution и обхватът трябва да бъдат установени | Fail-closed stop на засегнатия експеримент, ако е потвърден като в обхвата; запазване на evidence | Кои failure класове са фатални; как се определя засегнатият експеримент; кога се ескалира до `pool_unsafe` |
| D6E-T02 | Stop failure / stop не може да бъде потвърден | Искането за stop не е равнозначно на termination | Да не се маркира като успешно спрян; UID остава недостъпен според BL lifecycle; evidence/alert | Повторения, timeout, supervisor policy, escalation и критерий за доказване |
| D6E-T03 | E2 `RESIDUAL_FOUND` | Открит е residual object в E2 surface | UID `QUARANTINED`; без автоматично cleanup/reissue | Attribution и lifecycle за освобождаване; дали/кога влияе на `pool_unsafe` |
| D6E-T04 | E2 `INCOMPLETE`, `ERROR` или `TIMEOUT` | Проверяването не е доказало clean резултат в целия задължителен обхват | Fail-closed; UID не се предоставя/връща във `FREE` | Повторна проверка, timeout budget, escalation и pool-wide impact |
| D6E-T05 | `ATTRIBUTION_UNCERTAIN` | Не може надеждно да се установи принадлежността на finding/failure | Не се третира като clean; запазване на evidence и fail-closed за засегнатия обхват | Точна attribution policy, граница на засегнатия обхват и `pool_unsafe` trigger |
| D6E-T06 | Повтарящи се failures / K-W condition | Налице е серия/честота, която може да има pool-level значение | Никакъв праг не се прилага, докато не бъде изрично дефиниран и приет | Значение на K и W, window, counter scope, reset, inclusivity и действие при достигане |
| D6E-T07 | Uncertain holder / L-STALL / `CLOSE_INDETERMINATE` | Стар writer може още да е активен; close outcome е неопределен | Fail-closed; UID не се връща във `FREE`; следва BL-1/BL-2 decision tree | Точният сигнален contract и дали/кога това води до `pool_unsafe` |
| D6E-T08 | Ledger/pool state inconsistency | Състоянията не могат да бъдат съгласувани по одобрения contract | Спиране на засегнатите операции; без самостоятелно ledger repair/close | Авторитетна reconciliation процедура, owner, evidence и допустими transitions |
| D6E-T09 | Evidence persistence/catalog failure | Не може да се потвърди запазването на задължителните outputs/evidence | Да не се представя операцията като нормално приключила; запазване на наличното и fail-closed според бъдещия критерий | Какво е задължително evidence, резервен път, retry/timeout и pool impact |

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

1. **Trigger observed** — компонентът записва първоначалното събитие и неговия source.
2. **Trigger classified** — събитието се класифицира по одобрена trigger matrix; неясната attribution не се превръща в clean.
3. **Stop decision** — приетото правило определя дали се спира експериментът, по-широк набор от операции или pool activity.
4. **Stop requested** — изпраща се разрешеното stop искане; запазва се точният резултат от командата/интерфейса.
5. **Stop outcome classified** — `ACKNOWLEDGED`, `FAILED`, `TIMED_OUT` или `UNKNOWN` могат да бъдат разглеждани като проектни категории, но окончателните им дефиниции и използване изискват review.
6. **Quarantine / pool gate** — засегнатият UID не се връща във `FREE`; `pool_unsafe` се задава само при изрично приет trigger и transition.
7. **Recovery handoff** — ако има uncertain/D-state holder, следва BL-1/BL-2; D6E не измисля собствен recovery path.
8. **Evidence closeout** — всички налични stop, trigger, finding и recovery evidence се запазват; closeout status не се представя като ledger close.
9. **Human/operator review** — действията по recovery, cleanup, termination или host restart остават отделни и изискват съответните одобрения.

**Важно:** този lifecycle не определя автоматично кой има право да изпълни stop, кои сигнали се изпращат или дали stop failure води до pool-wide блокировка. Това са G0 design decisions.

## 6. `QUARANTINED` и `pool_unsafe` — отделни договори

### 6.1 UID `QUARANTINED`

Предложено минимално значение:

- UID е изключен от повторно предоставяне.
- UID не се маркира `FREE` поради изтичане на timeout, stop acknowledgement или E2 clean резултат.
- При residual finding, incomplete/error/timeout или unresolved holder UID остава недостъпен до изпълнение на одобрения lifecycle.
- Премахването на quarantine изисква дефинирани предпоставки, доказателства и изрично разрешен transition.
- Няма автоматично почистване на residual objects.

Точните входни trigger-и и условията за излизане от quarantine остават OPEN.

### 6.2 `pool_unsafe`

`pool_unsafe` е по-широка pool-level fail-closed блокировка. Наличните документи не задават окончателно кога тя се активира, какъв е нейният точен обхват или как се reset-ва.

Преди G0 approval трябва да бъдат дефинирани:

- точните trigger-и и дали са per-UID, per-experiment, per-worker или pool-wide;
- поведението при attribution failure;
- K/W семантиката и праговете;
- дали единичен критичен failure може да активира `pool_unsafe`;
- дали повторяемите failures се броят по UID, experiment, worker, host или друг scope;
- reset/recovery условията и кой може да ги разреши;
- как се предотвратяват launch/resume, докато pool-ът е unsafe;
- как се доказва, че reset не заобикаля unresolved holder или ledger inconsistency.

Нито един праг или reset rule не се предлага като стойност в този draft.

## 7. Attribution failure

D6.6b.e трябва да различава поне следните случаи:

1. **Attributed finding** — обектът/отказът е надеждно свързан с конкретен UID/experiment/worker.
2. **Partially attributed finding** — част от връзката е известна, но не е достатъчна за безопасно ограничаване на обхвата.
3. **Unattributed finding** — съществува finding, но owner/experiment не може да бъде установен.
4. **Conflicting attribution** — различни наблюдения дават несъвместима принадлежност.

Предложено правило за review: нито един от случаите 2–4 не се третира като clean или като основание за автоматично освобождаване. Точният quarantine scope и условието за `pool_unsafe` трябва да бъдат изрично приети.

Не се допуска автоматично разширяване към целия pool без дефиниран trigger; също така не се допуска мълчаливо стесняване до един UID, когато доказателствата не оправдават това.

## 8. Ledger `close` — неразрешен въпрос

Историческите Q8 и R16/R17 материали съдържат конфликт между:
- позиция, че launcher-ът не записва close и lifecycle се определя от ledger contract/процесните факти;
- по-късно предложено тясно изключение `close(aborted)` за неубиваем unit.

Alignment Note изрично оставя конфликта OPEN и посочва, че правото на launcher-а и OS границата не са VERIFIED.

Следователно този draft:

- **не разрешава** ledger `close`;
- **не приема** `close(aborted)` като валидно изключение;
- не определя principal, claim state, launch identity или ledger transition;
- не допуска stop/quarantine/`pool_unsafe` да се интерпретират като ledger close;
- не допуска автоматично освобождаване на claim или UID вследствие на stop.

За G0 е необходим единен, непротиворечив authorization/state contract, който определя допустимите състояния, actor, exact target, effect върху claim/exclusivity и доказателства. До тогава `ledger close` остава OPEN / NOT AUTHORIZED.

## 9. Evidence preservation lifecycle

### 9.1 Минимални категории за запазване

Предложен evidence catalog за review:

| Категория | Минимално съдържание |
|---|---|
| Trigger | Trigger ID, source component, observed condition, timestamp |
| Identity / attribution | UID, experiment/launch/worker identifiers, attribution status и ограничения |
| Stop attempt | Stop request time, target, mechanism identifier/version, result/ack/error/timeout |
| Process/holder observations | Наблюденията, които са налични; ясно разграничение между signal, unit status и termination proof |
| E2 result | E2 version, declared/checked scope, per-class results, findings и visibility errors |
| Pool lifecycle | UID state преди/след, quarantine reason, pool-level state и transition source |
| Ledger reference | Идентификатор/състояние, прочетени по одобрения read contract; без неразрешен write/close |
| Recovery | BL recovery class, decision, authorization reference, proof result и нерешени ограничения |
| Outputs | Output catalog, paths/identifiers, checksums/version metadata ако съществуват в одобрения contract |
| Review/audit | Operator/human decision, timestamp, rationale, approval reference и последващи действия |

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

За всеки преход G0 трябва да дефинира:
1. кой е decision/authorization owner;
2. кои предварителни условия трябва да са изпълнени;
3. какъв proof се изисква;
4. как се проверява ledger/pool consistency;
5. как се запазва предишното evidence;
6. какво е поведението при липсващ, противоречив или остарял proof.

BL-1/BL-2 proof contract остава задължителен, когато е възможен стар writer. E2 clean не може да го замести.

## 11. Предложени G0 acceptance criteria

Всички критерии по-долу са **PROPOSED / NOT APPROVED**.

| ID | Предложен критерий | Необходимо за G0 |
|---|---|---|
| D6E-AC01 | Всеки auto-stop trigger е изрично изброен, с source, scope, classification и действие; няма implicit trigger semantics. | Да |
| D6E-AC02 | Stop requested, stop acknowledged, unit stopped и holder termination proven са отделни състояния. | Да |
| D6E-AC03 | Неуспешен/непотвърден stop не се представя като успешна termination; UID не се освобождава без BL proof. | Да |
| D6E-AC04 | Всеки trigger определя дали ефектът е per-UID, per-experiment, per-worker или pool-wide. | Да |
| D6E-AC05 | K/W, counting window, thresholds, reset и quarantine threshold са точни, обосновани и изрично приети; няма placeholder или неявна стойност. | Да |
| D6E-AC06 | Attribution failure има изрично поведение; uncertain/conflicting attribution никога не се третира като clean. | Да |
| D6E-AC07 | `QUARANTINED` и `pool_unsafe` имат отделни дефиниции, trigger-и, scope и recovery/reset transitions. | Да |
| D6E-AC08 | Ledger `close` е или изрично забранен, или има тесен и непротиворечив authorization/state contract; няма implicit close. | Да |
| D6E-AC09 | Stop/quarantine/recovery запазват outputs, evidence и lineage; cleanup е отделна човешка операция. | Да |
| D6E-AC10 | Evidence failure, persistence failure и непълна attribution имат определено fail-closed поведение и audit trail. | Да |
| D6E-AC11 | E2, BL recovery, pool lifecycle и ledger имат ясни input/output граници без дублиране на authority. | Да |
| D6E-AC12 | Stop/recovery правила не твърдят, че runtime е тестван; G1/G2 evidence е отделено от G0 criterion approval. | Да |

## 12. Отворени решения и липсващи параметри

| ID | OPEN въпрос | Защо е необходим |
|---|---|---|
| D6E-O01 | Кой е пълният trigger catalog и кои trigger-и са критични? | Без него auto-stop поведението е непълно |
| D6E-O02 | Какво точно означават K и W, какъв е counting scope/window и кои са стойностите? | Не може да се определи повторяемост или праг |
| D6E-O03 | Какъв е quarantine threshold и как се различава от `pool_unsafe` trigger? | Нужна е недвусмислена pool policy |
| D6E-O04 | Кои събития са per-UID, per-experiment, per-worker или pool-wide? | Избягва необосновано стесняване/разширяване на блокировката |
| D6E-O05 | Какви са точните stop states, retry limits, deadlines и terminal outcomes? | Нужен е bounded и измерим lifecycle |
| D6E-O06 | Кога stop failure/uncertain holder води до `pool_unsafe`? | Не трябва да се извежда от предположение |
| D6E-O07 | Как се обработват thread-level failure и failure на supervisor-а? | Нужни са конкретни ownership и fallback правила |
| D6E-O08 | Как се решава attribution failure и какъв е точният quarantine scope? | Няма безопасно автоматично решение без критерий |
| D6E-O09 | Ledger `close`: забрана или ограничено изключение? | Историческият конфликт остава нерешен |
| D6E-O10 | Кой е точният evidence catalog, persistence location, retention и integrity contract? | Запазването трябва да е проверимо, без нов source of truth |
| D6E-O11 | Как се разрешава reset/unquarantine и кой го одобрява? | Защита срещу автоматично връщане към работа |
| D6E-O12 | Как се съгласува D6E с D6.6b.p ACK/recovery и BL-1/BL-2? | Избягва противоречиви stop/recovery transitions |

## 13. Отделяне на G0 решения от по-късни доказателства

**G0:** дефиниране и изрично одобрение на trigger matrix, state transitions, K/W и quarantine semantics, attribution policy, ledger close policy и evidence preservation criteria.

**G1/G2:** реално доказване на поведението на stop механизмите, worker/thread failures, pool transitions, evidence persistence и негативни контроли според одобрените тестови планове и отделните разрешения.

T31–T33 са посочени в текущите материали като предложени/неизпълнени. Този документ не ги обявява за изпълнени, не определя техния точен runtime резултат и не разрешава изпълнението им.

## 14. Извън обхвата и забрани

Този документ не разрешава:

- Claude execution или sandbox implementation;
- команди, тестове или операции в Lab;
- DB/ledger промени или `ledger close`;
- `recover_uncertain`;
- process termination, SIGTERM/SIGKILL или host restart;
- systemd, root, UID, permissions, ACL, mount или kernel промени;
- cleanup/deletion на residual objects или evidence;
- T31–T33, E2 E3(b), AW-4 или H3 fault injection;
- Production операции;
- commit/push;
- Phase 1C-1.

## 15. Следващи документални стъпки

1. Съпоставка на D6E trigger catalog с авторитетните R16/R17 и G0-3 формулировки; историческо предложение не се приема автоматично.
2. Изясняване на K/W и quarantine semantics от точния източник; ако стойностите не са подкрепени, остават OPEN.
3. Решаване на Q8 срещу `close(aborted)` с единен ledger authorization/state contract.
4. Независим review на state transitions спрямо BL-1/BL-2, E2 и D6.6b.p.
5. Актуализация на G0 Register само след review; човешкото приемане остава отделно.

## Change / evidence log

- Създаден като документален D6.6b.e draft 0.1.
- Разделени са stop request, stop acknowledgement, unit stopped, holder termination proof, UID quarantine, `pool_unsafe` и ledger `close`.
- K/W, quarantine threshold, attribution policy, stop retry/deadline и reset условия не са измислени; остават OPEN.
- Историческото `close(aborted)` е оставено като нерешено предложение, не като прието изключение.
- Evidence preservation е отделено от cleanup.
- Не са изпълнявани команди, тестове, DB/Lab/runtime операции или промени.
- Не е дадено G0 approval или разрешение за техническа работа.
