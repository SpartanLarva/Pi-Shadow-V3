# Pi Shadow V3: гръбнак. Архитектурна спецификация (ЧЕРНОВА)

**Статус:** архитектурна спецификация. Не е одобрение за Phase 0, реализация, DB промени или deployment. Не доказва, че `loader.py` вече налага описаните ограничения; това се проверява отделно в Phase 0. Записана като чернова на 2026-12-08 след изрично разрешение на Emo. Старата чернова `V3_BACKBONE_DRAFT.md` (7 групи) остава непроменена.

## 1. Рамка

9 области, 12 компонента, 30 workers, междусекторни способности K01, K02, L01, X01, по-късна фаза A02 и A03. Четирите нива (области, workers, компоненти, инвентар) не се сливат в една таблица.

Области: Market Data, Market Intelligence, Discovery Engine, Hypothesis Lab, Scientific Validation, Strategy & Economic Lab, Bot Factory, Candidate Review, Human Approval → Dry Run.

## 2. Компоненти

| № | Компонент | Workers | Бележка |
|---|---|---|---|
| 1 | Data Collector | D01–D03 | |
| 2 | Data Quality | D04 (+ C7 диагностика) | |
| 3 | Point-in-Time & Universe | | Налага достъпа при предоставянето на данните, по идентичност, експеримент и роля на периода. |
| 4 | Feature Engine | M01–M04 | Един собственик, четири модула. Не генерира твърдения и не оценява икономика. |
| 5 | Discovery Engine | R01–R04 | |
| 6 | Protocol Builder | H01–H03 | |
| 7 | Calibration & Null Models | механизми K01, K02 | |
| 8 | Scientific Validator | V01–V03 | Контролира Validation Holdout и Final Confirmation. |
| 9 | Economic Evaluator | E04, E05 | Оценява замразен StrategySpec vN. Evaluation път. |
| 10 | Candidate & Approval | C01, C02, A01 | |
| 11 | Bot Factory | F01, F02 | Компилира и пакетира; отговаря за Conformance. Има право на технически отказ при компилиране (COMPILE_REJECTED). Без икономическа селекция; не поправя стратегията тихомълком и не променя параметри. |
| 12 | Strategy Research | E01–E03 | Създава неизменяем StrategySpec vN. Development път. |

## 3. Междусекторни способности

| ID | Способност | Отговорност |
|---|---|---|
| K01 | Method Calibrator | Калибрира версия на метод (механизъм на №7). |
| K02 | Null Model Library | Версионирани null модели и доказателства за калибрацията им (механизъм на №7). |
| L01 | Experiment Ledger | Експерименти, бюджети, версии, достъп, разрешени и отказани заявки, причини за откази. |
| X01 | Behavior Catalog | Положителни, отрицателни и inconclusive резултати. |

## 4. Верига

```
Collector → Quality → PIT → Feature Engine → Discovery → Protocol Builder
   (Calibration #7 = врата за метода)
→ Validator [Validation Holdout] → Validated Behavior (X01)
→ Strategy Research (само Strategy Development) → StrategySpec vN замразен
→ Bot Factory: Compile
      ├─ COMPILE_REJECTED → край за тази версия (няма artifact, няма hash на artifact)
      └─ ARTIFACT_CREATED
→ Conformance (№11): точен spec ↔ artifact
      ├─ CONFORMANCE_FAILED → край за тази двойка
      └─ CONFORMANCE_PASSED
→ Economic Evaluator [Economic Evaluation, замразен StrategySpec vN, веднъж за версия]
→ Final Confirmation (№8): точната двойка spec + artifact
→ Candidate Assembler → Candidate Evaluator → Human Approval
→ (по-късно) Dry Run → Reality Monitor
```

Икономическият резултат принадлежи на StrategySpec vN, не на artifact. Това е валидно само защото Conformance доказва, че artifact-ът изпълнява точно този spec. Кандидатът е свързан с двойката *StrategySpec hash + Factory artifact hash*. Economic Evaluation се стартира само от CONFORMANCE_PASSED.

## 5. Factory, Conformance и Final Confirmation

**Strategy Development** е отделен период с конкретна роля, върху който №12 има право да оптимизира. Не е независим holdout. №11 го ползва само за Conformance, без право на оптимизация, подбор на параметри или промяна на StrategySpec.

**Два различни отказа:**

| Случай | Събитие | Има ли artifact hash | Примери | Субект на записа |
|---|---|---|---|---|
| A | Compile отказ → COMPILE_REJECTED | Не | неподдържан вход; несъвместим интерфейс; невъзможност да се компилира зададената логика | StrategySpec hash |
| B | Conformance отказ → CONFORMANCE_FAILED | Да | различен сигнал; различно позициониране; неправилно изпълнение на правилата за вход и изход | двойката spec hash + artifact hash |

И в двата случая StrategySpec остава неизменен, Economic Evaluation не се стартира, а причината се записва в Ledger. Factory не може да поправя стратегията тихомълком или да променя параметри. Промяна на spec-а минава само през Strategy Research като нова версия.

**Conformance** проверява сигналите, входовете и изходите, позиционирането, размера на позицията, времевата семантика и изпълнението на правилата за вход и изход. Сравнението е възпроизводимо и записано в Ledger. Данни: синтетични фикстури (задължително) и по нужда Strategy Development като допълнителен реален replay; никога Validation Holdout, Economic Evaluation или Final Confirmation. Синтетичните тестове сравняват резултата с предварително зададени очаквания за вход → сигнал → позиция → изход. Това е техническа проверка, не ново научно доказателство.

**Final Confirmation** (№8): запазва ли се поведението на точната двойка върху независимия набор. Стартира само от CONFORMANCE_PASSED.

**Идентичност и наследяване:** артефактът е нов обект, щом hash-ът му се промени. Новият artifact започва със Compile и нов Conformance; старите резултати остават в Ledger, но не се наследяват.

## 6. Статуси

- **Метод:** UNCALIBRATED → CALIBRATION_FAILED | CALIBRATED. Нова версия на метода се връща към UNCALIBRATED.
- **Твърдение:** PROPOSED → REGISTERED → VALIDATION_ELIGIBLE → VALIDATED | REJECTED | INCONCLUSIVE. Отхвърлено твърдение не получава икономическа оценка.
- **Жизнен цикъл на StrategySpec и artifact:**

| Събитие | Статус | Субект |
|---|---|---|
| Spec замразен | SPEC_FROZEN | StrategySpec hash |
| Compile неуспешен | COMPILE_REJECTED | StrategySpec hash |
| Compile успешен | ARTIFACT_CREATED | двойка |
| Conformance неуспешен | CONFORMANCE_FAILED | двойка |
| Conformance успешен | CONFORMANCE_PASSED | двойка |
| Final Confirmation успешен | FINAL_CONFIRMED | двойка |
| Final Confirmation неуспешен | FINAL_REJECTED | двойка |

`SPEC_FROZEN` е началното състояние, добавено за пълнота. FINAL_CONFIRMED е валиден само за точната hash двойка. Ledger пази точната причина за всеки отказ.

## 7. Периоди и достъп

| Роля | Предназначение | След употреба |
|---|---|---|
| Discovery | Откриване | |
| Validation Holdout | Проверка на научното твърдение | Изразходван |
| Strategy Development | Избор на стратегия и параметри (не е независим holdout) | |
| Economic Evaluation | Независима оценка на замразен spec | Изразходван за версията |
| Final Confirmation | Финална проверка на двойката spec + artifact | Изразходван |

| Компонент | Discovery | Val. Holdout | Strategy Dev | Econ. Eval | Final Conf. |
|---|---|---|---|---|---|
| 5 Discovery | ✔ | ✖ | ✖ | ✖ | ✖ |
| 7 Calibration | синтетични | ✖ | ✖ | ✖ | ✖ |
| 8 Validator | ✔ | ✔ | ✖ | ✖ | ✔ |
| 12 Strategy Research | ✖ | ✖ | ✔ | ✖ | ✖ |
| 9 Economic Evaluator | ✖ | ✖ | ✖ | ✔ | ✖ |
| 11 Bot Factory | ✖ | ✖ | ✔ само за Conformance | ✖ | ✖ |
| 10 Candidate & Approval | само резултати | само резултати | само резултати | само резултати | само резултати |

Използван набор не може да се представя като независим за следващ експеримент. №12 и №9 нямат достъп до Validation Holdout и Final Confirmation.

## 8. Икономически модел в два входни пътя

- **Общо ядро:** чиста изчислителна логика, без собствен достъп до данни.
- **Development път:** идентичност №12, период Strategy Development. **Evaluation път:** идентичност №9, период Economic Evaluation, веднъж за версия на spec.
- **Налагане:** №3, при предоставянето на данните, преди те да достигнат ядрото. Не е нов компонент, а изискване към №3 и платформената инфраструктура.

Договорът гарантира:
1. Само контролираният входен път може да предоставя данни на съответния компонент.
2. Компонентите нямат директен достъп до зареждане на произволни периоди.
3. Идентичността на компонента не се приема от параметър, подаден от самия него.
4. Ограниченията се налагат преди данните да достигнат ядрото.

Отрицателни тестове (автоматизирани regression tests, записани в L01):
- №12 иска Economic Evaluation → отказ.
- №9 иска Strategy Development → отказ (доколкото договорът не му го разрешава).
- №12 и №9 искат Validation Holdout и Final Confirmation → отказ.
- Директен обход: опит на №12 да извика ядрото с данни от Economic Evaluation, получени по друг път, трябва да е невъзможен или засечен и отказан.

Спецификацията не доказва, че обходът е невъзможен. Това изисква техническа проверка на изолацията (права на процеси и файлове) в Phase 0.

## 9. Икономическа обратна връзка

1. №12 прави итерации само в Strategy Development.
2. Икономическият модел служи за изследователска обратна връзка само върху данни от Strategy Development.
3. След замразяване на StrategySpec vN: Compile, Conformance, после Economic Evaluation върху независимия период. COMPILE_REJECTED и CONFORMANCE_FAILED спират веригата преди Economic Evaluation.
4. Резултатът не се връща за оптимизация на същия период.
5. Промяна след оценката = нова версия и нов независим оценъчен период. Промяна, породена от COMPILE_REJECTED или CONFORMANCE_FAILED преди Economic Evaluation, връща към Strategy Development и не изразходва оценъчен период.
6. Final Confirmation остава заключен до финалната проверка.

## 10. Ограничение при quotes

Не се решава архитектурно (Phase 0). Quotes са от 2026-11-11; по-рано няма измерен спред. Компонент без реално измерване се маркира **ASSUMED**, не **MEASURED**. Липсващите quotes не се запълват с предполагаеми стойности.

## 11. Инвентар (отчетен snapshot от 2026-12-08, не независимо проверено състояние)

| Категория | Какво |
|---|---|
| V3_IMPLEMENTATION | таймер `v3-exchangeinfo`; `collectors/`, `data_contract/loader.py`, `registry/`, `protocols/`, `audits/` |
| V2_LEGACY_RUNTIME | collector, collector-5m, liquidations-ws, shadow-collector, discovery, observation, dashboard, feature-builder.timer, quotes-ws |
| INSTALLED_INACTIVE | 20 V2 worker units, 14 `freqtrade_*`, `pishadow-workers` (placeholder) |
| SHARED_DATA_SOURCE | `raw/` 9,3 GB: ohlcv_5m, funding, mark_index, open_interest, long_short, liquidations, whale, quotes_1m |
| EXTERNAL_DEPENDENCY | Binance REST/WS, Vision, Freqtrade |
| NOT_IMPLEMENTED | №5–12 като V3 способности, K01, K02, L01, X01, A02, A03 |

V2 derived features не са V3 evidence. V2 данни се четат само през V3 data-access слоя и PIT контрол.

## 12. Отворени въпроси (за Phase 0)

1. Реалните времеви полета на колекторите (`event_time`, `exchange_time`, `received_time`, `availability_time`).
2. Методология на бюджета: какво точно се брои, без числа.
3. Собственост на `quotes-ws`: остава V2 услуга до отделно решение.
4. Политика при изчерпване на независимите периоди (времеви прозорци, последователни версии, повторна употреба на изразходвани периоди, натрупване на нови данни).
5. Дали `loader.py` (guard v1.4) и `registry/access_log.jsonl` различават компонент по идентичност и налагат т. 8.
