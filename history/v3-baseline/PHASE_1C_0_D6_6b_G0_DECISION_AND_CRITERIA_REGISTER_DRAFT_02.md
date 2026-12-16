# Phase 1C-0 D6.6b — G0 Decision & Criteria Register (DRAFT 0.2)

**Статус:** WORKING REGISTER — NOT APPROVED.  
**G0:** OPEN. **D6.6b:** NOT APPROVED.  
**Основа:** M2 (синхронизирана редакция), G0-3 rev. с R30-E1/DB1, G0 Closure Assessment A2.  
**Обхват:** документална организация на G0 решенията и acceptance criteria. Не представлява приемане на политика/риск, G0 closure или разрешение за техническа работа.
**Версия 0.2:** добавя проследима връзка към D6E Trigger / Authority Matrix Draft 0.3 и отразява резултата от нейния документален review. Нито един D6E критерий не се маркира като приет или затворен.

## 1. Правила за четене

- **PROPOSED** = предложен текст/критерий; не е приет.
- **NEEDS HUMAN DECISION** = изисква изрично решение на Emo.
- **NEEDS DESIGN / REVIEW** = липсва завършен документален критерий или независимо ревю.
- **G1/G2 EVIDENCE** = реално доказателство за по-късна фаза; не е условие за G0 само по себе си, освен ако източникът изрично не казва друго.
- **NOT A G0 PREREQUISITE** = остава OPEN/NOT EXECUTED, но не блокира G0 по M2.
- Нито един статус в този регистър не означава `ACTIVE`, `UNDER REVIEW` или `REVOKED` по M2 §2б. Тези статуси се използват само след изрично прието условно G0 решение.
- Предложен acceptance criterion не става одобрен, докато Emo не го приеме изрично.

## 2. G0 closure register

| ID | Област | Какво трябва да бъде решено/одобрено в G0 | Draft acceptance criterion (за преглед, не е приет) | Необходимо бъдещо доказателство / фаза | Текущ статус |
|---|---|---|---|---|---|
| G0-CN3-E1 | CN-3 начален режим | Дали CN3-X е приемлив за началния Phase 1C обхват и кои конкретни роли са включени | За всяка изрично изброена роля CN3-X се прилага: само изцяло неекспониран интервал се доставя; всяко пълно/частично пресичане с експониран интервал се отказва (`DENY`), без частично стесняване и без нов exposure. Няма мълчаливо допускане за идентичност. | Няма runtime evidence за самото E1 решение. CN3-E2 измерване и CN3-E3/E4 дизайн са само за бъдещ преход към CN3-Y. | **NEEDS HUMAN DECISION** — CN3-X е предложение; ролите не са приети. |
| G0-AW1 | Access Ledger writers | Одобрение на критерия за изчерпателност на writer inventory | Критерият трябва да изисква за всеки writer: идентичност/UID, процес, write path и типове записи; нито един writer извън одобрения списък не е допустим. | Реален writer inventory + идентичности на Lab; G1–G2 evidence. | **CRITERION DRAFT / NEEDS REVIEW** |
| G0-AW2 | Permissions / ACL / mounts | Одобрение на критерия за права и видимост | Критерият трябва да проверява права на ledger файла и директорията, ACL и mount visibility; само AW-1 writers могат да пишат; principals нямат видимост/достъп до ledger. Не се променят права в рамките на този регистър. | Read-only измерване на реални права/ACL/mounts; G1–G2 evidence. | **CRITERION DRAFT / NEEDS REVIEW** |
| G0-AW3 | FD-OWNERSHIP | Одобрение на статичния критерий за всеки principal-start path | За всеки реален път, който стартира principal, статичният преглед доказва, че writable ledger FD и L не се наследяват; обхватът на start paths трябва да е изчерпателен. | Проверка на реалните principal-start paths; G1–G2 evidence. | **CRITERION DRAFT / NEEDS REVIEW** |
| G0-AW5 | Concurrent writer boundary | Одобрение на границите на откриване и остатъчния риск | Документът трябва точно да посочва какво откриват `(seq, head)` + replay и какво не откриват; временна конкурентна намеса, която може да остане неоткрита, не се представя като предотвратена. | Реална проверка спрямо одобрения критерий; G1–G2 evidence. | **NEEDS DESIGN / REVIEW + HUMAN RISK ACCEPTANCE** |
| G0-VAL-E2 | VERIFY-AT-LEASE E2 surface | Одобрение на точния read-only списък от пътища/механизми, които се проверяват при всеки UID lease | Повърхността изрично обхваща процеси; файлове/директории по определени пътища; tmpfs/overlay/bind mounts и memfd/shm; IPC и AF_UNIX sockets; at/cron/transient units и приложимите pending обекти. Находка → `QUARANTINED`, без автоматично почистване; грешка/timeout → fail-closed. Точните пътища и граници трябва да бъдат изброени, не подразбирани. | Самият E2 е G0 design criterion. Тестовете с реални остатъчни обекти и negative controls са отделен E3(b) G1/G2 evidence ред. | **NEEDS DESIGN / REVIEW** |
| G0-BL12 | BL-1 / BL-2 recovery | Одобрение на писмен lifecycle за `recover_uncertain`, D-state holder, termination и host restart | За всеки клас отказ протоколът задава предпоставки, безопасно действие, stop condition и доказателство, че старият holder вече не може да пише. UID не се връща във `FREE`, докато е възможен жив writer. Изрично са описани V2 последствията и кога е необходим host restart. | D-state/kernel/runtime измерванията са по-късни и изискват отделно разрешение; те не се симулират като вече доказани. | **NEEDS DESIGN / REVIEW + HUMAN ACCEPTANCE OF OPERATIONAL CONSEQUENCES** |
| G0-D6E | D6.6b.e auto-stop / quarantine / evidence | Одобрение на точните правила за trigger classification, DENY, UID quarantine, unit stop, `pool_unsafe`, attribution, authority, ledger границите и evidence preservation | D6E Trigger / Authority Matrix Draft 0.3 е ред-по-ред работна матрица за T01–T09 и предлага AC01–AC12. Тя правилно запазва: R16 whole-unit-stop като подкрепена посока, но не като автоматично разрешение; по-късното G0-1 изискване за точни правила и независим review; отделянето на DENY, quarantine, stop, termination proof, `pool_unsafe` и ledger действия; различните attribution класове и OPEN mappings; липсата на приети K/W, thresholds, owners и reset. Критериите остават PROPOSED / NOT APPROVED. | T31–T33 са предложени, неизпълнени; измерване/тестове само в съответната фаза и след отделно разрешение. Runtime доказателствата не се заместват от тази матрица. | **NEEDS DESIGN / REVIEW + HUMAN POLICY/RISK ACCEPTANCE.** Draft 0.3 е DOCUMENTED FOR REVIEW, NOT APPROVED; G0-D6E остава OPEN. |
| G0-D6G | D6.6b.g V2 impact | Одобрение на подхода за read-only V2 inventory и impact review преди всяка промяна на права/mounts | Преди евентуална промяна трябва да има пълен read-only опис на V2 зависимостите и независим impact analysis. Този ред не разрешава промени на permissions/mounts. | Read-only V2 inventory и review; отделно техническо разрешение е необходимо. | **NEEDS HUMAN AUTHORIZATION FOR TECHNICAL INVENTORY / NOT EXECUTED** |
| G0-D6P | D6.6b.p ACK/recovery | Одобрение на завършен ACK/recovery protocol и failure matrix | За всеки сценарий протоколът задава кой ACK-ва, как се удостоверява ACK, timeout/failure behavior, recovery owner, stop condition и крайния случай без ACK. Неописан отказ не се третира като успешно възстановяване. | Реалното systemd/runtime поведение остава NOT VERIFIED; не се променят units в тази работа. | **NEEDS DESIGN / REVIEW + HUMAN ACCEPTANCE OF OPERATIONAL COST** |
| G0-JA | G0-07 / J-A boundary | Изрично решение и формулировка за изключване на root/M2 от защитната граница | Документите недвусмислено казват, че root/M2 са извън защитата; не се твърди гаранция срещу root/M2. Остатъчната граница е изрично приета от Emo. | Няма доказателство, което да превърне изключването в защита; това е граница на обхвата/риск. | **NEEDS DOCUMENT ALIGNMENT + HUMAN DECISION** |
| G0-COND | Conditional G0 decisions (M2 §2б) | За всяко условно решение да има отделен запис, който Emo изрично приема | Всеки приет запис съдържа уникален ID, прието условие, приет остатъчен риск, acceptance criterion, G1/G2 verification phase, необходимо доказателство и review trigger. Само Emo променя `ACTIVE` / `UNDER REVIEW` / `REVOKED`; отрицателно доказателство води до `UNDER REVIEW` и блокира G0 closure до изрично решение. | Доказателствата се получават в указаната G1/G2 фаза; review trigger се следи спрямо тях. | **NO RECORDS CREATED / NO CONDITIONAL DECISIONS ACCEPTED** |

## 2.1 D6E sub-register — резултат от review на Trigger / Authority Matrix Draft 0.3

**Източник:** `PHASE_1C_0_D6_6b_E_TRIGGER_AUTHORITY_MATRIX_DRAFT_03.md` (Project copy, прегледана след качване).  
**Статус на матрицата:** DOCUMENTED FOR REVIEW — NOT APPROVED. Всички D6E-MX-AC01…AC12 са PROPOSED / NOT APPROVED. Тази таблица не превръща критериите в приети решения.

| ID | Обхват на критерия | Резултат от документалния review | Какво остава необходимо за G0 |
|---|---|---|---|
| D6E-MX-AC01 | Source, наблюдаем condition, classifier и evidence contract за всеки trigger | Частично описано в T01–T09; някои точни source conditions и evidence contracts остават OPEN | Да се дефинират точните условия, owners и evidence за всеки trigger |
| D6E-MX-AC02 | Scope request / worker / unit / UID / pool | Разграниченията са описани, но точният scope за някои failure/escalation случаи остава OPEN | Изричен scope за всеки trigger |
| D6E-MX-AC03 | Разделяне на DENY, quarantine, stop, termination proof и `pool_unsafe` | Документално разграничение е налице | Да бъде прието като критерий; без inference между състоянията |
| D6E-MX-AC04 | Забрана за автоматичен stop преди точни правила и независим review | Съгласувано с G0-1; R16 е само подкрепена посока | Точни stop rules, authority, mechanism, outcomes и independent-review contract |
| D6E-MX-AC05 | K/W, thresholds, windows, counters, quarantine threshold, reset | Всички остават OPEN; не са измислени стойности | Изрично дефиниране или изрично прието изключване с основание |
| D6E-MX-AC06 | Отделни attribution definitions/consequences | Четирите D6E finding класа са разделени; R16 impossible attribution и E2 `ATTRIBUTION_UNCERTAIN` не са слети с тях | Дефиниции, доказателствен праг и изрични mappings/последствия |
| D6E-MX-AC07 | R16 pool escalation остава proposal до human acceptance | Съгласувано и изрично отбелязано | Изрично човешко приемане или отхвърляне; до тогава не е активна policy |
| D6E-MX-AC08 | Authority owner за DENY, quarantine, stop, pool latch, ledger, recovery | Нивата A0–A6 са аналитични; owners не са разпределени | Изрични owners и независим reviewer; без implicit delegation |
| D6E-MX-AC09 | Stop failure/unknown не е termination proof и не освобождава UID | Документално разграничение е налице | Да бъде прието като критерий и свързано с одобрения BL recovery lifecycle |
| D6E-MX-AC10 | Reset/unquarantine отделен proof, authority, evidence retention | Изискването е посочено; owners и proof остават OPEN | Одобрен lifecycle, authority и proof |
| D6E-MX-AC11 | D6E няма ledger write/close/exposure/data-delivery authority | Съгласувано с D6E Draft 0.4 и G0-3 границата | Да остане изрично ограничение в приетия договор |
| D6E-MX-AC12 | Evidence preservation; cleanup е отделна човешка операция | Посоката е документирана; catalog, persistence, retention/integrity детайлите остават OPEN | Точен evidence catalog и retention/integrity contract |

**Review conclusion:** Draft 0.3 подобрява проследимостта и разделя правилно attribution термините, но не затваря G0-D6E. Критичните G0 липси остават: точни stop triggers и независим review; K/W/threshold/reset; authority owners; attribution definitions/mappings; evidence catalog/retention; unquarantine/recovery proof. Не се променя нито един human decision или execution permission.

## 3. Изрично извън G0 — запазва се като OPEN, без да блокира G0

| ID | Елемент | Класификация |
|---|---|---|
| G1G2-AW4 | AW-4 = TD1-E3(a), тестове за наследени writable FD | **NOT A G0 PREREQUISITE. OPEN / NOT EXECUTED.** Самостоятелно изрично разрешение преди изпълнение. |
| G1G2-VAL-E3B | VERIFY-AT-LEASE E3(b), реални остатъчни обекти + negative controls | **G1/G2 EVIDENCE; NOT A G0 PREREQUISITE. OPEN / NOT EXECUTED.** Не се смесва с AW-4; отделно изрично разрешение. |
| OUT-TD2 | TD-2 / TD1-E4 prevention qualification | Извън началния G0 обхват; OPEN / NOT VERIFIED. Не се представя като capability. |
| G2-T34-36 | T34–T36 | Downstream G2 prerequisites; предложени и неизпълнени. Sandbox предварително, след това отделно разрешение за Lab PROD и повторение; само PROD резултатите затварят G2. |
| G2-T28-29 | T28/T29 | Не са G0 prerequisites; повторение само ако промяна на kernel/system задейства критерия. |

## 4. Човешки решения — оставени празни умишлено

Този регистър не попълва решения вместо Emo.

1. **CN3-E1:** приемлив ли е CN3-X за началния обхват и кои точно роли са включени?
2. **TD-1 residual risk:** приема ли се detection-only границата, включително че GP3 не е гарантирана и временна конкурентна намеса може да остане неоткрита?
3. **G0-07/J-A:** приема ли се изрично root/M2 да са извън защитната граница?
4. **BL-1/BL-2 и D6.6b.p:** приемат ли се описаните оперативни последствия (включително възможен host restart и допълнителни човешки действия), след като протоколите бъдат завършени и прегледани?
5. **D6.6b.e:** приемат ли се предложените stop/quarantine/evidence правила след финализиране и независимо ревю? D6E Trigger / Authority Matrix Draft 0.3 е само документ за review; не е човешко приемане.
6. **Conditional decisions:** кои конкретни условия и остатъчни рискове Emo желае да приеме условно по M2 §2б? Няма предварително попълнени записи.

## 5. Следваща документална стъпка

D6E Trigger / Authority Matrix Draft 0.3 е прегледана и добавена като подрегистър към G0-D6E; тя остава NOT APPROVED. Следващият тесен документален ход остава G0-VAL-E2: да се финализира точната проверявана surface (пътища/механизми, namespace и visibility граници, резултат при находка, fail-closed поведение). Това е design/review работа, не Lab изпълнение. Не се стартира паралелна техническа работа.

## 6. Change / evidence log

- Draft 0.2 добавя D6E Trigger / Authority Matrix Draft 0.3 като подрегистър към G0-D6E.
- Отразен е документалният review: attribution термините са разделени; R16 stop е подкрепена посока, но не активно разрешение; G0-1 независим review ограничението остава водещо.
- D6E-MX-AC01…AC12 остават предложени; G0-D6E не е затворен.
- Не са изпълнявани команди, тестове, DB/Lab/runtime операции или промени.

## 7. Ограничения

- Не са изпълнявани команди, тестове, DB заявки или Lab/Production операции.
- Не е променян код, ledger, permissions, ACL, mounts, users, systemd units или runtime.
- Не е дадено разрешение за sandbox implementation, Phase 1C-1, Production, commit или push.
- Не се променят OPEN статуси и не се маркира G0 като затворен.
- D6E-MX-AC01…AC12 остават PROPOSED / NOT APPROVED; D6E остава NEEDS DESIGN / REVIEW + HUMAN POLICY/RISK ACCEPTANCE.
- Регистърът е работна чернова и подлежи на review/изрично приемане.
