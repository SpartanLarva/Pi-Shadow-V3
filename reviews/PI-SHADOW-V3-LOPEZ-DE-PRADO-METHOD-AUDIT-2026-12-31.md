# Pi Shadow V3 — независим методологичен одит
## Рамка: изследователските принципи на Marcos López de Prado

**Дата:** 2026-12-31  
**Статус:** READ-ONLY SOURCE / DOCUMENT / EVIDENCE AUDIT — НЕ Е OWNER DECISION  
**Използван ref:** `decision/DL-070-evidence-based-adaptation`  
**Одитна рамка:** риск от backtest overfitting, множествен избор, времево изтичане, point-in-time коректност, икономическа реализуемост и проследимост на всеки опит.

> Това е независим одит, използващ публикувани методологични принципи на Marcos López de Prado и съавтори. Той не е извършен от него, не представлява негово мнение или одобрение и не го имитира. Одитът е ограничен до източниците, изброени по-долу; не е пълен ред-по-ред code audit на целия repository.

## 1. Кратко заключение

**Pi Shadow V3 има добра инженерна и научна основа, но все още не е завършена автономна система за откриване, потвърждаване и икономическа оценка на пазарни поведения.**

Системата вече има:
- реални data collectors и архивиране на пазарни източници;
- единна, хеширана observation territory и fail-closed проверки;
- реални експериментални протоколи, изчислителни скриптове и резултати;
- формализирани договори за access policy, Ledger v3 и PostgreSQL artifact publication;
- все по-строги транзакционни договори и source-level тестове за F4–F6.

Но най-важната научна верига все още не е доказана end-to-end:
**discovery → пълна история на селекцията → SPEC freeze → независимо потвърждение → валидна статистическа гаранция → икономическа оценка → стратегия.**

Затова настоящият статус е **research infrastructure under construction**, а не validated autonomous alpha-research engine и не trading system with proven positive expectancy.

## 2. Най-важни одитни констатации

### F-01 — Няма изпълним автономен S0–S7 research/confirmation workflow
**Тежест: CRITICAL — блокира твърдение за завършена автономна научна система.**

R14 проследява реалните изпълними пътища на EXP-0001 и EXP-0002 и установява, че няма имплементиран общ кандидатен scan, promotion, immutable SPEC freeze, пълна per-cycle history или отделен fresh confirmatory runner.

- EXP-0001: протоколът описва последващ период за проверка, но проследеният event builder и primary analysis използват discovery данните от януари–юни. Отделен изпълним verification runner не е намерен.
- EXP-0002/H1: event builder, primary analysis и a3 shift calibration използват един и същ discovery период януари–юли. Shift calibration не е независима бъдеща confirmation извадка.
- `research/` и `experiments/` съдържат само placeholder файлове; реалните текущи скриптове и резултати са в `protocols/`.

**Оценка:** наличните експерименти са полезни и реални, но не представляват автономния workflow, описан в Draft 09. Протоколен freeze или Git tag сам по себе си не е доказателство за работеща confirmation граница.

Източник: `reviews/V3-RESEARCH-ARCH-001-R14-SOURCE-DATAFLOW-TRACE.md`; `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_09.md`.

### F-02 — P1 е избран като посока, но валидният confirmatory p-value още не е доказан
**Тежест: CRITICAL — блокира статистическо потвърждение.**

DL-030 избира program-level T-FWER чрез alpha pre-allocation между циклите и Holm вътре във всеки цикъл. DL-031 допуска asymptotic conditional validity in probability, но изисква аргумент за conditional super-uniformity спрямо пълната pre-confirmation history.

Това условие още не е изпълнено:
- Draft 09 не избира конкретен p-value обект за P1 (N, C или друг).
- Валидността на N/C спрямо реалната зависимост и пълната адаптивна история остава NOT PROVEN / NOT VERIFIED.
- Наличните a1/a2/a3 shift diagnostics са емпирични диагностични конструкции, а не доказателство за conditional validity.
- Няма изпълним fresh confirmation поток, който да реализира растящ gap, freeze и отделен бъдещ период.

**Важно разграничение:** PBO/CSCV/CPCV и P1 T-FWER не са взаимозаменяеми. PBO оценява риска от избор на преобучен backtest сред множество конфигурации; P1 цели формална грешка от тип family-wise в адаптивна изследователска програма. И двете теми са важни, но една не замества другата.

Източници: DL-030, DL-031; Draft 09 §§4.4, 4.9, 10–11; R7–R14.

### F-03 — Registry v2 и role-aware access policy не са активният loader authorization path
**Тежест: HIGH — блокира безопасно role-separated guarded confirmation.**

Има добра основа:
- `registry_contract.py` дефинира строг v2 registration/revocation формат;
- `access_policy.py` е чиста fail-closed decision функция;
- тестовете покриват множество отрицателни случаи и role/source/period ограничения.

Но реалният `data_contract/loader.py` все още използва legacy registry пътя. R14 потвърждава, че loader не извиква `registry_contract` или `access_policy`; legacy пътят отказва записи със schema key, включително registry/v2. `attest()` е изрично тестова/in-process конструкция, а не security boundary. OS-authenticated broker по DL-055 не е реализиран.

DL-054–DL-057 определят целевия модел, но изрично не са сами по себе си разрешение за wiring/implementation.

**Положително:** observation territory остава отделна, реално използвана граница; access-policy липсата не отменя тази защита. Но role separation за нов guarded confirmation read не трябва да се приема за активна само защото чистите policy компоненти съществуват.

Източници: `data_contract/loader.py`, `registry_contract.py`, `access_policy.py`; `docs/V3_PHASE_1A_ACCESS_POLICY.md`; R14; DL-054–DL-057.

### F-04 — Пълната история на всички опити и адаптивни решения още не е интегрирана в работещ research pipeline
**Тежест: HIGH — риск за auditability и program-level multiplicity control.**

DL-032 отделя Research State Store за CYCLE/CELL/SPEC/ATTEMPT/OUTCOME от Ledger v3, който остава access/claim ledger. DL-033 избира PostgreSQL за metadata и отделни reusable file artifacts. R18 дефинира artifact identity/reuse contract.

Това е правилната архитектурна посока. Но source trace R14 установява, че текущите експерименти пазят историята фрагментирано — протоколи, Git версии, скриптове, run-info, event artifacts и резултати. Няма имплементиран общ CYCLE/CELL/SPEC/ATTEMPT/OUTCOME workflow, който да записва всеки разгледан кандидат, неприетите варианти, параметрите, пълната селекция и предишните confirmatory outcomes.

Наличният `ledger_v3.py` е access/claim ledger, а не research-result ledger. Не трябва да бъде разширяван неформално, за да запълни тази празнина.

Източници: DL-032–DL-034; R14; R15; R16; R18.

### F-05 — Point-in-time времевата семантика на източниците не е напълно заключена
**Тежест: HIGH — потенциален look-ahead/data-availability риск.**

`docs/V3_PHASE_1B_LEDGER.md` изрично посочва, че source semantics още не са кодирани: значението на `open_time`, `calc_time`, `timestamp`, event time спрямо availability time и интервалното подравняване трябва да бъдат доказани. Backbone specification също оставя реалните `event_time`, `exchange_time`, `received_time` и `availability_time` като отворен въпрос.

Това не доказва, че конкретен резултат е изтекъл във времето. Означава, че системата още няма универсално доказана гаранция, че всеки използван признак е бил наличен към точния момент на хипотетичното решение.

**Препоръка:** преди да се разширява discovery, да се затвори единен source-time/availability contract и да има тестове за look-ahead perturbation на всеки релевантен вход.

Източници: `docs/V3_PHASE_1B_LEDGER.md`; `docs/V3_BACKBONE_SPEC_DRAFT.md` §12; Draft 09 §5.5 / A-13.

### F-06 — Икономическите измервания са полезни, но още не са реалистичен модел на изпълнение
**Тежест: HIGH — блокира извод за tradable net expectancy.**

EXEC-1/EXEC-2 са добри предварително специфицирани измервания. Те ясно разграничават random-entry friction от сигнално обусловено изпълнение и маркират допусканията.

Но източникът е минутен quote summary:
- няма сурови bid/ask snapshots, сделки или пълна дълбочина;
- bid/ask се оценяват от `mid_last` и медианен spread;
- опашката на лимитната книга, cancel/replace и вътреминутната последователност не се моделират;
- maker fee 2 bps е допускане, а не проверена такса по реалната сметка;
- измерванията са ограничени до конкретен кратък период и режим.

Следователно тези резултати са подходящи за friction screening, не за доказателство за изпълнима стратегия. Backbone draft маркира strategy compiler, replay/backtest със същия код като live, economic candidate manager и dry executor като неимплементирани.

Източници: `protocols/EXEC_1_spec.md`; `protocols/EXEC_2_spec.md`; `docs/V3_BACKBONE_DRAFT.md`.

### F-07 — Има source-level несъответствие в обещанието за immutable collector файлове
**Тежест: MEDIUM — конкретен дефект за проверка.**

`collectors/vision_5m_download.py` и `collectors/vision_1d_download.py` описват, че никога не презаписват файлове. Но когато съществуващ ZIP/CHECKSUM чифт не съвпада с публикувания checksum, кодът записва временен файл и използва `os.replace(tmp, target)` върху вече съществуващия target.

Това е пряко несъответствие между документирования immutable/no-overwrite contract и изпълнимия код. Не е доказано, че този клон е бил задействан в реално изпълнение. Нужна е отделна bounded корекция/проверка, която запазва стария файл като evidence, вместо тихо да го заменя.

Източници: `collectors/vision_5m_download.py`, `collectors/vision_1d_download.py`.

### F-08 — F4/F5/F6 artifact-writer вертикалата е напреднала, но не е напълно runtime-доказана
**Тежест: HIGH за готовността на storage vertical slice.**

- F4: има source implementation и предходни Lab доказателства с ограничения; R58-R1 съобщава 88/88 при повторно изпълнение на същия persistent V3 cluster/database. Raw host captures не са налични в repository за независимо преизчисляване.
- F5: R59-C2 съобщава 99/99 Lab checks и независим source review PASS WITH LIMITATIONS; raw JSON/stdout остават host-only и reviewer не е повторил Lab/pytest.
- F6: R61 source review е PASS WITH LIMITATIONS; 24 нови теста са static source-level проверки. PostgreSQL parse, runtime, deferred-trigger interaction, live ACL и concurrency остават NOT VERIFIED. Следващата проверка е отделният Owner-gated NEXT_ACTIONS item 128.

В активния `sql/` има имплементации на F4, F5 и F6; това не е доказателство, че целият F1–F8 writer lifecycle или автономният research workflow е готов.

Източници: R58-R1, R59-C2 и R61 reports/reviews; `sql/rss_transition_artifact_attempt.sql`, `sql/rss_open_conflict.sql`, `sql/rss_release_conflict_hold.sql`; NEXT_ACTIONS #127–128.

### F-09 — DL-070 е правилен принцип, но адаптивното откриване на regime change още не е реализирано
**Тежест: MEDIUM — бъдеща capability gap, не дефект в текущия код.**

DL-070 вече изисква разграничаване на временни отклонения от структурна промяна. Draft 09 обаче изрично маркира надеждното откриване на regime/data-quality change и open-ended discovery като NOT PROVEN. В backbone draft C6/C7 (anomaly/change detection и липсващо представяне) са описани като неимплементирани.

Не трябва да добавяме автоматичен regime detector преди да има доказан базов research pipeline и критерии за това как сигналът за промяна се валидира, без да се превърне в нов източник на data snooping.

## 3. Силни страни, които трябва да се запазят

1. **Observation territory:** единна 910-symbol membership authority, immutable `frozenset`, pinned digest, strict parsing/canonicalization и fail-closed откази. Тестовете проверяват membership, manifest integrity и loader enforcement на synthetic fixtures.
2. **Data provenance:** Binance Vision архивите се сверяват с публикувани checksum-и; exchangeInfo snapshot-ът пази пълния raw response и SHA-256, без backfill претенции.
3. **Научна дисциплина:** предварителни протоколи, фиксирани variant families, Holm корекция, placebo/shift конструкции, power tables и запазване на нулеви резултати.
4. **Надеждност на Ledger v3:** строг формат, hash chain, flock/fsync append, uncertain-write recovery и race/crash тестове са описани и измерени в Phase 1B. Това е отделен access/claim компонент, не заместител на Research State Store.
5. **Artifact contract:** R18 и DL-034 дават ясни идентичности за artifact request/content/record, exact-match reuse, parent lineage, immutable terminal states и fencing.
6. **Production safety:** Human Approval остава единственият production gate; няма автоматичен deployment от research/validation/Factory/Shadow.

Тези качества са реален актив. Не трябва да се пренаписват или заменят само за да се създаде по-голяма архитектура.

## 4. Оценка по подсистеми

| Подсистема | Одитна оценка | Причина |
|---|---|---|
| Observation territory | **STRONG FOUNDATION** | Една authority, pin/hash, strict fail-closed code и synthetic tests |
| Data acquisition/provenance | **PARTIAL / GOOD BASE** | Архиви и checksums; историческа PIT/availability семантика не е напълно заключена |
| Experimental protocols | **PARTIAL / REAL WORK** | Има работещи отделни експерименти, но не общ autonomous lifecycle |
| Multiple-testing / confirmatory validity | **BLOCKED / NOT PROVEN** | P1 посока е приета, p-value validity и fresh confirmation липсват |
| Role-based data access | **DESIGN + PURE CODE; NOT WIRED** | v2 policy и broker не са активният loader path |
| Research State Store | **ARCHITECTURE SELECTED; PIPELINE NOT IMPLEMENTED** | PostgreSQL + separate artifacts са избрани; CYCLE/CELL/SPEC/ATTEMPT/OUTCOME lifecycle липсва в реалния workflow |
| Artifact publication | **PARTIAL IMPLEMENTATION** | F4/F5/F6 writers; runtime evidence varies by writer |
| Economic/execution evaluation | **DESCRIPTIVE ONLY** | Quote proxies, assumed maker fee, no full depth/queue/live-equivalent replay |
| Adaptive regime discovery | **NOT PROVEN** | DL-070 principle exists; C6/C7 not implemented |
| Production governance | **STRONG BOUNDARY** | Human Approval / approve.py gate remains explicit |

## 5. Приоритетни препоръки

### P0 — преди да наречем системата автономен research engine

1. **Затваряне на статистическата валидност на P1.** Изборът на p-value обект и доказателството за asymptotic conditional super-uniformity спрямо пълната pre-confirmation history трябва да са завършени преди fresh confirmation. Не заменяйте тази гаранция с обикновен holdout, PBO или simulation pass.
2. **Пълна CYCLE/CELL/SPEC/ATTEMPT/OUTCOME lineage.** Използвайте вече одобрената PostgreSQL Research State Store и R18 artifact identity contract; не разширявайте Ledger v3. Всеки опит, включително отхвърлените клетки и нулевите резултати, трябва да може да бъде възстановен.
3. **PIT / availability-time contract.** Заключете какво означава всеки timestamp и кога информацията реално е била достъпна. Добавете source-specific tests за look-ahead.
4. **Role-aware guarded access end-to-end.** Преди да се отваря нов confirmation data, свържете одобрената registry/v2 policy с trusted OS broker и loader според отделно разрешен scope. Не приемайте чистата policy функция за runtime security boundary.

### P1 — преди икономическо одобрение на кандидат

5. Надградете execution evidence от quote proxies към подходящи bid/ask/trade/depth данни, queue/fill модел и реални fee tiers, като запазите отделно измерено и допуснато.
6. Изградете replay/backtest път със същата семантика и кодови зависимости като бъдещото изпълнение; измервайте net expectancy, capacity, turnover, tail risk и sensitivity.
7. Проверете collector no-overwrite несъответствието и добавете тест, който доказва запазването на предишните байтове при checksum mismatch.

### P2 — след стабилен и измерим базов цикъл

8. Добавете C6/C7 regime/change detection и missing-representation discovery като предложения, не като автоматични промени в активната grammar. Всяко разширяване трябва да влиза в trial lineage и да минава през същия statistical control.
9. След завършване на повече независими стратегии/кандидати, използвайте PBO/CSCV или подходяща purged validation като допълнителен selection-overfitting diagnostic, без да ги представяте като заместител на P1.

## 6. Ограничения на този одит

- Извършен е read-only преглед на изброени source files, protocols, accepted decisions, reports и independent reviews.
- Не са изпълнявани pytest, SQL parse, PostgreSQL, Lab, runtime, collector downloads или market-data analysis.
- Не са четени guarded/holdout данни и не е правен Production достъп.
- Test counts и Lab outcomes са посочени като implementer-reported или review-recorded там, където reviewer не ги е повторил; не са представени като лично изпълнени проверки.
- Този документ не избира статистически метод, не променя архитектура/политика и не разрешава нови runtime/Lab/guarded-data действия.

## 7. Основни repository източници

- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_09.md` — PROPOSED, NOT APPROVED.
- `reviews/V3-RESEARCH-ARCH-001-R14-SOURCE-DATAFLOW-TRACE.md` — source-traced discovery/freeze/confirmation paths.
- `reviews/V3-RESEARCH-ARCH-001-R15-VERTICAL-SLICE-READINESS.md` — reuse/gap map.
- `reviews/V3-RESEARCH-ARCH-001-R16-RESEARCH-STORE-CONTRACT.md`, `R18-ARTIFACT-IDENTITY-COMPATIBILITY-CONTRACT.md`, `R20-PHYSICAL-RISK-CLOSURE.md`.
- `docs/V3_PHASE_1A_ACCESS_POLICY.md`, `docs/V3_PHASE_1B_LEDGER.md`.
- `data_contract/observation_territory.py`, `loader.py`, `registry_contract.py`, `access_policy.py`, `ledger_v3.py`, `ledger_store.py`.
- `protocols/EXP_0001_protocol.md`, `EXP_0002_H1_protocol.md`, `EXEC_1_spec.md`, `EXEC_2_spec.md` and their tracked results.
- `collectors/vision_5m_download.py`, `collectors/vision_1d_download.py`.
- `sql/rss_transition_artifact_attempt.sql`, `rss_open_conflict.sql`, `rss_release_conflict_hold.sql` and corresponding tests.
- `reviews/V3-RESEARCH-ARCH-001-R61-INDEPENDENT-REVIEW.md`; NEXT_ACTIONS #127–128.
- Owner decisions DL-018–DL-021, DL-030–DL-037, DL-044, DL-054–DL-057, DL-063–DL-070.

## 8. Външна методологична отправна точка

- Bailey, Borwein, López de Prado & Zhu, **The Probability of Backtest Overfitting**, Journal of Computational Finance (2017): https://www.risk.net/journal-of-computational-finance/2471206/the-probability-of-backtest-overfitting
- Marcos López de Prado, publications and research notes on PBO, CPCV and MinBTL: https://www.quantresearch.org/Publications.htm and https://quantresearch.org/Innovations.htm

**Финален извод:** Pi Shadow V3 не страда от липса на документация или от липса на инженерна дисциплина. Основният риск е разстоянието между вече добре описаните договори и цялостния изпълним, статистически валиден и point-in-time коректен research lifecycle. Следващата голяма крачка трябва да затвори тази верига, а не просто да добави още стратегии, тестове или архитектурни слоеве.
