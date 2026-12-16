# E2 — HD-E2-02: Observer Context & Declared Scope (Process class) — Design Proposal (DRAFT 0.4)

**Статус:** WORKING DOCUMENTARY DESIGN PROPOSAL — NOT APPROVED.
**G0:** OPEN. **G0-VAL-E2:** OPEN. **D6.6b:** NOT APPROVED. **HD-E2-02:** OPEN. **E2-D01…D12:** OPEN (вкл. E2-D03, E2-D04, E2-D11).
**Вид:** отделен supplementary proposal. Не заменя canonical E2 G0 Design Spec Draft 0.1. Не променя Human Decision Sheet, Register, Master или Per-Class. Не попълва решения на собственика.
**Обхват на този draft:** само Process класа (PID/procfs, RUID/EUID/SUID). Този proposal адресира само Process частта на HD-E2-02. Приемането на Process proposal-а не е приемане на пълния declared scope по HD-E2-02. Останалите повърхности (filesystem/mount, IPC/socket, memory-backed видимост) остават предмет на собствени доказателства и решения за scope и не се адресират тук.

**Етикети:** `SOURCE-DERIVED` = пряко от източник; `PROPOSED` = предложение за дизайн, не е прието; `OPEN` = липсващ факт или решение; `G1/G2 VERIFICATION REQUIRED` = доказва се по-късно върху реална имплементация.

---

## 1. Цел и статус

Да се даде на собственика достатъчно ясна рамка, за да реши информирано HD-E2-02 за Process класа, **без** да се представят непроверени Lab факти като известни и без имплицитен избор на привилегии, namespace-и или метод.

Този документ **не е** решение, одобрение, G0 closure, разрешение за Lab/runtime работа или доказателство за факти.

**Готовност на HD-E2-02 (честна оценка, PROPOSED):** Human Decision Sheet Draft 0.3 (HD-E2-02, „Преди него трябва да има“) изисква изчерпателен read-only inventory и независим review. Към момента няма идентифициран E2 observer, а наличното Process inventory описва само inventory сесията (раздел 3). Следователно решението **не е готово за вземане**; този draft подготвя рамката, не го заменя.

## 2. Източници и проследимост

| Източник | Версия / SHA-256 | Използване |
|---|---|---|
| Canonical E2 G0 Design Spec Draft 0.1 | `34d1667445630e242adb80333bff1d96718706a82c2ed8afd288f18ff16dab33` | Ред 54, 56–69 (§4.1), 126–150 (§5), 159–160, 310–315 (§12), 343 (§13). Използван е текстът, прочетен от Lab `/tmp` по-рано в сесията, не е препрочитан за този draft. |
| Human Decision Sheet Draft 0.3 | `db3a3b01b459ff5c8a41c23e5d37a172bcee7acfc42bdeb519e0916b149b43c3` | HD-E2-02 (редове 35–47). |
| Per-Class Draft 0.8 | `7e0dba7a45f8f7434979d6d2d8a2f167bc7497ecfbf750f2b457a40fae5652bf` | §4.1–§4.9. |
| Process inventory report + addendum | Доклад и финален addendum в тази сесия (файловете „Pasted markdown(...)“ не са прикачени; ползван е текстът от сесията) | Раздел 3. |
| Observer discovery audit (първи) | Доклад в тази сесия: `NOT FOUND IN SEARCHED SCOPE` | Раздел 3. |
| Follow-up discovery audit, 2026-12-12, 16:07:40Z–16:07:47Z | Доклад в тази сесия, предоставен от собственика: `NOT FOUND IN SEARCHED SCOPE` | Раздел 3. |
| Register Draft 0.21 (`30d2f46c…4bb8`), Master R6.12 (`3cd6210a…`) | Локални кандидати, не са приети | Само за статус/зависимости. |

## 3. Установени факти (и техните граници)

- **E2 observer: NOT IDENTIFIED — LIMITED SEARCH.** Претърсени: имена на systemd units, `comm` на процеси. Непретърсени към онзи момент: repo, cron, at, контейнери. Не е твърдение за съществуване или несъществуване.
- **Discovery audit (първи):** `NOT FOUND IN SEARCHED SCOPE` в `/home/lab/pishadow_v3` (и вторично V2 repo), systemd unit definitions, cron на потребител `lab`, at/docker (не инсталирани). Не е глобално отсъствие.
- **Follow-up discovery audit (2026-12-12, 16:07:40Z–16:07:47Z), Lab `192.168.0.63`, само четене:** `NOT FOUND IN SEARCHED SCOPE`. Няма намерен кандидат и няма проследима launch/call/producer/consumer верига в проверения обхват. Факти:
  - `/home/lab/pishadow_v3/results/` не съществува. `protocols/results/` е проверен като най-близко намерено съответствие (не е представяно като еквивалент): проверени са имената на файловете; `grep -rIl` е използван само върху текстови файлове; не е намерено E2 съвпадение по имена и текстови шаблони; бинарните `.parquet/.npz` не са четени и съдържанието им не е анализирано.
  - `review_archives/`: два архива (`phase1b_round6_review.tgz`, 38 063 B; `phase1b_round6b_review.tgz`, 36 564 B). Прегледани са само имената на членовете чрез `tar -tzf`; съдържанието не е разархивирано или прочетено.
  - Root и други crontabs: `/var/spool/cron/crontabs` е недостъпен без привилегии; root crontab и crontab-ите на други потребители остават непроверени; не е използвано sudo.
  - Системен cron: единственото `e2` съвпадение е `e2scrub_all`, несвързано с Pi Shadow E2.
  - Потребители: UID ≥ 1000 е само `lab`; системни/сервизни потребители с UID < 1000 не са проверявани.
  - Systemd timers: `pishadow-v3-exchangeinfo.timer` (collector, не E2) и `pishadow-feature-builder.timer` (V2); няма намерен E2 timer в проверения списък.
  - `at`: няма директория `atjobs`; `atq` не е инсталиран според предишния audit.
  - Podman/Buildah: не са намерени изпълними файлове; не са намерени стандартните storage директории. Други runtime-и (containerd, LXC) не са проверявани.
  - **Непретърсено:** съдържанието на архивите; бинарните резултати; root и чуждите crontabs; UID < 1000; други runtime-и; други пътища извън named scope. Не се претендира глобално отсъствие. Не се твърди, че E2 observer не съществува.
- **Класификация:** `NOT FOUND IN SEARCHED SCOPE`. Отделно, текущото състояние остава `E2 observer: NOT IDENTIFIED — LIMITED SEARCH`.
- **Inventory measurements** (206 PID записа, 334 нишки, UID кортежи, един `uid_map` `0 0 1`, 193 отказа за `ns/user` и `ns/pid`, 0 наблюдавани различия в thread credentials) се отнасят само за **`INVENTORY SESSION — NOT E2 OBSERVER`**.
- **Не са acceptance evidence:** тези измервания не установяват видимостта, привилегиите, namespaces, UID mapping или пълнотата на бъдещ E2 observer.
- **Race формулировката:** 0 наблюдавани появили/изчезнали PID записи между два прохода не доказва race-free изброяване, изключване на PID reuse или атомарен snapshot.

## 4. Предложени изисквания към observer context (PROPOSED)

Тези свойства описват какво трябва да удовлетворява приемлив observer context. Не въвеждат service, executable, user/group, capability set, namespace идентичности, procfs конфигурация или Linux API.

| ID | Изискване | Етикет | Конкретна стойност |
|---|---|---|---|
| HD02-C01 | Observer е идентифицируем: за него има документирано, доказуемо чрез read-only evidence описание на идентичност и execution context. | PROPOSED | OPEN (кой е; няма идентифициран) |
| HD02-C02 | Всеки evidence record фиксира **наблюдавания** (не конфигурирания) PID namespace и procfs view на изпълнението. | PROPOSED; потвърждение G1/G2 VERIFICATION REQUIRED | OPEN |
| HD02-C03 | Задължителните views се декларират като изричен набор; всеки има причина за включване. Изключените views са изрично изброени. | PROPOSED (canonical ред 54, 126–150: declared scope, exclusions) | OPEN (кои views) |
| HD02-C04 | Observer е read-only за наблюдаваното. Минималният набор привилегии е решение на E2-D11 и не се избира тук. | SOURCE-DERIVED (read-only: Per-Class §2, §4.8) / стойност OPEN | OPEN (E2-D11) |
| HD02-C05 | Изискванията не се избират така, че „да направят изброяването по-лесно“. Видимостта не се разширява за сметка на declared scope и не се стеснява, за да съвпадне с видимостта. | SOURCE-DERIVED (canonical §5 правила 1, 3, 5) | n/a |
| HD02-C06 | Промяна на observer context (идентичност, namespace, procfs view, привилегии) е събитие за re-review (раздел 9). | PROPOSED | n/a |

## 5. Граница на решението по HD-E2-02 (Process клас)

**Какво би приело собственикът (пълнотата на решението изисква факти, които още липсват):**

1. **Declared scope** за Process класа: точен набор задължителни PID namespace/procfs views. Етикет: OPEN. Нужно: facts от отделно разрешен read-only inventory (canonical ред 343) + review.
2. **Visibility boundary:** какво observer-ът трябва да вижда и как се доказва (раздел 6). Етикет: OPEN.
3. **Изрични exclusions:** области, които не се покриват. Етикет: OPEN.
4. **Остатъчен риск от непокрита видимост:** приемане на конкретни gaps. Етикет: OPEN. Решава се само от собственика.
5. **G0 acceptance criterion:** какви доказателства правят Process inventory-то достатъчно пълно и проследимо, за да реши собственикът информирано. Етикет: PROPOSED (виж §5.1). Проверката на реална имплементация е отделна (G1/G2, раздел 10) и не е част от този критерий.
6. **Conditions for re-review:** раздел 9.

**Какво НЕ би одобрило решението:** конкретен observer, привилегии/capabilities, UID mapping правило, process-vs-thread единица, enumeration/snapshot метод, race граница, COMPLETE граница, aggregation, нито закриване на E2-D03/D04/D11, G0-VAL-E2, G0. Тези остават отделни OPEN решения (Per-Class Draft 0.8 §4.7).

### 5.1 G0 acceptance criterion за Process declared scope (PROPOSED)

Критерият е PROPOSED, не е приет. Той не въвежда нов G0 gate: конкретизира предпоставките, които HD-E2-02 вече изисква (Sheet Draft 0.3, HD-E2-02, „Преди него трябва да има“), приложени към Process частта. Собственикът може да приеме, отхвърли или отложи Process declared scope, когато са налични:

1. **Inventory на observer context (OPEN докато не бъде получен):** идентифициран observer; `NOT IDENTIFIED` е валиден прозрачен резултат от търсенето, но **не изпълнява** observer-специфичната предпоставка за приемане на Process declared scope. Без observer-специфичен inventory и независим review на този inventory собственикът може да отложи решението за Process scope; този proposal не трябва да се чете като казващ, че scope-ът е готов за приемане. Inventory сесията не е E2 observer. Факти, получени чрез отделно разрешен read-only inventory, с метод, време, брой и грешки; наблюдавано отделено от конфигурирано; всеки факт е атрибутиран към контекста, в който е наблюдаван (inventory сесията не е observer).
2. **Независим review на inventory-то** (изискване на HD-E2-02).
3. **Задължителни views:** предложеният набор от PID/procfs views, всеки с причина за включване и наблюдавани факти за него.
4. **Declared scope срещу actual coverage:** представени един до друг; изрично изброени exclusions и непокрити области; visibility limitations и недостъпни записи, отчетени като ограничения, не като липса на процеси.
5. **Остатъчни рискове:** изброени с източника на всеки, за решение от собственика.
6. **Проследимост:** всяко твърдение има етикет (SOURCE-DERIVED / PROPOSED / OPEN / G1/G2 VERIFICATION REQUIRED) и позоваване на източник; няма инвентарни стойности, представени като свойства на бъдещ observer.

Критерият не изисква имплементация, тестове или runtime проверка. Те са G1/G2 (раздел 10).

**Граница на HD-E2-02:** този proposal е само за Process частта. Приемането му не е приемане на пълния declared scope по HD-E2-02. Filesystem/mount, IPC/socket и memory-backed видимост остават под собствени доказателства и решения.

**Бележка за собствеността:** HD-E2-01…08 нямат записи за метод, единица, process identity и race граница на E2-D04. HD-E2-02 покрива declared scope и видимост, не тези. Не се създава нов HD запис тук. Посочва се като документна липса.

## 6. Изисквания за видимост и UID attribution

| ID | Изискване | Етикет | Стойност |
|---|---|---|---|
| HD02-V01 | Проверяват се процесите в целия видим `/proc`, не само cgroup на последния principal. | SOURCE-DERIVED (canonical §4.1, ред 59) | — |
| HD02-V02 | „Целият видим `/proc`“ не означава host-wide видимост или всички host namespaces. | SOURCE-DERIVED (canonical ред 69) | — |
| HD02-V03 | Задължителните PID namespaces и procfs views са OPEN. | SOURCE-DERIVED (canonical ред 64) | OPEN |
| HD02-V04 | Visibility baseline е референция, спрямо която наблюдаваният view се оценява. Предложена форма: документирани очаквания за видимост, сравнявани с наблюдавано. Съдържанието идва само от доказателства, събрани по отделно разрешение. Числа от inventory сесията не са baseline. | PROPOSED; съдържание OPEN (E2-D03/D11) | OPEN |
| HD02-V05 | Target UID се съпоставя с RUID, EUID, SUID. | SOURCE-DERIVED (canonical ред 60; Per-Class §4.1) | — |
| HD02-V06 | Интерпретацията на RUID/EUID/SUID е относима към UID namespace/mapping на наблюдателя. Кой namespace/mapping е в сила, е OPEN; избор не се прави. Когато mapping-ът не е наблюдаем, това се записва като ограничение, не като несъвпадение. | PROPOSED (Per-Class §4.7, F-1); съдържание OPEN | OPEN |
| HD02-V07 | Видимостта на namespace сама по себе си не е доказателство за ownership/attribution на target UID. | SOURCE-DERIVED (Per-Class §5.2 и §3) | — |
| HD02-V08 | Process-vs-thread/task единицата е OPEN; HD-E2-02 я не решава. Решение за нея е отделно (E2-D04). Inventory сесията не показа различия в thread credentials. Това не решава единицата и не е acceptance evidence. | OPEN (Per-Class §4.7, F-2) | OPEN |
| HD02-V09 | Недостъпен запис, ограничен view, липсваща видимост за ns/mapping се записват като visibility/coverage limitation. Не са доказателство за липса на процес. Когато такава липса може да скрие target-UID процес в mandatory scope, не се допуска `CLEAN_WITHIN_DECLARED_SCOPE`. | SOURCE-DERIVED (canonical §5 правило 4, 6; Per-Class §4.5) | — |

## 7. Пълнота, race и failure ограничения

- **Declared scope срещу actual coverage** се записват отделно и са сравними в evidence record. Actual coverage не разширява мълчаливо declared scope. SOURCE-DERIVED (canonical §5 правила 1, 6).
- **Mandatory class set** идва само от одобрения declared scope; нерешен клас не се изключва мълчаливо. SOURCE-DERIVED (§5 правила 2, 3).
- **COMPLETE** е ограничено до приетия scope, view, метод и observation semantics. Не е host-wide или continuous-time гаранция. SOURCE-DERIVED (Per-Class §4.5).
- **Race/PID reuse/credential change:** не се твърди атомарен snapshot. Повторно сканиране не доказва пълнота. Процес, който започва и приключва между наблюденията и никога не става видим, е извън detection claim. SOURCE-DERIVED (Per-Class §4.4). Конкретна race граница: OPEN.
- **Concrete method, process identity и PID reuse handling, credential-change boundary, completeness evidence, допустими gaps, точна COMPLETE граница:** OPEN (Per-Class §4.7). Този draft не ги избира.

## 8. Изрични exclusions и остатъчни рискове

**Process-специфични exclusions (PROPOSED рамка; конкретните стойности са OPEN):**
- Root/M2 е cross-cutting E2 защитна граница, не Process-специфично решение (SOURCE-DERIVED, canonical §11.4). Тук се споменава само за справка. Изрично човешко приемане по G0-JA остава OPEN; този proposal не го приема и не го затваря.
- Всичко извън одобрения declared scope се записва като изрично изключено, не като „чисто“.
- Не се заявява host-wide coverage, atomic snapshot или continuous-time гаранция (SOURCE-DERIVED).

**Остатъчни рискове, които собственикът би трябвало да прецени (PROPOSED списък; приемането е негово):**
- процеси в views, които observer-ът не вижда;
- записи с недостъпни metadata или namespace идентичност (в inventory сесията: 193 от 206 без четим `ns/user`/`ns/pid`; това е факт за сесията, не за observer);
- UID записи, чийто mapping не може да се интерпретира;
- кратковременни процеси между наблюденията;
- промяна на credentials по време на наблюдение;
- възможна разлика между thread и process credentials (ако единицата остане process).

## 9. Условия за re-review (PROPOSED)

Повторно разглеждане на приетото при: промяна на observer идентичността, execution context или привилегиите; промяна на PID/user namespace конфигурация или procfs mount опции; въвеждане на контейнери или вложени namespaces в наблюдавания обхват; промяна на kernel/системата, която засяга procfs/namespaces; промяна на принципалите или начините им за стартиране; нов inventory, който се различава от приетия baseline; откриване на недостъпни записи извън приетите gaps; нов задължителен E2 клас.

## 10. G1/G2 доказателства и проверка

Всичко по-долу е **G1/G2 VERIFICATION REQUIRED**: доказателства, че реална имплементация съответства на вече приетия scope. Изисква отделно изрично разрешение. Не е G0 acceptance criterion (виж §5.1) и приемането на дизайна не е доказателство за имплементация.

1. Доказателство за идентичността и execution context на реалния observer (наблюдавани, не конфигурирани).
2. Записан наблюдаван PID namespace и procfs view във всяко изпълнение; съпоставка с приетия declared scope.
3. Съпоставка на наблюдаваната видимост с приетата baseline; всяко отклонение е записано като limitation.
4. Контролирани положителни случаи: процеси с target UID, включително различни RUID/EUID/SUID, са изброени в приетия view.
5. Случаи с различен/неинтерпретируем UID mapping (ако присъстват в scope) се записват като ограничение, не като несъвпадение.
6. Ако приетата единица включва thread/task: контролиран случай с различни credentials между нишки.
7. Недостъпни записи: поведение при permission-denied и ограничен view; резултатът не е CLEAN, когато липсата може да скрие target-UID процес.
8. Race: поведение при процес, който изчезва или променя credentials по време на изброяване; evidence record запазва факта.
9. Evidence record съдържа declared scope и actual coverage отделно и сравнимо.
10. Отрицателни проверки: ограничен или липсващ view води до non-clean резултат.

Тези проверки не са G0 prerequisite (вариант A: G0 = решения + одобрени критерии; реалните доказателства са G1–G2).

## 11. OPEN зависимости и неразрешени въпроси

- Съществува ли E2 observer и къде (търсенето е ограничено). Какви са неговите идентичност, привилегии, PID/user namespace и procfs view.
- Какви PID/procfs views са задължителни; какви exclusions.
- Каква е visibility baseline и как се доказва.
- UID namespace/mapping за интерпретация на RUID/EUID/SUID (F-1).
- Process или thread/task като единица (F-2).
- Concrete read-only enumeration/snapshot метод; process identity и PID reuse; credential-change/race граница; completeness evidence и допустими gaps; COMPLETE граница.
- Остатъчен риск от непокрита видимост (човешко решение).
- Дали inventory за не-Process класове (paths, mounts, IPC/socket, memory-backed) е нужен за целия HD-E2-02.
- Независим review на inventory (изискване на HD-E2-02).

## 12. Влияние върху E2-D01…D03/D11 и HD-E2-02

- **HD-E2-02:** остава OPEN. Този draft изяснява границата и липсващите предпоставки. Не е решение.
- **E2-D03 (host/target namespaces):** предоставя рамка за PID/procfs part. Не затваря. Mount, IPC и socket scope са извън този draft.
- **E2-D11 (privileges/visibility):** формулира изискванията към observer context. Привилегиите са OPEN.
- **E2-D01, E2-D02:** не са адресирани.
- **E2-D04:** зависимостите му по Per-Class §4.7 остават OPEN. Решенията за единица, метод, identity и race не се вземат тук.

## 13. Шаблон за запис на решението по HD-E2-02 (празни полета)

**Това не е попълнено решение. Попълва се само от собственика.**

| Поле | Стойност |
|---|---|
| Приет declared scope (Process: PID/procfs views) | ______________________ |
| Задължителни views и visibility boundary | ______________________ |
| Приета visibility baseline и начин на доказване | ______________________ |
| Изрични exclusions | ______________________ |
| Приет остатъчен риск от непокрита видимост | ______________________ |
| G0 acceptance criterion (виж §5.1) | ______________________ |
| Условия за re-review | ______________________ |
| Решение (прието / отхвърлено / отложено) | ______________________ |
| Дата, подпис на собственика | ______________________ |

## 14. Change log и ограничения

- **Draft 0.1:** първоначален draft. Няма предходна версия.
- **Draft 0.4:** актуализира фактическото описание на discovery audit-ите (§2 редът за audit-а и §3) с резултатите на follow-up audit-а от 2026-12-12 16:07:40Z–16:07:47Z. Класификациите `NOT FOUND IN SEARCHED SCOPE` и `E2 observer: NOT IDENTIFIED — LIMITED SEARCH` са запазени. §5.1 (вкл. закритата F-04), техническите предложения, G0 acceptance criterion, G1/G2 verification и OPEN зависимостите не са променяни. Draft 0.3 е запазен непроменен. Авторска документална актуализация, не независим review и не owner approval.
- **Draft 0.3:** една минимална корекция по находка F-04 (MINOR) от независимото ревю на Draft 0.2: §5.1 т.1 изяснява, че `NOT IDENTIFIED` е валиден прозрачен резултат, но не изпълнява observer-специфичната предпоставка за приемане на Process declared scope; без observer-специфичен inventory и независим review на този inventory собственикът може да отложи решението. Draft 0.2 е запазен непроменен. Нищо друго не е променено. Корекцията е от оригиналния автор, не е независим sign-off.
- **Draft 0.2:** корекции по трите находки на ревюто на Draft 0.1. F-01 (MAJOR): G0 acceptance criterion (нов §5.1) е отделен от G1/G2 verification (§10); §5 т.5, въведението на §10 и редът в §13 са синхронизирани. F-02 (MINOR): Root/M2 е преквалифициран в §8 като cross-cutting граница. F-03 (MINOR): добавена е изрична граница на HD-E2-02 в заглавната част и §5.1. Draft 0.1 е запазен непроменен. Нищо друго не е променено. Корекцията е от оригиналния автор, не е независим sign-off.
- Подготвен е без Lab, DB, Access Ledger, runtime или repository достъп, без команди, тестове, код, upload, commit или push.
- Canonical текстът е ползван от по-ранното четене на Lab `/tmp` (SHA в раздел 2). Файловете „Pasted markdown(...)“ не са прикачени; доклад и addendum са ползвани от сесията.
- Draft не е review-нат. Авторът (Claude) е изготвял Per-Class Draft 0.5–0.8, така че независимост не се претендира.
- Не са променяни HD Sheet, Register, Master, canonical или Per-Class.
- HD-E2-02, E2-D01…D12, HD-E2-01…08, G0 и G0-VAL-E2 остават OPEN. D6.6b е NOT APPROVED.
