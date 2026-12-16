# Phase 1C-0 — VERIFY-AT-LEASE E2-D09 Completion & Budget Proposal (DRAFT 0.5)

**Статус:** WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED.  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **D6.6b:** NOT APPROVED.  
**Обхват:** E2-D09 — completion contract, timeout/budget dimensions, bounded retry constraints и measurement plan.  
**Свързани документи:** canonical `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md`; `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_01.md`; `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_07.md`; `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_03.md` (latest terminology-refined supplementary proposal in the local archive).  
**Boundary:** документален design proposal. Не е implementation specification, executable benchmark protocol, Lab inventory или runtime evidence.

---

## 1. Цел и граници

E2-D09 трябва да определи как се доказва, че едно E2 observation run е приключило, как се различават нормално completion, непълно наблюдение и изчерпан времеви budget, и как се измерва operational cost преди човек да приеме конкретна граница.

Този proposal разделя три въпроса:

1. **Completion:** приключи ли observer обработката на целия одобрен mandatory scope и произведе ли терминален резултат за всеки задължителен class/subtype?
2. **Timeout/budget:** приключи ли run-ът в рамките на бъдещо изрично приетия budget?
3. **Operational cost:** какви измервания са нужни, за да се оцени цената на E2 без предварително измислени стойности?

Този документ НЕ:
- задава числова стойност за timeout, per-class limit, retry count, CPU/memory/I/O budget или допустим overhead;
- избира конкретни команди, API, библиотеки, scheduler или implementation;
- предполага точен declared scope, subtype inventory, namespace visibility или размер на Lab данните;
- разрешава Lab inventory, benchmark, тестове, sandbox или runtime изпълнение;
- избира overall-result precedence при едновременно настъпили условия;
- определя evidence persistence location, retention, owner или reviewer;
- променя per-class vocabulary или шестте E2 overall result classes;
- дава E2 lifecycle, ledger, cleanup, process termination или recovery authority.

Всички правила са PROPOSED до независимо review и изрично човешко приемане.

## 2. Source-grounded constraints

Следните ограничения произтичат от текущите E2 design materials:

1. `TIMEOUT` и `INCOMPLETE` са отделни предложени overall result classes; budget стойност и completion criterion все още не са приети.
2. Задължителните класове се определят само от изрично одобрения declared scope. Нерешен клас не може да бъде пропуснат мълчаливо.
3. Actual coverage трябва да бъде отчетена отделно от declared scope. Липса на находки не доказва пълнота.
4. Mandatory class/subtype с непълно, недостъпно или race-affected наблюдение не може да подкрепи `CLEAN_WITHIN_DECLARED_SCOPE`.
5. Retry, ако бъде приет, трябва да бъде ограничен; всеки опит и причината за него се записват. Изчерпан retry budget не може да се превърне в CLEAN. Не се допуска implicit/infinite retry loop.
6. E2 е read-only. Timeout или прекъсване не разрешава cleanup, termination, quarantine, ledger close, `FREE`/reissue или recovery.
7. Overall aggregation/precedence остава отделна OPEN точка. Този proposal не я решава.

## 3. Термини и разделени completion състояния

За да не се смесват завършването на наблюдението и доказателствената му пълнота, се предлагат следните разграничения:

### 3.1 Run execution completion

Observer е приключил текущия run: няма активна enumeration работа или автоматичен retry за този run и е записано защо изпълнението е приключило.

Това само по себе си НЕ означава, че всички задължителни класове са проверени успешно.

### 3.2 Per-class terminal accounting

За всеки mandatory class/subtype от одобрения declared scope run-ът трябва да произведе точно един terminal accounting record. Той съдържа или:
- отчетен per-class outcome от приетия vocabulary; или
- изричен terminal failure/absence record, ако outcome не може да бъде произведен поради observer interruption/failure.

Това е отчет за състоянието на обработката, а не нов result vocabulary. Предложеният per-class vocabulary остава в Per-Class Contract и не се променя тук. Terminal accounting не означава, че класът е проверен успешно.

### 3.3 Evidence completion

За всеки обработен class/subtype са налични минималните observation facts и references, необходими за review според одобрения evidence contract. Липсващ или неуспешно произведен evidence output се отчита като failure; не се предполага, че persistence е успешен.

Този proposal не избира persistence location или durability guarantee. HD-E2-07 остава OPEN.

### 3.4 Successful E2 completion

Предлага се successful completion да изисква едновременно:

- mandatory scope е фиксиран от одобрената версия на declared scope;
- за всеки mandatory class/subtype има terminal accounting record;
- всеки mandatory class/subtype има приетия complete per-class outcome; terminal failure/absence record не покрива това условие;
- actual coverage е изрично записана и покрива всеки mandatory scope item според приетия coverage contract;
- няма mandatory item, пропуснат мълчаливо;
- всеки class има записани completeness, race и visibility facts;
- run-level execution и evidence finalization са приключили в рамките на приетия end-to-end budget;
- изискуемите observation evidence outputs/references са произведени според отделно приетия evidence contract.

Successful completion НЕ означава CLEAN. Run може да е приключил успешно и да има `RESIDUAL_FOUND`, `ATTRIBUTION_UNCERTAIN` или друг overall result, ако всички задължителни класове са наблюдавани в пълния приет scope и evidence е произведено. `ATTRIBUTION_UNCERTAIN` е attribution classification и само по себе си не доказва непълно enumeration; то също не може да бъде представено като CLEAN. По същия начин име на overall result само по себе си не доказва дали enumeration/evidence completion е постигнато. Връзката между overall result combinations и completion status остава част от OPEN aggregation design / HD-E2-05.

Ако един или повече mandatory classes имат само terminal failure/absence record, или не покриват приетия complete per-class outcome, run-ът не покрива successful-completion criterion, дори ако observer процесът е спрял нормално.

## 4. Timeout и budget model — proposal

### 4.1 End-to-end run deadline

Предлага се един общ end-to-end wall-clock budget за E2 run, измерван от ясно определен start boundary до terminal run outcome.

Предлага се end boundary да бъде след завършване на evidence finalization за run-а, а не след приключване само на enumeration. Така общият budget обхваща целия път до terminal outcome с необходимите observation evidence outputs/references. Ако evidence finalization не успее или не приключи преди deadline, run-ът не покрива successful-completion criterion.

Точният start boundary, включително дали scope loading/initialization са вътре, и точният end boundary/shutdown contract трябва да бъдат фиксирани в бъдещия executable contract. Не се предполага, че persistence/durability е решен — HD-E2-07 остава OPEN.

Не се задава числова стойност. Тя изисква измервания и HD-E2-04 acceptance.

### 4.2 Optional diagnostic sub-budgets

Per-class или phase-level budgets могат да бъдат разгледани само ако measurement покаже, че са нужни за диагностика или bounded progress.

Те не трябва:
- да създават втори, противоречив total deadline;
- да позволяват mandatory class да бъде пропуснат;
- да превръщат изчерпан sub-budget в успешно проверен клас;
- да рестартират end-to-end clock или да заобикалят total deadline.

До отделно обосновано решение основният кандидат за приемане е един end-to-end deadline; per-class лимити остават optional design question, а не предварително приета необходимост.

### 4.3 Budget exhaustion

Ако приетият end-to-end deadline бъде достигнат преди успешното completion:

- observer трябва да прекрати само собствената си текуща E2 observation работа по предварително дефиниран безопасен stop path; това не означава signal, stop или termination на наблюдаван process/holder;
- вече събраните observation facts се запазват, доколкото одобреният evidence contract позволява;
- незавършените mandatory класове не се маркират като complete;
- изчерпването се отчита като timeout condition;
- не се стартира нов run или безкраен retry автоматично;
- не се изпълнява cleanup или lifecycle transition.

Точният overall result при едновременно timeout и други findings остава в aggregation proposal / HD-E2-05. Тук не се задава precedence.

### 4.4 Distinguishing TIMEOUT from INCOMPLETE

Предлага се следното концептуално разграничение, без да се определя окончателно mapping при комбинирани условия:

- **TIMEOUT condition:** приетият времеви budget е изчерпан преди run completion.
- **INCOMPLETE condition:** mandatory scope не е проверен докрай по причина, която не е просто изчерпване на приетия времеви budget — например visibility gap, permission failure, enumeration interruption или unresolved race.

Едно изпълнение може да съдържа и двете фактически измерения: например mandatory class е непълен, а след това end-to-end deadline е достигнат. Кой overall result се избира при такова съвпадение не се решава тук; всички факти трябва да останат в evidence.

## 5. Retry и progress constraints

Този proposal не въвежда retry като задължителен механизъм.

Ако бъде приет retry за определен failure class:

1. Той трябва да има предварително определен краен лимит или ясно ограничено условие за повторение.
2. Всеки опит получава отделна идентичност/sequence и записва причина, start/end и outcome.
3. Retry остава в рамките на същия end-to-end deadline; не рестартира и не удължава общия budget.
4. Първоначалният failure/race/visibility факт не се заличава от по-късен опит.
5. Retry не може да промени наблюдавания обект или lifecycle state.
6. Изчерпването на retry allowance оставя класа non-clean/non-complete според приетата класификация.
7. Няма безкраен retry, silent retry или повторно обработване без доказуема причина.

Броят опити, retry eligibility по failure type и backoff policy остават OPEN. Те не се задават без measurement и review.

## 6. Operational-cost measurement plan

Целта на измерването е да предостави данни за човешко решение HD-E2-04, а не да избере бюджета автоматично.

### 6.1 Preconditions before measurement

Преди benchmark трябва да са налични и независимо прегледани:

- одобреният mandatory declared scope и точните scope item IDs;
- per-class/subtype enumeration methods и completion semantics;
- known visibility/permission boundaries;
- evidence output contract и измерим start/end boundary;
- представителни workload/scope характеристики, без да се предполага, че те вече са известни;
- отделно разрешение за съответния read-only inventory/benchmark в конкретната среда.

Без тези предпоставки измерването не може да докаже completion или да обоснове timeout за реалния scope.

### 6.2 Measurements to collect

За всеки benchmark run се предлага да се измерват:

| Dimension | Измерване | Защо е необходимо |
|---|---|---|
| End-to-end latency | Wall-clock duration от приетия start до terminal outcome | Основа за total deadline |
| Per-class duration | Време за всеки mandatory class/subtype | Открива скъпи/нестабилни класове; не задава автоматично per-class timeout |
| CPU cost | CPU time и/или utilization през run-а | Оценка на натоварването върху host |
| Memory cost | Peak и representative memory footprint | Оценка на memory pressure |
| I/O cost | Read/metadata operation volume и latency, ако методът ги прави измерими | Оценка на filesystem/metadata overhead |
| Scope size | Брой/обем реално разгледани entries/objects по class | Контекст за сравнимост на run-овете |
| Coverage | Declared items срещу actual coverage по class | Доказва дали измерването е валидно за одобрения scope |
| Retry/failure | Брой опити, причини, race/permission/visibility failures | Не допуска бавните/неуспешни run-ове да изчезнат от анализа |
| Evidence finalization | Време и успех/неуспех за evidence output | Разграничава scan cost от completion/evidence cost |

Не се допуска средна стойност да скрива непълни run-ове, timeout-и или visibility failures.

### 6.3 Benchmark coverage

След приемане на scope и method, benchmark design трябва да покрие поне:

- нормален представителен scope;
- голям, но валиден scope в рамките на одобрената surface;
- валидни случаи с обекти/находки, ако са налични и могат да бъдат използвани безопасно;
- permission/visibility failure controls;
- race/interruption cases, които могат да бъдат тествани без да се променят production или чужди обекти;
- evidence finalization success/failure;
- повторяемост при съпоставими условия.

Това е списък с необходими категории за бъдещ benchmark design, не разрешение за създаване на обекти, fault injection или изпълнение в Lab. Реалните тестови fixtures и среда изискват отделно одобрение.

### 6.4 Analysis rules

Benchmark report трябва да показва отделно:

- брой общо започнати run-ове и честота на всяко от шестте предложени E2 overall result conditions: `CLEAN_WITHIN_DECLARED_SCOPE`, `RESIDUAL_FOUND`, `INCOMPLETE`, `ERROR`, `TIMEOUT` и `ATTRIBUTION_UNCERTAIN`;
- per-run observation facts и всички едновременно настъпили result conditions; докато aggregation/precedence не бъде прието, benchmark-ът не налага единствен overall label при конфликтни условия;
- след приемане на aggregation rule — отделна distribution на присвоените overall results според точната версия на това правило;
- execution-completion status отделно от overall result classification, така че terminalized-but-incomplete run да не се брои като successful completion;
- latency distribution, не само средна стойност;
- per-class duration distribution;
- CPU/memory/I/O измервания;
- coverage и scope-size контекст;
- retry counts и failure reasons;
- evidence finalization failures;
- изключени run-ове и точната причина за изключването.

Неуспешните run-ове остават в dataset-а и се отчитат. Те не се изключват само защото са „outliers“. Ако workload-овете не са сравними, това се отбелязва вместо да се смесват.

## 7. Предложен acceptance contract за E2-D09

E2-D09 може да бъде предложен за G0 acceptance review едва когато документите дефинират:

1. **Completion boundary:** точни start/end boundaries и условия за run execution completion.
2. **Mandatory-scope closure:** terminal outcome за всеки mandatory class/subtype от одобрения declared scope; без silent omission.
3. **Coverage evidence:** actual coverage е съпоставена с всички mandatory scope items.
4. **Failure preservation:** incomplete, visibility, race, interruption и evidence-output failures остават видими и не могат да подкрепят CLEAN.
5. **Timeout semantics:** еднозначно измерване на end-to-end elapsed time и поведение при изчерпан приет budget.
6. **Bounded retry:** ако retry бъде приет, има краен лимит, audit trail и общ deadline; без infinite/implicit retry.
7. **Operational-cost evidence:** benchmark report включва latency, per-class cost, CPU, memory, I/O, scope size, coverage, retries и failures.
8. **Human acceptance:** конкретните timeout/budget и допустимият operational cost се приемат изрично от Emo по HD-E2-04 след преглед на измерванията.
9. **No authority expansion:** D09 не дава E2 lifecycle/ledger/cleanup/termination authority и не променя шестте overall results.

Предложеният критерий не приема числова стойност и не затваря E2-D09 сам по себе си.

## 8. OPEN decisions и зависимости

| ID / тема | Състояние след този proposal |
|---|---|
| E2-D09 completion semantics | Предложени са разделени completion измерения и критерии; изисква независим review |
| End-to-end timeout value | OPEN — изисква benchmark evidence и HD-E2-04 |
| CPU/memory/I/O/latency envelope | OPEN — изисква benchmark evidence и HD-E2-04 |
| Per-class sub-budgets | OPEN — optional; необходимостта трябва да бъде обоснована |
| Retry count / eligibility / backoff | OPEN — не се приема автоматично |
| Start/end boundary | PROPOSED concept; exact executable boundary остава за design review |
| TIMEOUT vs INCOMPLETE in combined cases | OPEN — aggregation/precedence proposal и HD-E2-05 |
| Evidence persistence/finalization contract | OPEN — cross-cutting evidence item / HD-E2-07 |
| Exact scope and representative workload | OPEN — зависи от E2-D01…D03/D11 и отделно разрешена inventory |
| Lab benchmark / runtime evidence | NOT EXECUTED; изисква отделно изрично разрешение |

## 9. Независим review checklist

- [ ] Completion не се смесва с CLEAN или липса на findings.
- [ ] Всеки mandatory scope item има terminal accounting; няма silent omission.
- [ ] Actual coverage се сравнява с declared scope.
- [ ] TIMEOUT и INCOMPLETE са разграничени като фактически условия без неприет precedence.
- [ ] Retry е bounded, audit-able и включен в общия deadline; няма infinite loop.
- [ ] Timeout не води до CLEAN, FREE/reissue или lifecycle действие.
- [ ] Measurement включва latency distribution и operational cost, а не само средно време.
- [ ] Неуспешните/timeout run-ове не се изхвърлят от benchmark анализа.
- [ ] Не са измислени числови стойности или Lab capabilities.
- [ ] Няма implementation, Lab inventory, benchmark или fault-injection permission.
- [ ] HD-E2-04 и HD-E2-05 остават човешки решения; HD-E2-07 остава отделно.
- [ ] Няма противоречие с canonical E2 Design Spec и Per-Class Contract.

## 10. Статус и ограничения

- Този документ е WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED.
- E2-D09 остава OPEN; предложението не затваря критерия.
- HD-E2-04 и HD-E2-05 остават OPEN; не се попълват човешки решения.
- E2-D01…D03/D11 inventory-dependent scope остава отделна зависимост.
- Overall-result aggregation, evidence schema/persistence и downstream lifecycle authority остават OPEN.
- G0-VAL-E2 остава OPEN; G0 остава OPEN; D6.6b остава NOT APPROVED.
- Не е извършвана Lab/DB/runtime inventory, benchmark, команда, тест, code change или operational action.
- Не е дадено разрешение за Claude execution, sandbox implementation, E2/E3(b), AW-4, Lab inventory, permissions/mount/systemd/root действия, Production, commit/push или Phase 1C-1.

**Заключение:** предложението дефинира какво трябва да означава completion, как да се измерва и ограничава времето и как да се събере operational-cost evidence. То умишлено не избира числов budget или retry стойности без реални измервания и човешко приемане. Това е документален напредък, не runtime доказателство и не G0 closure.

## 11. Draft 0.2 change log — focused independent review corrections

Draft 0.2 incorporates the following documentary corrections after review against the canonical E2 Design Specification, Per-Class Contract Draft 0.2, Human Decision Sheet Draft 0.1 and Register Draft 0.7:

1. **Completion semantics:** separates terminal accounting for every mandatory class from successful per-class completion. A terminal failure/absence record proves that the run accounted for the class; it does not prove that the class was successfully checked.
2. **Evidence finalization boundary:** proposes that the end-to-end budget end only after required evidence finalization, not immediately after enumeration. Exact start boundary and persistence/durability remain OPEN.
3. **Six-result benchmark accounting:** requires benchmark reporting to count all six proposed E2 overall result classes and to report execution-completion status separately from result classification. A terminalized-but-incomplete run cannot be counted as successful completion.
4. **Classification/completion separation:** clarifies that `ATTRIBUTION_UNCERTAIN` is not, by itself, proof of incomplete enumeration. A fully observed run may produce an attribution-uncertain result; it is still not CLEAN. The mapping between overall-result combinations and completion status remains OPEN under aggregation/HD-E2-05.
5. **Source reference hygiene:** removes the unverified reference to a separate local Per-Class Contract Draft 0.3; the cited review target is the actual Project Draft 0.2.

No numeric timeout/retry value, implementation method, Lab capability, exact scope, overall-result precedence, evidence persistence location, downstream owner or operational policy is selected. E2-D09 and HD-E2-04/05/07 remain OPEN. G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED. No execution authority is implied.


## 12. Draft 0.3 change log — completion/classification separation

Draft 0.3 makes one additional semantic correction found during the focused consistency check:

- `ATTRIBUTION_UNCERTAIN` is an attribution classification, not automatic evidence that enumeration was incomplete. A run can have complete declared-scope observation and finalized evidence while its overall attribution result remains uncertain.
- Successful observation completion is therefore evaluated from mandatory-scope coverage, per-class completeness/race/visibility facts and evidence finalization, not inferred from the name of the overall result.
- The relationship between completion status and combinations of the six overall results remains OPEN for the separate aggregation proposal / HD-E2-05. No precedence or mapping is introduced.

No other scope, authority, acceptance status or execution permission changes.


## 13. Draft 0.4 change log — aggregation-safe benchmark reporting

Draft 0.4 clarifies benchmark reporting while overall-result aggregation/precedence remains OPEN:

- Before an aggregation rule is accepted, benchmark evidence must preserve per-run observations and all co-occurring result conditions; it must not force a single overall label where multiple conditions apply.
- Once an aggregation rule is accepted, a separate overall-result distribution may be calculated against that exact rule/version.
- This preserves the six proposed result classes without pre-empting HD-E2-05 or introducing an implicit precedence rule.

No other status, scope, authority or execution permission changes.


## 14. Draft 0.5 change log — current source alignment

Draft 0.5 makes a source-reference update only:

- The current supplementary per-class review reference is updated from Draft 0.2 to Draft 0.3. Draft 0.3 clarifies that `target_relation` means an evidence-established UID/ownership/attribution relation, while namespace visibility is recorded separately as observation scope and is not attribution evidence.
- A focused ChatGPT documentary alignment pass compared Draft 0.4's completion/accounting distinctions, attribution-vs-completeness treatment, end-to-end budget/evidence-finalization boundary, bounded retry constraints, aggregation-safe reporting and read-only authority boundary against Per-Class Contract Draft 0.3, the canonical E2 Design Specification Draft 0.1, Human Decision Sheet Draft 0.1 and Register Draft 0.7. No material contradiction was found in that reviewed scope.
- This was a ChatGPT consistency review, not an independent reviewer sign-off. The independent review requirement and explicit human acceptance remain outstanding.
- No completion semantics, budget value, retry value, result mapping, scope, authority, decision status or execution permission is changed. E2-D09, HD-E2-04/05/07, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED.
