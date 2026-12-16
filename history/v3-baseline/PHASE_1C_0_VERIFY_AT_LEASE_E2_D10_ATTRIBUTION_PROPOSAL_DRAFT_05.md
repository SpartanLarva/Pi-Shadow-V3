# Phase 1C-0 — VERIFY-AT-LEASE E2-D10 Attribution Proposal (DRAFT 0.5)

**Статус:** WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED.  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **E2-D10:** OPEN. **HD-E2-03:** OPEN. **D6.6b:** NOT APPROVED.  
**Обхват:** E2-D10 — разграничаване на observed object, target-UID relation, legitimate/system role, residual finding и attribution uncertainty.  
**Основни източници:** canonical `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md`; supplementary `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_03.md`; `PHASE_1C_0_VERIFY_AT_LEASE_E2_DECISION_DISPOSITION_MATRIX_DRAFT_01.md`; current `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_03.md`; current navigation register `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_014.md` (`..._011.md` е историческата source baseline, използвана при разработването на D10; вж. §11); `PHASE_1C_0_E2_BL_RECOVERY_D6E_ALIGNMENT_DRAFT_01.md`; relevant historical source material in `New Text Document.md`.  
**Boundary:** документален design proposal. Не е implementation specification, executable test protocol, Lab inventory или runtime evidence.

---

## 1. Цел и проблемна граница

E2-D10 трябва да определи как E2 запазва и класифицира наблюдаван обект, когато трябва да се отговори на отделни въпроси:

1. Какъв обект действително е наблюдаван?
2. Има ли доказуема връзка между обекта и target UID?
3. Ако има такава връзка, установена ли е и неговата legitimate/system функция?
4. Достатъчни ли са доказателствата, за да бъде обектът класифициран като target-attributed residual, или остава attribution uncertainty?

Тези въпроси не са взаимозаменяеми. Видимостта на обекта не доказва ownership. Ownership/UID relation не доказва автоматично, че обектът е residual. Липсата на доказана връзка не доказва, че обектът е legitimate или несвързан.

Целта е проверим evidence contract, а не произволен score или техническо предположение.

## 2. Source-grounded constraints

Следните ограничения са подкрепени от текущите E2 източници:

1. Canonical E2 Design Spec Draft 0.1 изисква `target_relation` да бъде изрично обоснована; namespace relation/visibility не е автоматично доказателство за ownership.
2. Per-Class Contract Draft 0.3 разделя `Object observed` от `Target relation established`.
3. За процеси source-derived UID attributes са RUID/EUID/SUID. Съвпадение на поне един е finding candidate, но не е само по себе си окончателна residual класификация.
4. За memfd/IPC/sockets/message queues трябва да има subtype-specific object identity и доказуема owner/creator/process relation. Име или pathname сами по себе си не доказват ownership.
5. За `at`, `cron` и transient systemd трябва да се установят subtype/state semantics и owner/target relation; system-manager visibility не доказва принадлежност към target UID.
6. Наблюдаван обект без надеждно установена или изключена target relation не се изхвърля от evidence и не се маркира като clean.
7. E2 `ATTRIBUTION_UNCERTAIN` остава отделен E2 резултат.
8. D6E Trigger / Authority Matrix Draft 0.3 отделно назовава `attributed`, `partially attributed`, `unattributed` и `conflicting`; R16 “impossible attribution” също е отделен исторически термин. Няма прието mapping между тези vocabularies.
9. D6E Matrix Draft 0.3 изрично оставя attribution evidence threshold и последствията за отделните D6E класове OPEN; единичен E2 `RESIDUAL_FOUND` не означава автоматично `pool_unsafe`, нито оправдава pool-wide escalation или произволно стесняване на scope.
10. E2 остава read-only. То не извършва cleanup, termination, quarantine/lifecycle transition, ledger write/close или recovery.

Тези ограничения не дефинират универсален attribution threshold, конкретни OS interfaces, Lab visibility или operational policy.

## 3. Основен design принцип: две независими оси

Предлага се всяка находка да се оценява по две отделни оси. Не се допуска едната ос да се извежда автоматично от другата.

### 3.1 Оста A — target-UID relation

| Предложен статус | Значение | Какво не означава |
|---|---|---|
| `ESTABLISHED` | Има subtype-specific evidence, което покрива бъдещия приет attribution criterion за връзка с target UID. | Не доказва само по себе си, че обектът е residual, вреден или нелегитимен. |
| `EXCLUDED` | Има положително evidence, което покрива бъдещия приет criterion за изключване на връзка с target UID. | Не може да се извежда само от липса на evidence или от това, че обектът изглежда системен. |
| `UNCERTAIN` | Наблюдаван е обект, но наличните evidence не установяват нито relation, нито нейното надеждно изключване. | Не означава, че обектът е несвързан, legitimate или безопасен. |
| `NOT_ASSESSABLE` | Задължителните relation attributes не могат да бъдат прочетени/съпоставени поради visibility, permission, enumeration или race проблем. | Не е отрицателно attribution доказателство. |

Това е предложен vocabulary за review. Точните стойности и правила за извеждането им не са приети.

### 3.2 Оста B — object role / legitimacy

| Предложен статус | Значение | Ограничение |
|---|---|---|
| `LEGITIMATE_SYSTEM_ROLE_ESTABLISHED` | Има отделно evidence за конкретна system/legitimate функция и за връзката на обекта с тази функция. | Самият system name, pathname, unit name или принадлежност към system namespace не са достатъчни. |
| `EXPECTED_TARGET_ROLE_ESTABLISHED` | Има evidence, че обектът е очакван в рамките на конкретно изрично одобрен lease/scope contract. | Не се създава allowlist или exemption само от текущо наблюдение. |
| `UNEXPLAINED_ROLE` | Обектът е наблюдаван, но няма достатъчно evidence за legitimate/system или очаквана target функция. | Не е самостоятелно доказателство за malicious intent. |
| `ROLE_UNCERTAIN` | Evidence за функцията е непълно, противоречиво или недостъпно. | Не може да бъде приравнено на legitimate. |

Това също е предложен vocabulary. Нито една legitimate/system категория не се приема автоматично като изключение от E2.

**Статус на `EXPECTED_TARGET_ROLE_ESTABLISHED` (annotation-only).** Тази стойност е само описателна анотация. Тя няма ефект върху `target_relation` или върху класификацията на обекта. Не е allowlist, exemption или основание за автоматично изключване. Всякакъв бъдещ ефект върху класификацията или върху disposition изисква отделно човешко решение, например в рамките на HD-E2-03.

### 3.3 Защо двете оси трябва да останат отделни

Примери за комбинации, които дизайнът трябва да може да представи без inference:

- Target relation `ESTABLISHED` + role `LEGITIMATE_SYSTEM_ROLE_ESTABLISHED`: обектът е свързан с target UID, но има отделно доказана legitimate функция. Не се решава автоматично дали той е residual или е допустим.
- Target relation `ESTABLISHED` + role `UNEXPLAINED_ROLE`: има target-linked object без установено очаквано основание; това е residual candidate за класификация.
- Target relation `EXCLUDED` + role `LEGITIMATE_SYSTEM_ROLE_ESTABLISHED`: има положително доказателство, че обектът не е свързан с target UID, и отделно установена system функция.
- Target relation `UNCERTAIN` + role `LEGITIMATE_SYSTEM_ROLE_ESTABLISHED`: system функцията не доказва сама по себе си, че обектът не е свързан с target UID.
- Target relation `NOT_ASSESSABLE`: role assessment не може да превърне невъзможната attribution в clean.

Таблицата не определя final per-class или overall result. Тя пази независимите факти, необходими за бъдещото решение.

## 4. Evidence contract за всяка находка

Предлага се всяка находка да има finding-level **D10 child record**, който пази следните логически полета. D10 record е дете на Per-Class record (Per-Class Contract Draft 0.3 §3) за съответната комбинация от E2 run и class/subtype; той не е самостоятелен паралелен запис. Това е логическа връзка за review, не одобрена schema, persistence или serialization.

| Поле | Предназначение |
|---|---|
| `run_id`, `lease_id`, `target_uid_ref` | Контекст на E2 run и target UID |
| `finding_id` | Стабилен идентификатор на конкретната находка в рамките на E2 run. Различен от `observation_ref` и от `object_identity` |
| `parent_per_class_record_ref` | Изрична препратка към родителския Per-Class record (run + class/subtype), от който тази находка произлиза |
| `class_id`, `subtype_id` | Точният E2 object class/subtype |
| `object_identity` | Стабилна identity в рамките на съответния subtype, доколкото методът я предоставя |
| `observation_ref` | Проследима препратка към raw/minimal observation evidence. Не е идентификатор на находката и не се използва като `finding_id` |
| `observation_window` | Времеви граници на наблюдението |
| `declared_scope_ref`, `scope_item_ref` | Версия и item от declared scope |
| `actual_coverage_ref` | Реално наблюдаваният обхват |
| `target_relation_status` | Предложеният статус от оста A |
| `target_relation_basis` | Конкретните attributes и evidence refs, върху които се основава relation |
| `evidence_adequacy` | Описателен **набор от приложимите** labels от §5.2: `DIRECT`, `CORROBORATED`, `CONFLICTING`, `MISSING`, `UNAVAILABLE`, `RACE_AFFECTED`. Повече от един label може да се прилага едновременно (напр. `DIRECT` и `CONFLICTING`); всички приложими се запазват. Не е числов score, автоматичен threshold, precedence или правило за разрешаване на конфликт. Subtype-specific критерият остава OPEN |
| `role_status` | Предложеният статус от оста B |
| `role_basis` | Evidence refs за legitimate/system или expected role |
| `contradictory_evidence_refs` | Противоречащи факти, които не се заличават |
| `completeness_result`, `race_result`, `visibility_errors` | Class/subtype-level факти. Авторитетни са в родителския Per-Class record и **не се копират** в D10 record като втори независимо записван набор; D10 ги достъпва чрез `parent_per_class_record_ref`. Ако са показани в D10 за четимост, те са derived/read-through стойности, не независими факти. Finding-specific race/visibility обстоятелства, които не са class-level, се записват като такива във `contradictory_evidence_refs`/`classification_reason`, без да дублират class-level факта |
| `classification_reason` | Кратко обяснение на предложената класификация |
| `spec_version`, `method_id` | Версия на критерия и одобрения метод, когато такъв бъде приет |
| `evidence_integrity_ref` | Референция към бъдещия integrity contract |

D10 record не съдържа downstream `decision/action` като E2 действие. Downstream disposition/action evidence остава отделно и трябва да сочи към E2 `run_id`/result, без E2 да го произвежда.

**Lineage между Per-Class и D10 записите (логическа връзка, не schema):**
- Per-Class record остава авторитетен за class/subtype enumeration и за `completeness_result`, `race_result`, `visibility_errors`.
- D10 record е finding-level attribution запис: описва конкретната находка и оценката на връзката ѝ с target UID.
- **Канонично ребро:** `parent_per_class_record_ref` в D10 child record е авторитетната връзка; тя определя Per-Class родителя на съответната находка. Per-Class `finding_refs` е **производен reverse index** на детските препратки към `finding_id`: може да се материализира за навигация или търсене, но не е независим авторитет и трябва да може да се възстанови от D10 child записите.
- **Разминаване** между `finding_refs` и `parent_per_class_record_ref` е integrity/consistency грешка, която се регистрира и запазва; нито един от записите не се поправя мълчаливо и родител не се избира по давност или удобство.
- Това определя само логическата lineage authority. Не избира физическа schema, persistence location, транзакционен модел, retention или имплементация; те остават OPEN.
- Тази връзка не създава нов компонент, нова таблица или втори source of truth за exclusivity/lifecycle.

## 5. Attribution evidence — какво трябва да се докаже

### 5.1 Няма универсален numeric score

Източниците не установяват числова скала, процент на увереност или универсален праг, приложим към всички E2 object types. Такъв праг не се въвежда.

Вместо това се предлага всеки subtype contract да посочи:

1. **Primary relation attribute** — конкретният subtype-specific атрибут, който може да установи owner/creator/process/UID relation.
2. **Identity binding** — как evidence се свързва с точно наблюдавания обект, а не само с повторно използваемо име или път.
3. **Temporal binding** — за кой observation window и object lifecycle state важи evidence.
4. **Corroboration requirement** — дали primary attribute е достатъчен или е нужна независима съпоставка.
5. **Contradiction handling** — как се обработват несъгласувани owner/creator/process/namespace facts.
6. **Exclusion criterion** — какво положително evidence би било достатъчно да изключи target relation.
7. **Failure behavior** — какво се записва, ако атрибутът липсва, е недостъпен, race-affected или противоречив.

Точните primary attributes, corroboration и exclusion thresholds се определят по subtype и остават OPEN до отделен review.

### 5.2 Evidence adequacy states

Предлага се следната описателна оценка на evidence adequacy, без числова стойност и без автоматично mapping:

- `DIRECT` — evidence е получено от subtype-specific attribute, който бъдещият приет contract определя като пряко релевантен към target relation.
- `CORROBORATED` — пряко релевантното evidence е подкрепено от допълнителен независим факт, свързан със същия object identity и observation window.
- `CONFLICTING` — налични са несъвместими relation facts.
- `MISSING` — задължително relation evidence не е налично.
- `UNAVAILABLE` — evidence не може да бъде получено поради permission/visibility/method ограничения.
- `RACE_AFFECTED` — object identity или relation се е променяла по време на observation и не може да бъде стабилно свързана.

Това са предложени описателни labels, не доказателствени прагове. Приложимите labels се записват като набор в отделното поле `evidence_adequacy` на D10 record (§4); повече от един label може да се прилага едновременно и всички се запазват; не се въвежда числов score, автоматичен threshold или непосочена precedence логика. Самият label `DIRECT` или `CORROBORATED` не е достатъчен, докато subtype-specific acceptance criterion не каже кои attributes и binding правила покриват прага.

### 5.3 Exclusion е положително твърдение

`EXCLUDED` не може да бъде получено от:
- липса на намерен process;
- липса на pathname;
- липса на owner field;
- липса на видим FD/reference;
- принадлежност към system namespace;
- познато име или system-like naming convention;
- неуспешен enumeration.

Това са липса на наблюдение или контекст, а не доказателство за липса на relation.

За `EXCLUDED` трябва да има subtype-specific positive evidence, което бъдещият приет contract изрично признава като достатъчно за този object type. Докато такъв criterion липсва, relation остава `UNCERTAIN` или `NOT_ASSESSABLE`, според причината.

## 6. Subtype-specific attribution requirements

Тази секция определя какво трябва да бъде решено. Не твърди, че Lab има конкретен интерфейс или visibility.

| E2 subtype | Candidate relation (attribution) evidence, което трябва да се оцени | Не може да се приема само по себе си |
|---|---|---|
| Process | Process identity в declared procfs/PID view; RUID/EUID/SUID tuple; точният UID match; observation window; identity/credential consistency | PID самостоятелно; cgroup/namespace visibility самостоятелно; липса на процес в един snapshot |
| memfd | Object identity; FD/process reference; relation към process identity и UID tuple; lifetime/FD visibility | Име/path inference; видимост на един FD view като доказателство за всички memfd |
| POSIX shm | Object identity; subtype-specific owner/creator/consumer relation; mount/user namespace view; unlink/lifetime semantics | Име или filesystem path самостоятелно |
| SysV shared memory | Segment identity; owner/creator/attachment relation; IPC namespace scope | Един namespace view като host-wide coverage; creator identity без проверка на object identity |
| SysV message queue | Queue identity; owner/creator relation; IPC namespace; live/pending semantics | Queue name или namespace visibility самостоятелно |
| POSIX message queue | Object identity; owner relation; namespace/mount visibility; lifecycle semantics | Pathname traversal като доказателство за всички live references |
| AF_UNIX pathname socket | Socket identity; filesystem object/path; owner/process relation; mount namespace и unlink/lifetime state | Pathname без object/process binding; path scan като доказателство за active socket completeness |
| AF_UNIX abstract socket | Abstract identity; network namespace; owner/process attribution; observation window | Filesystem scan или липса на pathname |
| `at` job | Job identity/state; owner/target relation; unfinished semantics; observation time | Наличие на исторически job artifact без state/owner semantics |
| `cron` | Entry identity; user/system scope; owner relation; active definition срещу history/log | System-level visibility или име на файл самостоятелно |
| Transient systemd unit | Unit identity/state; user/system manager scope; owner/invoking-process/unit-property relation; transition state | System manager visibility или unit name самостоятелно |
| Filesystem object (UID-owned файл/директория в декларираните области; E2 Spec §4.2) | Object identity в рамките на съответния declared-scope item; filesystem ownership (owner UID) на самия обект; връзка към конкретния declared-scope item/област; observation window и промяна/изчезване по време на проверката | Наличие в `/tmp`, `/var/tmp`, `/dev/shm` или друга назована област самостоятелно (те не са окончателен allowlist); име или path самостоятелно; recursion, symlink и mount-point следване без приети правила |
| Mount object (tmpfs, overlay, bind mount; E2 Spec §4.3) | **Relation evidence за target-UID ownership:** mount identity; target-UID ownership като отделен факт; mount namespace/view, в който е наблюдаван; observation window и промяна на mount state по време на проверката. Условието за включване в observation scope е записано отделно в бележката „Mount inclusion“ по-долу и **не е** relation evidence | Namespace placement/relation и UID ownership не се извеждат едно от друго; mount namespace visibility като доказателство за ownership; включване в observation scope като доказателство за target relation; host-wide coverage без изрично определен и доказуем namespace/mount scope |

**Mount inclusion (observation scope) — отделно от attribution evidence:**
- Source-derived inclusion condition (E2 Spec §4.3): mount се включва, когато има target-UID ownership **OR** е монтиран в namespace на UID. Това определя само observation scope.
- Ownership и namespace placement се записват като два отделни наблюдавани факта. Mount в namespace на UID се включва в наблюдението и без установена UID ownership.
- Namespace placement сама по себе си не установява `target_relation = ESTABLISHED`. `ESTABLISHED` изисква отделно положително subtype-specific attribution evidence по бъдещ приет критерий; при липса или при невъзможност за оценка се запазва `UNCERTAIN` или `NOT_ASSESSABLE`, според случая.
- Тази бележка не премахва и не стеснява source-derived inclusion условието и не въвежда enumeration метод, visibility гаранция, threshold или Lab assumption.

Per-subtype thresholds остават OPEN. За двата реда filesystem и mount object остават OPEN точните области, recursion/subdirectory, symlink и mount-point правила, nested/bind/overlay/dynamic mount traversal, namespace/mount views, visibility/completeness и race handling (E2-D01…D03; E2 Spec §§4.2–4.3); този документ не измисля enumeration methods, thresholds или visibility guarantees. Ако subtype-specific relation method или evidence не е наличен, това се записва като `NOT_ASSESSABLE`/non-clean evidence, а не се замества с heuristic.

## 7. Legitimate/system object policy boundary

Този proposal не създава system allowlist, exemption list или правило „known system object = ignore“.

Преди legitimate/system object да може да бъде изключен от residual consideration, бъдещият contract трябва да дефинира:

1. Каква конкретна system/legitimate функция се твърди.
2. Кой авторитетен source установява тази функция.
3. Как доказателството се свързва с точно наблюдавания object identity и observation window.
4. Дали тази функция е очаквана в конкретния approved lease/scope, а не просто валидна някъде в системата.
5. Как се обработва обект, който има legitimate system role, но същевременно има доказана target-UID relation.
6. Какво се случва при несъответствие между declared scope, owner relation и role evidence.
7. Кой owner/reviewer има право да приеме конкретна legitimate-object exclusion policy.

До приемането на тези правила:
- system naming, pathname, unit name или namespace membership не са exemption;
- `LEGITIMATE_SYSTEM_ROLE_ESTABLISHED` е evidence annotation, не автоматично разрешение да се игнорира обектът;
- ако target relation е established, но role/exemption criterion не е приет, обектът остава видим като target-linked candidate;
- ако relation е uncertain/not assessable, legitimate role не превръща резултата в clean.

## 8. Proposed classification flow

Предлага се следната последователност. Тя е документален classification proposal, не executable algorithm.

1. **Observe:** запиши object identity, subtype, scope item, observation window и actual coverage.
2. **Assess target relation:** оцени relation по subtype-specific accepted evidence contract.
3. **Assess object role independently:** ако има evidence, опиши legitimate/system или expected role отделно.
4. **Preserve conflicts and gaps:** запази conflicting, missing, unavailable и race-affected facts; не ги редуцирай до „not found“.
5. **Classify candidate:** използвай двете оси и приетите subtype-specific criteria; ако критериите още не са приети, не издавай окончателна residual/legitimate класификация.
6. **Emit E2 observation result:** E2 записва evidence и предложената classification; не изпълнява downstream disposition.

### 8.1 Proposed outcome interpretation

| Наблюдение | Предложена E2 интерпретация | Ограничение |
|---|---|---|
| Target relation `ESTABLISHED`; role `UNEXPLAINED_ROLE` | Target-attributed residual candidate; може да подкрепи `RESIDUAL_FOUND` само след приемане на точния criterion | Не твърди malicious intent |
| Target relation `ESTABLISHED`; role `LEGITIMATE_SYSTEM_ROLE_ESTABLISHED` | Target-linked legitimate-role candidate | Не е автоматично изключен от residual policy; изисква прието legitimate-object rule |
| Target relation `EXCLUDED`; legitimate/system role established | Не е attributed към target UID според бъдещия subtype criterion | Не разширява coverage и не доказва clean за други scope items |
| Target relation `UNCERTAIN` | Candidate остава в evidence; възможен overall `ATTRIBUTION_UNCERTAIN` | Не се третира като clean и няма автоматично D6E/R16 mapping |
| Target relation `NOT_ASSESSABLE` | Attribution не може да бъде оценена поради липса на необходимата наблюдаемост | Връзката към `INCOMPLETE`/`ERROR` и overall aggregation остава отделно OPEN |
| Relation facts `CONFLICTING` | Записват се всички противоречащи факти; attribution остава unresolved | Не се избира най-удобният източник без приет precedence |

Анотацията `EXPECTED_TARGET_ROLE_ESTABLISHED` (§3.2) няма ефект върху нито един от редовете по-горе: не влияе на residual classification и на решението дали обектът остава residual candidate. Всякакъв бъдещ ефект изисква отделно човешко решение, например в рамките на HD-E2-03.

Таблицата не задава overall precedence при съвпадение на няколко условия. Mapping към шестте E2 overall results и per-class outcomes трябва да бъде прегледан заедно с отделния aggregation design / HD-E2-05.

## 9. Fail-closed и lifecycle граници

Предложена посока:

- Нито `UNCERTAIN`, нито `NOT_ASSESSABLE`, нито `CONFLICTING` може да бъде представено като доказателство за липса на target relation.
- Attribution uncertainty не може да се превърне в `CLEAN_WITHIN_DECLARED_SCOPE`.
- E2 не изтрива finding candidate и не прави cleanup.
- E2 не извършва `QUARANTINED`/`FREE`, reissue, pool lifecycle, ledger write/close или `recover_uncertain`.
- Точният downstream owner, който прилага fail-closed disposition, остава OPEN.
- E2 `ATTRIBUTION_UNCERTAIN` не се слива с D6E `unattributed`/`conflicting` или R16 “impossible attribution”.
- D6E `pool_unsafe`, K/W thresholds, stop rules и reset не се дефинират от този E2 proposal.
- Единичен `RESIDUAL_FOUND` не се превръща автоматично в `pool_unsafe`; няма автоматично разширяване към unit/UID/pool scope или стесняване към един UID без приет trigger и достатъчно attribution evidence.

Това е proposed safety direction, не приета operational policy.

## 10. OPEN decisions и зависимости

| ID | Какво предлага този документ | Какво остава OPEN |
|---|---|---|
| E2-D10 | Две независими оси: target relation и object role; evidence record; subtype-specific relation contract; positive exclusion requirement | Точните evidence attributes, corroboration/exclusion thresholds и legitimate-object policy по subtype |
| HD-E2-03 | Представя техническата основа за residual/legitimate/uncertain cases | Човешко приемане на policy boundary, остатъчния риск и evidence threshold |
| E2-D04…D06 | Използва съществуващите process/IPC/scheduler subtype contracts | Независим review/приемане на subtype-specific relation methods |
| E2-D08 | Запазва visibility/permission/race failure dimensions | Точната класификация при attribution-unavailable срещу enumeration-incomplete/error |
| HD-E2-05 | Не избира aggregation/precedence | Отделен пълен aggregation proposal и човешко решение |
| HD-E2-06/07 | Не определя downstream owner или evidence persistence | Existing owner, schema, persistence/retention/integrity, reviewer |

### 10.1 Необходим бъдещ source/technical input

За да се затворят subtype-specific thresholds, ще са нужни:
- source-grounded атрибутите за всеки subtype;
- точният accepted declared scope и visibility contract;
- evidence identity/lifecycle semantics;
- documented legitimate/system roles, ако се предлагат като изключения;
- review на relation/exclusion критерии и противоречиви evidence cases.

Точни Lab paths, namespace facts и текуща observer visibility не се извеждат от този proposal. Ако са необходими, те изискват отделно разрешена read-only inventory. Няма такова разрешение тук.

## 11. Source traceability и граници на историческите материали

| Източник | Релевантна опора за този proposal | Какво не се извежда |
|---|---|---|
| `PHASE_1C_0_D6_6b_G0_3_CN3_TD1(5).md` §2.2 | Source-derived surface: процеси с RUID/EUID/SUID; UID-owned файлове по изрично зададени paths; tmpfs/overlay/bind и memfd/shm; IPC/sockets; unfinished scheduler/transient objects; finding → quarantine direction; read-only/fail-closed | Не задава attribution threshold за всеки subtype и не дава E2 lifecycle authority |
| Canonical E2 G0 Design Spec Draft 0.1 §§6–8 | `target_relation` трябва да бъде обоснована; namespace visibility не е ownership evidence; six overall results; E2 observation е отделено от downstream disposition | Не определя exact attribution method, evidence threshold, aggregation precedence или downstream owner |
| Per-Class Contract Draft 0.3 §§3–7 | Object identity и target relation са отделни; process RUID/EUID/SUID; subtype-specific owner/creator/process relation; observed object срещу established target relation; uncertain candidate се запазва | Не приема E2-D10 threshold или legitimate-object policy |
| E2 Decision/Disposition Matrix Draft 0.1 §3, ред E2-D10, и §6 | E2-D10 е design + human policy alignment; evidence fields и separation; няма автоматично D6E/R16 mapping | Не приема mappings или consequences |
| Human Decision Sheet Draft 0.3, HD-E2-03 | Човешкото решение обхваща доказано attributed residual, legitimate/system object, attribution uncertainty и недостатъчно доказателство | Не съдържа попълнено решение или приет residual risk |
| G0 Register Draft 0.11, ред E2-D10 | Attribution evidence threshold, legitimate/system rules и explicit mappings/consequences са оставащ OPEN work | Не променя статуса |
| E2/BL/D6E Alignment Note Draft 0.1 §§3 и 5.2 | E2 uncertainty остава отделна; D6E трябва отделно да дефинира attribution failure consequences; E2 не задава pool policy | Не приема K/W, `pool_unsafe` или recovery mapping |
| D6E Trigger / Authority Matrix Draft 0.3 §§4.1 и 4 | D6E класовете `attributed`, `partially attributed`, `unattributed`, `conflicting` са отделни; mappings към E2/R16 и attribution thresholds остават OPEN; единичен residual не е автоматично pool-wide escalation | Не разрешава E2 да използва D6E classes като свои outcomes |
| `New Text Document.md` (исторически transcript archive) | Намерените релевантни passages подкрепят първоначалното изискване да се проверяват реални остатъци, не само процеси в `/proc` | Не е открито прието subtype-specific attribution threshold или приета legitimate/system allowlist; архивът не е текуща policy authority |

Историческите източници са използвани само за lineage и source constraints. Когато те не дават threshold или decision, този proposal го оставя OPEN, вместо да попълва липсата с общо предположение.

## 12. Независим review checklist

- [ ] Observation е отделено от target-UID attribution.
- [ ] Target-UID relation е отделена от legitimate/system role.
- [ ] Липсата на evidence не се използва като доказателство за `EXCLUDED`.
- [ ] Namespace visibility не се използва като ownership evidence.
- [ ] Mount inclusion в observation scope е отделено от target-relation evidence.
- [ ] Всяка D10 находка има `finding_id` и препратка към родителския Per-Class record; class-level факти не са дублирани като втори авторитетен набор.
- [ ] `evidence_adequacy` запазва всички едновременно приложими labels, без precedence или score.
- [ ] Process relation запазва RUID/EUID/SUID и object/process identity.
- [ ] Всеки IPC/memory/socket subtype има собствен relation/identity contract.
- [ ] Scheduler/systemd role и owner relation не се извеждат от име или manager visibility.
- [ ] Legitimate/system label не създава автоматичен allowlist/exemption.
- [ ] Contradictory, missing, unavailable и race-affected evidence се запазва.
- [ ] Няма универсален numeric confidence score или измислен праг.
- [ ] Няма mapping към D6E/R16 attribution classes.
- [ ] Няма E2 lifecycle/ledger/cleanup/termination authority.
- [ ] Няма промяна на HD-E2-03, HD-E2-05/06/07 или други OPEN статуси.
- [ ] Няма Lab assumptions, implementation, inventory, tests или execution permission.

## 13. Статус и ограничения

- Този документ е WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED.
- E2-D10 остава OPEN.
- HD-E2-03 остава OPEN; няма human policy/risk acceptance.
- E2-D04…D06/D08 остават OPEN и не се затварят от този документ.
- Overall-result aggregation/precedence остава OPEN.
- Evidence schema/persistence/retention/owner/reviewer остават OPEN.
- Downstream lifecycle authority остава OPEN.
- G0-VAL-E2 и G0 остават OPEN; D6.6b остава NOT APPROVED.
- Не е извършвана Lab/DB/runtime inventory, benchmark, команда, тест, code change или operational action.
- Не е дадено разрешение за Claude execution, sandbox implementation, E2/E3(b), AW-4, Lab inventory, permissions/mount/systemd/root действия, Production, commit/push или Phase 1C-1.

**Заключение:** Draft 0.5 формализира разделението между наблюдаван обект, доказуема target-UID relation и legitimate/system role. Той умишлено не избира универсален threshold, allowlist, D6E/R16 mapping или downstream consequence. Това е документален proposal за review, не приета policy, не runtime proof и не G0 closure.

## 14. Change log

- **Draft 0.1:** първоначален document-only proposal.
- **Draft 0.2:** четири договорени корекции, без промяна на останалото съдържание и без промяна на статуси: (F-01) в §6 са добавени редове за filesystem objects и mount objects (E2 Spec §§4.2–4.3), с OPEN детайли за E2-D01…D03; (F-02) `EXPECTED_TARGET_ROLE_ESTABLISHED` е уточнена като annotation-only в §3.2 и §8.1 — без ефект върху `target_relation`, residual classification или residual-candidate статус, не е allowlist/exemption, бъдещ ефект изисква отделно човешко решение (напр. HD-E2-03); (F-03) в §4 е добавено поле `evidence_adequacy` със стойностите от §5.2, без numeric score, автоматичен threshold или precedence, и допълнено изречение в §5.2; (F-04) препратките към Register Draft 0.10 са заменени с `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_011.md`. Обновени са заглавието (версия) и заключението (версия). Draft 0.2 не е независимо прегледан и не е одобрен.
- **Draft 0.3:** единствена съдържателна корекция във §6, ред Mount object: изрично е записано source-derived inclusion condition target-UID ownership **OR** mounted in the UID namespace; двата атрибута остават отделни факти и не се извеждат един от друг. Не са променени subtype-specific attribution requirements, evidence criteria, classification rules, OPEN въпроси, статуси или authority boundaries. Обновени са заглавието и заключението към Draft 0.3. Draft 0.3 не е независимо прегледан и не е одобрен.
- **Draft 0.4:** четири договорени корекции след независим review на Draft 0.3, без промяна на останалата семантика, declared scope, source-derived условия, човешки решения или статуси: (F-01) §4 определя D10 record като finding-level child на Per-Class record с `finding_id` и `parent_per_class_record_ref`, без копиране на class-level `completeness_result`/`race_result`/`visibility_errors` като втори авторитетен набор; (F-02) `evidence_adequacy` е набор от приложими labels, без precedence или score; (F-03) header сочи Register Draft 0.14 като текущ навигационен документ, а Register 0.11 в §11 остава историческа source baseline; (Mount) в §6 условието за включване в observation scope е отделено от attribution evidence. Draft 0.4 не е независимо прегледан и не е одобрен; E2-D10 и HD-E2-03 остават OPEN.
- **Draft 0.5:** единствена семантична промяна във §4 lineage абзаца, след независим review на Draft 0.4 (F-01): `parent_per_class_record_ref` е каноничното ребро; Per-Class `finding_refs` е производен reverse index, възстановим от детските записи; разминаване е integrity/consistency грешка без тихо поправяне или автоматичен избор; корекцията е логическа и не избира schema/persistence/транзакционен модел. Per-Class Draft 0.3 не определя `finding_refs` като независимо авторитетно поле. Не са променени останалото съдържание, човешки решения или статуси; забележка N-01 от review на Draft 0.4 умишлено не е включена. Draft 0.4 запазва историческия си FAIL verdict. Draft 0.5 не е независимо прегледан и не е одобрен; E2-D10 и HD-E2-03 остават OPEN.
