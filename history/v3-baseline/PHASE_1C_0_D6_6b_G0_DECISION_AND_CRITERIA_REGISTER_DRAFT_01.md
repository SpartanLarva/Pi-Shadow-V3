# Phase 1C-0 D6.6b — G0 Decision & Criteria Register (DRAFT 0.1)

**Статус:** WORKING REGISTER — NOT APPROVED.  
**G0:** OPEN. **D6.6b:** NOT APPROVED.  
**Основа:** M2 (синхронизирана редакция), G0-3 rev. с R30-E1/DB1, G0 Closure Assessment A2.  
**Обхват:** документална организация на G0 решенията и acceptance criteria. Не представлява приемане на политика/риск, G0 closure или разрешение за техническа работа.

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
| G0-D6E | D6.6b.e auto-stop / quarantine / evidence | Одобрение на точните правила за автоматично спиране и запазване на evidence | Финалният текст определя тригерите, K/W праговете, attribution failure, `QUARANTINED`/`pool_unsafe`, допустимостта на ledger `close` и гарантира, че evidence/lineage не се изтрива при stop/quarantine. Няма неопределено поведение при липсваща attribution. | T31–T33 са предложени, неизпълнени; измерване/тестове само в съответната фаза и след отделно разрешение. | **NEEDS DESIGN / REVIEW + HUMAN POLICY/RISK ACCEPTANCE** |
| G0-D6G | D6.6b.g V2 impact | Одобрение на подхода за read-only V2 inventory и impact review преди всяка промяна на права/mounts | Преди евентуална промяна трябва да има пълен read-only опис на V2 зависимостите и независим impact analysis. Този ред не разрешава промени на permissions/mounts. | Read-only V2 inventory и review; отделно техническо разрешение е необходимо. | **NEEDS HUMAN AUTHORIZATION FOR TECHNICAL INVENTORY / NOT EXECUTED** |
| G0-D6P | D6.6b.p ACK/recovery | Одобрение на завършен ACK/recovery protocol и failure matrix | За всеки сценарий протоколът задава кой ACK-ва, как се удостоверява ACK, timeout/failure behavior, recovery owner, stop condition и крайния случай без ACK. Неописан отказ не се третира като успешно възстановяване. | Реалното systemd/runtime поведение остава NOT VERIFIED; не се променят units в тази работа. | **NEEDS DESIGN / REVIEW + HUMAN ACCEPTANCE OF OPERATIONAL COST** |
| G0-JA | G0-07 / J-A boundary | Изрично решение и формулировка за изключване на root/M2 от защитната граница | Документите недвусмислено казват, че root/M2 са извън защитата; не се твърди гаранция срещу root/M2. Остатъчната граница е изрично приета от Emo. | Няма доказателство, което да превърне изключването в защита; това е граница на обхвата/риск. | **NEEDS DOCUMENT ALIGNMENT + HUMAN DECISION** |
| G0-COND | Conditional G0 decisions (M2 §2б) | За всяко условно решение да има отделен запис, който Emo изрично приема | Всеки приет запис съдържа уникален ID, прието условие, приет остатъчен риск, acceptance criterion, G1/G2 verification phase, необходимо доказателство и review trigger. Само Emo променя `ACTIVE` / `UNDER REVIEW` / `REVOKED`; отрицателно доказателство води до `UNDER REVIEW` и блокира G0 closure до изрично решение. | Доказателствата се получават в указаната G1/G2 фаза; review trigger се следи спрямо тях. | **NO RECORDS CREATED / NO CONDITIONAL DECISIONS ACCEPTED** |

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
5. **D6.6b.e:** приемат ли се предложените stop/quarantine/evidence правила след финализиране и независимо ревю?
6. **Conditional decisions:** кои конкретни условия и остатъчни рискове Emo желае да приеме условно по M2 §2б? Няма предварително попълнени записи.

## 5. Следващ технически ход

Първо завършваме документационния register и review на критериите. Не се стартира паралелна техническа работа.

Следващата малка стъпка е да се прегледа ред **G0-VAL-E2** и да се финализира точната проверявана повърхност (пътища/механизми, резултат при находка, fail-closed поведение), защото M2/G0-3 го оставят като G0 условие и A2 го идентифицира като отворен критерий. Това е design/review работа, не Lab изпълнение.

## 6. Ограничения

- Не са изпълнявани команди, тестове, DB заявки или Lab/Production операции.
- Не е променян код, ledger, permissions, ACL, mounts, users, systemd units или runtime.
- Не е дадено разрешение за sandbox implementation, Phase 1C-1, Production, commit или push.
- Не се променят OPEN статуси и не се маркира G0 като затворен.
- Регистърът е работна чернова и подлежи на review/изрично приемане.
