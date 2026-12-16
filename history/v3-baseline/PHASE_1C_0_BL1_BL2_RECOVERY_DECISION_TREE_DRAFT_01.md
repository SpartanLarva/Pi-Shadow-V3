# Phase 1C-0 — BL-1 / BL-2 Recovery Decision Tree (DRAFT 0.1)

**Статус:** WORKING RECOVERY DESIGN — NOT APPROVED.  
**G0:** OPEN. **D6.6b:** NOT APPROVED.  
**Свързани документи:**
- `PHASE_1C_0_E2_BL_RECOVERY_D6E_ALIGNMENT_DRAFT_01.md`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_SURFACE_SPEC_DRAFT_01.md`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_01.md`
- синхронизираните M2 и G0-3 документи, историческите R23 и G0 decision package.

**Предназначение:** да формализира decision flow за BL-1 (BC / `CLOSE_INDETERMINATE` / L-STALL) и BL-2 (H3 остатък, D-state holder, termination и host restart). Това е документален дизайн. Не е изпълним recovery runbook, не е доказателство за runtime поведение и не разрешава никакви операции.

---

## 1. Човешки приети насоки срещу оставащи OPEN въпроси

Историческите източници съдържат изрични човешки позиции, които трябва да се запазят отделно от неприключените критерии:

| Област | Човешка позиция, подкрепена от историята | Какво остава OPEN |
|---|---|---|
| BL-1 / BC | Приета е логиката, че BC не трябва да се обещава, ако това изисква нарушение на INV-L4. Посоката е „без BC“, с приемане на `CLOSE_INDETERMINATE` / L-STALL като възможен остатък. | Точният state machine, timeout/report contract, stop conditions, operator workflow и proof criteria за възстановяване. |
| BL-2 / H3 | Прието е, че H3 може да остане неизмерен остатък за Phase 1C, предвид риска от device-level fault injection върху Lab, където V2 работи на същия хост. | Формалното описание на остатъчния риск, границите му и условията за евентуално бъдещо измерване извън текущия разрешен обхват. |
| D-state holder | Изрично е посочено, че операторът не може просто да изпълни `recover_uncertain`, ако операцията изисква същата L/ключалка, която старият holder може още да държи. | Кога е възможно operator recovery, кога е необходимо реално прекратяване, кога остава само host restart и как се доказва, че старият holder вече не може да пише. |

Тези човешки позиции не затварят BL-1/BL-2 recovery протокола и не са разрешение за техническо действие.

## 2. Термини и инварианти

### 2.1 Термини

- **Holder:** процес/изпълнение, което може да държи L и да пише в авторитетното състояние.
- **L-STALL:** състояние, при което нормалният progress/освобождаване на L е блокирано или не може да бъде потвърдено.
- **`CLOSE_INDETERMINATE`:** ограничено съобщаване към оркестратора, че не е известно дали записът ще се появи; това не е доказателство за успешно или неуспешно close.
- **D-state holder:** holder, който остава в непрекъсваем kernel sleep; историческите материали отбелязват, че SIGKILL не прекъсва такъв процес и това поведение не е измерено в Lab.
- **`recover_uncertain`:** операторска recovery операция, която може да изисква същата L; точният ѝ lock/state contract остава за дефиниране.
- **BC:** гаранция за завършване на close. За Phase 1C не трябва да се твърди BC, когато тя би изисквала нарушение на INV-L4.

### 2.2 Инварианти

1. **INV-L4:** забранено е автоматично счупване, „открадване“ или замяна на L, докато старият writer може да работи.
2. Fail-closed действията, които исторически са описани като допустими, са DENY, съобщаване на неопределеното състояние и уведомяване на оператора. Те не доказват смърт на holder.
3. Сигнал от supervisor, поредица timeout-и или `.uncertain` marker може да включи fail-closed, но никой от тях сам по себе си не доказва, че holder е мъртъв.
4. UID не се връща във `FREE`, докато е възможен стар writer или липсва приетото доказателство, че той вече не може да пише.
5. `CLOSE_INDETERMINATE` не е `CLOSED`, не е доказателство за успешен close и не е разрешение за recovery.
6. E2 `CLEAN_WITHIN_DECLARED_SCOPE` не доказва, че старият holder е приключил и не заменя BL recovery proof.
7. Няма автоматичен host restart. Той изисква отделна човешка преценка за V2 impact и изрично разрешение.
8. Не се извършва автоматично почистване на residual objects или evidence.

## 3. BL-1 — decision flow при L-STALL и indeterminate close

### 3.1 Поток

<CodeBlock language="mermaid" editable>
flowchart TD
    A["Close / holder progress cannot be confirmed"] --> B["Report CLOSE_INDETERMINATE"]
    B --> C["Enter fail-closed state"]
    C --> D["Broker denies new access"]
    C --> E["UID remains unavailable / QUARANTINED"]
    C --> F["Notify operator; preserve evidence"]
    D --> G{"Is old holder proven unable to write?"}
    E --> G
    F --> G
    G -- "No / unknown" --> H["Remain blocked; no L theft or replacement"]
    G -- "Yes, by an approved proof criterion" --> I["Operator recovery may be evaluated"]
    I --> J{"Can recover_uncertain safely acquire required L and satisfy state contract?"}
    J -- "No / unknown" --> H
    J -- "Yes, proven by approved criteria" --> K["Perform separately authorized recovery"]
    K --> L["Verify resulting ledger and pool lifecycle state"]
</CodeBlock>

Диаграмата е логическа рамка, не runbook. Критериите за преходите `G` и `J` още не са дефинирани и не могат да бъдат изпълнявани въз основа само на тази диаграма.

### 3.2 Установена последователност при indeterminate outcome

Историческият R23 описва следните елементи:

- ограничено съобщаване `CLOSE_INDETERMINATE` в рамките на отделен `D_report` бюджет; стойността/параметърът трябва да бъде потвърден спрямо авторитетната ревизия, преди да се използва като критерий;
- сигналите за блокиран holder са наблюдателни, а не доказателство за смърт;
- broker-ът преминава към DENY; няма read без L и няма cache според описаната посока;
- UID не се връща във `FREE`; unit-ът остава `QUARANTINED`; нови launch/resume не се стартират;
- автоматично не се нарушава INV-L4.

Това са исторически описани проектни правила. Този документ не удостоверява, че те са имплементирани или действат в runtime.

### 3.3 Какво означава „без BC“

За Phase 1C не се обещава, че close непременно ще завърши в ограничен срок, ако такова обещание би изисквало принудително нарушаване на L. Вместо това системата трябва да може да съобщи неопределеността и да остане fail-closed.

Необходимо е финално да се дефинират:
- точната разлика между `CLOSE_INDETERMINATE`, `L-STALL`, `CLOSED` и други ledger/pool състояния;
- кой компонент и при каква предпоставка издава `CLOSE_INDETERMINATE`;
- как се измерва и записва `D_report`;
- кога се повтарят наблюденията и кога се прекратяват опитите;
- как операторът получава сигнал и какво може/не може да направи;
- кои доказателства са необходими преди recovery.

Не се въвеждат нови timeout стойности тук.

## 4. BL-2 — decision flow за holder, termination и host restart

### 4.1 Recovery decision tree

<CodeBlock language="mermaid" editable>
flowchart TD
    A["UID / claim is uncertain; possible old holder"] --> B{"Is holder absence or inability to write proven?"}
    B -- "Yes, by approved proof" --> C["Evaluate operator recover_uncertain"]
    B -- "No / unknown" --> D{"Is holder in D-state or otherwise not terminable?"}
    D -- "No" --> E["Assess actual termination path under approved criteria"]
    D -- "Yes / cannot establish" --> F["Do not assume SIGKILL terminates holder"]
    E --> G{"Termination and no-write proof satisfied?"}
    G -- "Yes" --> C
    G -- "No / unknown" --> H["Remain QUARANTINED; no reuse"]
    F --> I{"Is host restart the only remaining recovery path?"}
    I -- "No / unknown" --> H
    I -- "Yes, supported by evidence" --> J["Prepare V2 impact assessment"]
    J --> K{"V2 impact reviewed and restart explicitly authorized?"}
    K -- "No" --> H
    K -- "Yes" --> L["Separately authorized host restart"]
    L --> M["Post-restart proof: old holder cannot write; reconcile ledger and pool"]
    M --> N{"Approved proof and lifecycle reconciliation pass?"}
    N -- "Yes" --> C
    N -- "No / unknown" --> H
    C --> O{"recover_uncertain can safely obtain required L and meets state contract?"}
    O -- "Yes" --> P["Separately authorized operator recovery"]
    O -- "No / unknown" --> H
</CodeBlock>

Нито един клон не е автоматично разрешение за termination, host restart или recovery. Всеки от тях изисква предварително одобрени предпоставки и отделно разрешение, когато операцията е рискова.

### 4.2 Recovery класове

| Клас | Предпоставка | Допустимо следващо решение | Stop condition |
|---|---|---|---|
| R0 — holder доказано не може да пише | Има приет proof criterion и доказателството е налично | Оценка дали `recover_uncertain` може безопасно да придобие L и да изпълни state contract | Ако proof-ът е непълен/невалиден или lock/state contract не е изпълнен — без recovery |
| R1 — holder съществува и може да бъде прекратен | Има определен и разрешен termination path | Операторът може да оцени termination според отделен runbook | Неуспешно/непотвърдено termination или липса на proof — UID остава недостъпен |
| R2 — D-state / неубиваем holder | Има доказателства за D-state или termination не може да бъде потвърден | Не се приема, че SIGKILL решава случая; оценява се дали host restart е единственият останал път | Без доказан V2 impact и изрично разрешение — няма host restart; UID остава недостъпен |
| R3 — host restart | Документиран е V2 impact; restart е единственият обоснован път; има човешко разрешение | Изпълнение само по отделно одобрен operational runbook | Ако след restart не може да се докаже, че старият writer не може да пише, UID остава недостъпен |
| R4 — recovery не може да бъде доказано | Няма достатъчно proof или има противоречиви наблюдения | Продължаващо fail-closed състояние и запазване на evidence | Няма timeout-based auto-release, няма force-unlock и няма reissue |

Таблицата умишлено не дефинира конкретни Linux команди, сигнали, systemd свойства или kernel критерии. Тези детайли не са установени от наличната документационна основа и изискват отделна техническа спецификация и по-късно разрешено доказване.

## 5. Proof contract — доказателство, че старият holder вече не може да пише

Това е централният незатворен въпрос. Не е достатъчно да се установи само, че:
- supervisor е изпратил сигнал;
- timeout е изтекъл;
- `.uncertain` marker съществува;
- unit е маркиран stopped;
- E2 не е намерил residual object в своя деклариран обхват;
- `recover_uncertain` е започнал или е върнал резултат без доказан lock/state contract.

Преди G0 approval трябва да бъде дефиниран proof contract, който най-малко посочва:

| Proof измерение | Необходима дефиниция | Статус |
|---|---|---|
| Holder identity | Как се идентифицира точно старият holder/invocation и връзката му с L/UID/claim | OPEN |
| Process/holder termination | Какво доказва действителното приключване, а не само заявено stop | OPEN |
| Write capability | Как се доказва, че старият holder няма отворен или друг път за продължаване на write | OPEN |
| L ownership | Как се доказва, че старият holder вече не държи/не може да използва L | OPEN |
| Ledger state | Как се реконструира и валидира авторитетното ledger състояние без загуба на исторически evidence | OPEN |
| Pool state | Как pool state се съгласува с ledger state, без да се създава втори authority | OPEN |
| Freshness / race | Как се изключва остаряло наблюдение или race между proof и recovery | OPEN |
| Evidence record | Какви сурови наблюдения, timestamp-и, идентификатори и конфигурация се запазват | OPEN |

Този документ не твърди, че има вече съществуващ механизъм, който покрива всички тези измерения.

## 6. `recover_uncertain` — предварителни условия и забранени допускания

### 6.1 Предварителни условия за бъдещо одобрение

Преди операцията да бъде включена в одобрен recovery runbook, трябва да има писмен договор за:

1. точните claim/ledger/pool състояния, в които операцията е допустима;
2. дали операцията придобива L и какво става, ако L е задържана от стар holder;
3. как се доказва, че старият holder вече не може да пише;
4. как се обработват повторни/частични/прекъснати recovery опити;
5. какво се записва в ledger и как се запазва предишното evidence;
6. как се предотвратява освобождаване на claim или повторно предоставяне на UID преди изпълнение на всички proof условия;
7. кой оператор има право да разреши операцията и какво се изисква за audit trail.

### 6.2 Забранени допускания

- Не приемай, че операторът може да вземе L от стар holder.
- Не приемай, че timeout означава holder death.
- Не приемай, че SIGKILL прекратява D-state процес.
- Не приемай, че `CLOSE_INDETERMINATE` означава ledger close.
- Не приемай, че `QUARANTINED` може да бъде премахнат само защото unit е спрян.
- Не приемай, че host restart е без последствия за V2.
- Не използвай E2 clean резултат като заместител на proof contract.
- Не допускай автоматичен force-unlock, lock stealing или UID reissue.

## 7. BL-2 / H3 — приет остатък и граница на доказателствата

Историческата човешка позиция допуска H3 да остане неизмерен остатък за Phase 1C, защото device-level fault injection върху Lab би изложил V2 средата на риск. Това трябва да бъде записано като **изрично ограничение на доказателствата**, не като PASS и не като доказана безопасност.

Предложена формулировка за G0 review:

> H3 не се измерва в текущия Lab, тъй като Lab хостът изпълнява V2 и device-level fault injection може да засегне тази среда. H3 остава неизмерен остатъчен риск за Phase 1C. Липсата на тест не се представя като PASS или като доказателство, че отказът не може да настъпи. Всяко бъдещо измерване изисква отделна оценка на риска, подходяща изолирана среда и изрично разрешение.

Тази формулировка е предложена за потвърждение в G0. Тя не разрешава тест с root или device-level fault injection.

## 8. Host restart — задължителен V2 impact gate

Host restart не е обикновена recovery стъпка. Преди да може да бъде включен като допустим път, трябва да бъдат описани:

- кои V2 services, processes, queues, databases, active jobs и незавършени операции могат да бъдат засегнати;
- какви са последствията от внезапно прекъсване спрямо контролирано спиране;
- какво evidence трябва да се запази преди restart;
- кой проверява V2 readiness след restart;
- как се доказва, че старият holder вече не може да пише;
- кой има право да разреши restart и при какви условия.

Този документ не съдържа актуален V2 inventory и не може да твърди, че impact е известен. D6.6b.g изисква отделен read-only inventory/impact анализ преди host permissions промени; той не се замества от тази recovery чернова.

## 9. Връзка с E2 и D6.6b.e

### 9.1 E2

- E2 открива residual objects в одобрената surface.
- Residual, incomplete, error, timeout или attribution uncertainty не се превръщат в clean.
- E2 не доказва holder death и не освобождава UID.
- Recovery proof е отделен от E2 scan result.

### 9.2 D6.6b.e

D6E трябва да използва recovery state machine, без да го дублира. По-специално, отделно трябва да бъдат решени:
- кои BL recovery събития задействат `QUARANTINED`;
- кога се достига `pool_unsafe`;
- K/W и quarantine thresholds;
- attribution failure;
- stop/freeze поведение при thread-level failure и неубиваем unit;
- допустимостта и authorization contract на ledger `close`;
- evidence/output catalog preservation.

Тази чернова не определя тези D6E правила и не разрешава `ledger close`.

## 10. Отворени решения и acceptance criteria

| ID | Решение/критерий | Необходимо за G0 | Статус |
|---|---|---|---|
| BL1-01 | Изрично приемане, че BC не се обещава при конфликт с INV-L4; `CLOSE_INDETERMINATE`/L-STALL са възможен остатък | Да | Посоката е човешки подкрепена; точният criterion остава за финално формулиране |
| BL1-02 | State/notification contract за `CLOSE_INDETERMINATE`, L-STALL и ledger/pool състоянията | Да | OPEN |
| BL1-03 | Stop conditions и операторски workflow без lock stealing/force-unlock | Да | OPEN |
| BL2-01 | H3 се записва като неизмерен остатък за Phase 1C; без root/device-level fault injection на текущия Lab | Да | Посоката е човешки подкрепена; формалното risk record остава |
| BL2-02 | Recovery decision tree за operator recovery / process termination / host restart | Да | Тази чернова предлага рамка; NOT APPROVED |
| BL2-03 | Proof contract за „старият holder вече не може да пише“ | Да | OPEN |
| BL2-04 | D-state branch и забрана да се приема SIGKILL като доказателство за termination | Да | Принципът е source-grounded; доказателственият метод е OPEN |
| BL2-05 | V2 impact criteria и authority за host restart | Да | OPEN; няма актуален inventory |
| BL2-06 | `recover_uncertain` lock/state/claim contract и поведение при заета L | Да | OPEN |
| BL2-07 | Evidence и audit record за recovery | Да | OPEN |

### 10.1 G0 acceptance rule

BL-1/BL-2 не могат да се маркират затворени само защото има диаграма или текст. G0 може да приеме критериите и остатъчните рискове; реалните доказателства за runtime и kernel/process поведение остават за съответните по-късни фази.

Нито един от следните елементи не се представя като изпълнен:
- реално прекратяване на D-state holder;
- proof, че стар holder вече не може да пише;
- host restart impact measurement;
- `recover_uncertain` изпълнение;
- H3 fault injection;
- E2/E3(b) runtime тест.

## 11. Следващи документални задачи

1. Review на този decision tree спрямо авторитетните G0-3/M2 и R23 източници.
2. Формулиране на точния BL1-01/BL1-02 criterion и отделяне на вече подкрепената човешка посока от параметрите, които остават OPEN.
3. Създаване на V2 Host Restart Impact Criteria — само документален критерий; реалният inventory изисква отделно разрешение.
4. Съгласуване на BL recovery state transitions с D6.6b.e, включително `pool_unsafe` и ledger close, без да се измислят прагове.
5. Независим review и изрично човешко приемане.

---

## 12. Извън обхвата и забрани

Този документ не разрешава:
- Claude execution;
- sandbox implementation;
- команди или тестове в Lab;
- `recover_uncertain` изпълнение;
- SIGTERM/SIGKILL или друга process termination;
- host restart;
- root/systemd/UID/permissions/ACL/mount промени;
- E2 E3(b), AW-4, T31–T33 или H3 тестове;
- ledger `close`;
- Production операции;
- commit/push или Phase 1C-1.

## Change / evidence log

- Създаден като документален recovery decision tree draft 0.1.
- Разделени са човешки подкрепените насоки и OPEN recovery criteria.
- BL-1 „без BC“ не е разширено до обещание за успешен close.
- BL-2/H3 е описан като неизмерен остатък, не PASS.
- D-state, `recover_uncertain`, termination и host restart са разграничени.
- Не са изпълнявани команди, тестове, DB/Lab/runtime операции или промени.
- Не е дадено G0 approval или разрешение за техническа работа.
