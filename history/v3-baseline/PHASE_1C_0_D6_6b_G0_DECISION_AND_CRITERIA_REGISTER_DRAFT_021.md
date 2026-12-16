# Phase 1C-0 D6.6b — G0 Decision & Criteria Register (DRAFT 0.21)

**Статус:** WORKING REGISTER — NOT APPROVED.  
**G0:** OPEN. **D6.6b:** NOT APPROVED.  
**Основа:** M2 (синхронизирана редакция), G0-3 rev. с R30-E1/DB1, G0 Closure Assessment A2.  
**Обхват:** документална организация на G0 решенията и acceptance criteria. Не представлява приемане на политика/риск, G0 closure или разрешение за техническа работа.  
**Версия 0.8:** синхронизира E2 sub-register с Per-Class Enumeration & Failure Contract Draft 0.3 (допълващ proposal за E2-D04…D06 и D08) и E2-D09 Completion & Budget Proposal Draft 0.5. Запазва E2 G0 Design Specification Draft 0.1 като единствен canonical E2 G0 design source. Записва ChatGPT source-alignment review на D09 като НЕЗАВИСИМО НЕПОТВЪРДЕН; изискваният независим review и всички човешки решения остават OPEN. Не затваря критерии и не дава техническо разрешение.
**Версия 0.9:** записва независимия review на D09 Draft 0.5 (`FAIL — MATERIAL FINDINGS`, F-01 MAJOR) и минималната семантична корекция в Draft 0.6; не променя човешки решения или OPEN статуси.
**Версия 0.10:** синхронизира текущите препратки към D09 Draft 0.7, Human Decision Sheet Draft 0.3 и този Register Draft 0.10. Историческите препратки към source set-а за review (Sheet 0.2 / Register 0.8 / D09 0.5) се запазват като исторически факти. Не променя дизайн семантика, решения, статуси или разрешения.
**Версия 0.11:** записва съществуващия E2-D10 Attribution Proposal Draft 0.1 като supplementary document-only proposal и актуализира следващата документална стъпка към owner review на Draft 0.1. Не променя E2-D10, HD-E2-03 или други OPEN статуси; не представлява review, приемане, G0 closure или разрешение за изпълнение.
**Версия 0.12:** актуализира текущите D10 препратки от Draft 0.1 към синхронизирания Draft 0.3 и записва четирите корекции F-01…F-04 като документална история, без да ги представя като независим review или човешко приемане. Запазва E2-D10, HD-E2-03, всички други OPEN статуси и D6.6b NOT APPROVED; не променя критерии, policy или разрешения.

**Версия 0.13 (предходен кандидат):** коригира следващата Master препратка в §5 от R6.2 към R6.4, за да съвпада с provenance-corrected Master и тогавашния pointer-alignment комплект. Запазва се като исторически кандидат; не е приет.

**Версия 0.14 (предходен кандидат):** актуализира единствено §5 да сочи към Master R6.5 и така съгласува Register 0.14 с Master R6.5. Запазен е като предходен кандидат.
**Версия 0.15 (предходен кандидат):** синхронизира активните D10 препратки към Draft 0.5 и §5 към Master R6.6. Записва документалните review PASS резултати отделно от човешкото одобрение. Не променя D10 criteria, policy, human decisions, OPEN статуси или execution authority.
**Версия 0.16 (предходен кандидат):** синхронизира текущите Per-Class препратки от Draft 0.3 към Draft 0.5 (редове в G0-VAL-E2, §2.2 и §5). Draft 0.5 е WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED; E2-D04 §4 е потвърден от потребителя за документална интеграция, което не е техническо одобрение; E2-D04 остава OPEN; Draft 0.5 няма независимо техническо ревю. Актуализира и §5 „Следваща тясна документална стъпка“ към E2-D04 / Per-Class Draft 0.5 по решение на собственика от 2026-12-12 (D10 остава OPEN и pending). Не променя criteria, policy, human decisions, OPEN статуси или execution authority.
**Версия 0.18 (локален pointer-sync кандидат):** коригира текущия worksheet pointer в §2.2 от Human Decision Sheet Draft 0.3 към Draft 0.4 и отразява, че Draft 0.4 сочи към Register Draft 0.17; синхронизира следващата документална стъпка към paired Master R6.9. Не променя технически критерии, policy, човешки решения, OPEN статуси, authority или execution permission.
**Версия 0.19 (предходен локален pointer-sync кандидат):** синхронизира активните Per-Class препратки към Draft 0.11 в G0-VAL-E2, §2.2 и §5; записва резултата от Gemini targeted follow-up review на Draft 0.11 като PASS в рамките на четирите поставени проверки, без да го представя като пълно техническо одобрение или human acceptance; ADV-01 остава OPEN за E2-D05, а ADV-02 е разрешен в Draft 0.11. Сдвоява Register Draft 0.19 с Master R7.0 и Human Decision Sheet Draft 0.4. Не променя технически критерии, policy, човешки решения, OPEN/NOT APPROVED статуси, authority или execution permission; актуализира само документалните указатели и записва review disposition-а.

---

## 1. Правила за четене

- **PROPOSED** = предложен текст/критерий; не е приет.
- **NEEDS HUMAN DECISION** = изисква изрично решение на Emo.
- **NEEDS DESIGN / REVIEW** = липсва завършен документален критерий или независимо ревю.
- **G1/G2 EVIDENCE** = реално доказателство за по-късна фаза; не е условие за G0 само по себе си, освен ако източникът изрично не казва друго.
- **NOT A G0 PREREQUISITE** = остава OPEN/NOT EXECUTED, но не блокира G0 по M2.
- Нито един статус в този регистър не означава `ACTIVE`, `UNDER REVIEW` или `REVOKED` по M2 §2б. Тези статуси се използват само след изрично прието условно G0 решение.
- Предложен acceptance criterion не става одобрен, докато Emo не го приеме изрично.
- **DOCUMENTED FOR REVIEW** означава, че има проследим документален материал и извършен review; не означава policy acceptance, G0 approval или runtime proof.

## 2. G0 closure register

| ID | Област | Какво трябва да бъде решено/одобрено в G0 | Draft acceptance criterion (за преглед, не е приет) | Необходимо бъдещо доказателство / фаза | Текущ статус |
|---|---|---|---|---|---|
| G0-CN3-E1 | CN-3 начален режим | Дали CN3-X е приемлив за началния Phase 1C обхват и кои конкретни роли са включени | За всяка изрично изброена роля CN3-X се прилага: само изцяло неекспониран интервал се доставя; всяко пълно/частично пресичане с експониран интервал се отказва (`DENY`), без частично стесняване и без нов exposure. Няма мълчаливо допускане за идентичност. | Няма runtime evidence за самото E1 решение. CN3-E2 измерване и CN3-E3/E4 дизайн са само за бъдещ преход към CN3-Y. | **NEEDS HUMAN DECISION** — CN3-X е предложение; ролите не са приети. |
| G0-AW1 | Access Ledger writers | Одобрение на критерия за изчерпателност на writer inventory | Критерият трябва да изисква за всеки writer: идентичност/UID, процес, write path и типове записи; нито един writer извън одобрения списък не е допустим. | Реален writer inventory + идентичности на Lab; G1–G2 evidence. | **CRITERION DRAFT / NEEDS REVIEW** |
| G0-AW2 | Permissions / ACL / mounts | Одобрение на критерия за права и видимост | Критерият трябва да проверява права на ledger файла и директорията, ACL и mount visibility; само AW-1 writers могат да пишат; principals нямат видимост/достъп до ledger. Не се променят права в рамките на този регистър. | Read-only измерване на реални права/ACL/mounts; G1–G2 evidence. | **CRITERION DRAFT / NEEDS REVIEW** |
| G0-AW3 | FD-OWNERSHIP | Одобрение на статичния критерий за всеки principal-start path | За всеки реален път, който стартира principal, статичният преглед доказва, че writable ledger FD и L не се наследяват; обхватът на start paths трябва да е изчерпателен. | Проверка на реалните principal-start paths; G1–G2 evidence. | **CRITERION DRAFT / NEEDS REVIEW** |
| G0-AW5 | Concurrent writer boundary | Одобрение на границите на откриване и остатъчния риск | Документът трябва точно да посочва какво откриват `(seq, head)` + replay и какво не откриват; временна конкурентна намеса, която може да остане неоткрита, не се представя като предотвратена. | Реална проверка спрямо одобрения критерий; G1–G2 evidence. | **NEEDS DESIGN / REVIEW + HUMAN RISK ACCEPTANCE** |
| G0-VAL-E2 | VERIFY-AT-LEASE E2 surface | Одобрение на точната read-only surface, declared-scope/actual-coverage contract, per-class enumeration/completeness/race/visibility criteria, result classification/aggregation, fail-closed правила и evidence contract при всяко UID lease | E2 проверява само изрично одобрената и декларирана surface; declared scope се записва отделно от actual coverage. За всеки задължителен клас се дефинират target relation, read-only observation method, completeness, race/visibility handling и evidence. Mandatory class set се определя само от изрично одобрения declared scope; нерешен клас не се изключва мълчаливо. Pending signals/timers остават предмет на E2-D07. За Process класа enumeration completeness и attribution certainty са отделни измерения: ако нерешен UID namespace/mapping или process-versus-thread credential semantics могат да променят target-UID finding set, Process class не може да бъде `COMPLETE_NO_FINDING` и не може да подкрепя `CLEAN_WITHIN_DECLARED_SCOPE`; от неразрешена comparison semantics не се извежда non-match. Тези зависимости остават OPEN по E2-D03/E2-D11 и Per-Class Draft 0.12 §§4.5–4.7. Резултатите се класифицират per-class; residual finding → UID `QUARANTINED`, без cleanup/reissue; incomplete/error/timeout/attribution uncertainty → fail-closed по предложената посока. `CLEAN_WITHIN_DECLARED_SCOPE` не е универсална гаранция и не е BL recovery proof. Overall-result aggregation остава изрично OPEN до отделно решение. E2 observation/result evidence е отделено от downstream disposition/action evidence; точният downstream lifecycle owner остава OPEN. Access Ledger остава authority за exclusivity; E2 не извършва lifecycle/ledger действия. | E2 е G0 design criterion. Реални остатъчни обекти и negative controls са отделен E3(b) G1/G2 evidence ред, OPEN / NOT EXECUTED и само след отделно изрично разрешение. | **DOCUMENTED FOR REVIEW / NEEDS DESIGN REVIEW + HUMAN ACCEPTANCE.** Консолидираната E2 G0 Design Specification Draft 0.1 остава canonical design source. `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_12.md` е текущият supplementary WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED за E2-D04…D06 и D08. Draft 0.12 запазва предложеното `SEMANTICS_UNRESOLVED` само за Process gate-а, отделното `completeness_result = COMPLETE`, fail-closed правилото и липсата на overall-result mapping/precedence; ADV-01 за E2-D05 остава OPEN и изисква отделен subtype contract. Gemini targeted follow-up review на Draft 0.11 е PASS по четирите поставени въпроса; това не е пълен технически sign-off или human acceptance. SHA-256: `b8096747fc8a61abdd301cc7ceb49d18a839d3c95ccb5012b1555f15bf57a79b` (77,692 bytes; 627 lines; locally verified). E2-D04 остава OPEN. `PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_07.md` е PROPOSED / NOT APPROVED; ChatGPT source-alignment pass не е независим sign-off. E2-D01…D12 и трите cross-cutting OPEN точки остават OPEN; G0-VAL-E2 не е затворен. |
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

## 2.2 E2 sub-register — консолидиран review target: VERIFY-AT-LEASE E2 G0 Design Specification Draft 0.1

**Текущ canonical design target:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md` (единствен canonical E2 G0 design source).  
**Историческа lineage:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_SURFACE_SPEC_DRAFT_03.md` и `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_CONTRACT_DRAFT_01.md`; те са source documents за консолидацията, не паралелни текущи E2 design sources. Independent Review Draft 0.1 е исторически review input; Consistency Review Draft 0.2 е исторически checkpoint.  
**Статус:** DOCUMENTED FOR REVIEW — NOT APPROVED. Консолидираната спецификация събира source-derived minimum logical surface, declared scope/actual coverage, per-class enumeration contract, result-integrity, authority boundary и evidence separation. Това е напредък в документалната определеност, не policy acceptance, затваряне на E2 или runtime evidence.

**Текущи допълващи предложения (не заменят canonical Design Spec):**
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_12.md` — текущият E2-D04…D06/D08 supplementary WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED. Draft 0.12 запазва Process-only `SEMANTICS_UNRESOLVED`, отделното `completeness_result = COMPLETE`, fail-closed gate-а и липсата на overall-result mapping/precedence; Gemini targeted follow-up review е PASS по четирите поставени проверки, не пълен технически sign-off или human acceptance. ADV-01 остава OPEN за E2-D05 subtype contract; UID namespace/mapping и process/thread credential semantics също остават OPEN. SHA-256: `b8096747fc8a61abdd301cc7ceb49d18a839d3c95ccb5012b1555f15bf57a79b` (77,692 bytes; 627 lines; locally verified). Drafts 0.3–0.11 се запазват като исторически версии.
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_NAMESPACE_AND_TASK_CREDENTIAL_SEMANTICS_ANALYSIS_DRAFT_02.md` — текущият supporting technical analysis за двете E2-D04 semantic dependencies; TECHNICAL ANALYSIS — WORKING DOCUMENT — NOT APPROVED. Draft 0.2 добавя proc-status open-time UID rendering coordinate frame и overflow handling, уточнява thread-group/TGID срещу PGID и запазва task-level credential evidence като неприета техническа препоръка. SHA-256: `62fa206f39d08d55388f95a92c1ea0d54e3425c570f22be7480c039402d31610` (30,697 bytes; 346 lines; locally verified).
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_NAMESPACE_AND_TASK_CREDENTIAL_SEMANTICS_ADVERSARIAL_REVIEW_DRAFT_01.md` — ChatGPT adversarial review на Analysis Draft 0.1; verdict `PASS WITH MATERIAL FINDINGS`; F-01 MODERATE (proc status UID rendering namespace), F-02 MODERATE (thread-group/TGID vs PGID), F-03 MINOR (thread-group user-namespace consistency). Това не е независим външен sign-off или техническо приемане. SHA-256: `ee62ded4c8c10ab914197be8fc817cbe3f56035054debf44ba94b264751576a3` (13,577 bytes; 149 lines; locally verified).
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_07.md` — E2-D09; WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED. ChatGPT source-alignment review е извършен спрямо текущия source set, но не представлява независим review или човешко приемане.
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D10_ATTRIBUTION_PROPOSAL_DRAFT_05.md` — E2-D10; WORKING TECHNICAL DESIGN PROPOSAL — PROPOSED / NOT APPROVED. Draft 0.5 запазва корекциите от Draft 0.3 и добавя канонично lineage ребро `parent_per_class_record_ref`; Per-Class `finding_refs` е производен reverse index, възстановим от child records; несъответствие се отчита и запазва без мълчалива поправка. Независимият документален review на ChatGPT и отделният review на колегата са PASS; това не е human policy approval или E2-D10 closure. SHA-256: `89cfd37e94b705cc6a157ec170ff7fdec5d476609525dd3695ae3e4e5602046c`. E2-D10 и HD-E2-03 остават OPEN.
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_06.md` — текущият worksheet; pointer-only revision, чийто header сочи към Register Draft 0.21. Всички HD-E2-01…08 остават OPEN; worksheet-ът не представлява human acceptance или G0 approval.

| ID | Обхват | Резултат от документалния review | Какво остава необходимо за G0 |
|---|---|---|---|
| E2-D01 | Scratch/work roots и shared writable paths | Назовани са principal scratch/work root, shared writable locations, `/tmp`, `/var/tmp`, `/dev/shm`; точните principal/shared paths не са зададени | Изчерпателен path inventory, recursion/subdirectory, symlink и mount-point правила |
| E2-D02 | Nested/bind/overlay/dynamic mounts | tmpfs/overlay/bind mount класовете са включени; липсва точен traversal и handling на динамични промени | Приет mount traversal, nested mount handling и правило за непълна видимост |
| E2-D03 | Host/target namespaces | Запазено е изискването за целия `/proc`, а не само последния principal cgroup; не е заявена недоказана host-wide coverage | Изчерпателен PID/procfs, mount, IPC и socket namespace scope и изрични exclusions |
| E2-D04 | Process enumeration и UID attribution | Per-Class Draft 0.12 предлага enumeration на всеки process entry в пълния `/proc` view, който одобреният observation context трябва да expose-не; не допуска ограничение до последния principal cgroup или subset. Enumeration completeness и attribution certainty са отделни: ако нерешен UID namespace/mapping или process-versus-thread credential semantics могат да променят target-UID finding set, `COMPLETE_NO_FINDING` и `CLEAN_WITHIN_DECLARED_SCOPE` са забранени. UID namespace/mapping и process/thread/task credential semantics остават изрично OPEN; това е предложен gate, не тяхно разрешаване. Draft 0.11 въвежда per-class `SEMANTICS_UNRESOLVED` за завършена Process enumeration без видим candidate при блокираща OPEN semantic dependency; запазва `completeness_result = COMPLETE`, без overall mapping или precedence. Gemini targeted follow-up review на Draft 0.11 върна PASS по четирите зададени проверки; това не е техническо одобрение или human acceptance. ADV-01 относно E2-D05 е оставен OPEN за отделния subtype contract. Конкретният enumeration/snapshot метод, process identity/PID reuse, credential-change/race boundary и completeness evidence остават OPEN. ChatGPT adversarial review на UID Namespace/Task-Credential Analysis Draft 0.1 е `PASS WITH MATERIAL FINDINGS`: F-01 MODERATE за proc-status UID rendering coordinate frame; F-02 MODERATE за thread-group/TGID срещу PGID терминология; F-03 MINOR за user-namespace consistency в thread group. Analysis Draft 0.2 адресира тези три документални findings и добавя overflow UID ambiguity. Draft 0.2 все още е working analysis, не е външно независимо приет и не решава owner-level изборите. E2-D04, E2-D03 и E2-D11 остават OPEN.| Независим review и човешко приемане на метода и границите; изрично решение/приемане на UID mapping и process/thread semantics; completeness, race и visibility критерии; E2-D03/E2-D11 dependencies остават OPEN |
| E2-D05 | memfd, POSIX/SysV IPC, abstract AF_UNIX, message queues | Категориите са изброени | Enumeration, visibility и ownership/attribution критерий за всеки тип |
| E2-D06 | `at`, `cron`, transient systemd | Категориите са изброени | Задължителни подтипове, ownership и критерий за пълнота |
| E2-D07 | Pending signals/timers | Запазено е условното източниково формулиране „където са приложими и проверими“ | Изрично решение дали са задължителни; ако да — точен обхват и наблюдаемост |
| E2-D08 | Permission/visibility failures и races | Непроверена задължителна област не се представя като clean | Точни failure classes, snapshot boundary и класификация на race/visibility gaps |
| E2-D09 | Timeout/budget и completion | `TIMEOUT` и `INCOMPLETE` са дефинирани като предложени резултати; няма приета стойност | Независимият review на D09 Draft 0.5 е `FAIL — MATERIAL FINDINGS` по F-01: Draft 0.5 неправилно изключва timeout като причина за `INCOMPLETE`. Draft 0.6 коригира тази материална семантична грешка и запазва едновременното записване на `TIMEOUT` и `INCOMPLETE` без mapping/precedence. Draft 0.7 е само pointer-sync revision и пренася корекцията без промяна на семантиката. F-02…F-06 са non-material и не са включени в минималната корекция; F-07 остава optional. Приет completion criterion, benchmark evidence и човешко HD-E2-04 решение остават необходими; числов budget остава OPEN. |
| E2-D10 | Residual vs legitimate object; attribution uncertainty | `ATTRIBUTION_UNCERTAIN` е отделен резултат; D10 Draft 0.5 запазва отделните оси за target-UID relation и object role, subtype-specific evidence и положително evidence за `EXCLUDED`. В §4 lineage е определено `parent_per_class_record_ref` като канонично child→parent ребро; Per-Class `finding_refs` е производен reverse index, възстановим от child records; несъответствие се запазва като integrity/consistency error без silent repair. ChatGPT independent documentary review и отделният colleague review на Draft 0.5 са PASS. Това остава PROPOSED / NOT APPROVED; няма универсален numeric threshold, allowlist или D6E/R16 mapping. | Human policy/residual-risk decision по HD-E2-03; subtype-specific evidence attributes и corroboration/exclusion thresholds; всички mappings/последствия остават OPEN. |
| E2-D11 | Privileges/visibility | Спецификацията не твърди coverage отвъд реалната видимост на observer; не разрешава права | Минимален read-only visibility/privilege contract; fail-closed при липса на необходимата видимост |
| E2-D12 | Root/M2 и други exclusions | Root/M2 са посочени като извън защитната граница; GP3 не е гарантирана | Отделно човешко приемане по G0-JA и точен запис на останалите exclusions |

### E2 cross-cutting OPEN points (допълват, но не заменят E2-D01…D12)

| Област | Резултат от Design Contract Draft 0.1 | Какво остава необходимо за G0 |
|---|---|---|
| Overall-result aggregation/precedence | Изрично е посочено, че различни per-class outcomes могат да съществуват едновременно; не е зададен приоритет | Отделно дефиниране и review на aggregation/precedence или изрично прието ограничение/остатъчен риск; без silent clean path |
| Evidence schema и persistence location | Предложен е минимален набор evidence fields | Одобрена точна schema и persistence boundary, без втори source of truth за exclusivity/lifecycle |
| Owner/reviewer roles | Ролите не са определени от наличните източници | Изрично определяне на отговорници и независим reviewer; не се назначават по предположение |

Тези точки са допълнителни cross-cutting OPEN items, извлечени първоначално от Design Contract Draft 0.1 и консолидирани в E2 G0 Design Specification Draft 0.1. Те не преномерират и не затварят E2-D01…D12.

### E2 result classification и lifecycle граници

Документалният review на консолидираната E2 G0 Design Specification Draft 0.1 установи, че тя запазва шест отделни резултата:
- `CLEAN_WITHIN_DECLARED_SCOPE`;
- `RESIDUAL_FOUND`;
- `INCOMPLETE`;
- `ERROR`;
- `TIMEOUT`;
- `ATTRIBUTION_UNCERTAIN`.

Те са предложени classifications, а не приета operational policy. Спецификацията правилно запазва следните граници:

1. `CLEAN_WITHIN_DECLARED_SCOPE` означава само, че няма finding в декларираната и успешно проверена surface; не е универсална гаранция и не е BL-1/BL-2 recovery proof.
2. `RESIDUAL_FOUND` води по предложената fail-closed посока до `QUARANTINED`, без автоматично cleanup или reissue.
3. `INCOMPLETE`, `ERROR` и `TIMEOUT` не се третират като clean; UID остава unavailable по предложената fail-closed посока.
4. `ATTRIBUTION_UNCERTAIN` остава отделен E2 резултат; няма автоматично mapping към R16 „impossible attribution“ или D6E `unattributed`/`conflicting`.
5. E2 е read-only и не извършва process termination, cleanup, `recover_uncertain`, ledger close или pool lifecycle transition.
6. Access Ledger остава единственият source of truth за exclusivity; E2 evidence не създава втори lifecycle authority.

**Cross-document review:** Консолидираната E2 G0 Design Specification Draft 0.1 запазва границите, съпоставени с E2/BL/D6E Alignment Note Draft 0.1, BL-1/BL-2 Recovery Decision Tree Draft 0.1 и D6E Trigger / Authority Matrix Draft 0.3. F-01/F-02 са отразени чрез разделяне на E2 observation/result от downstream lifecycle disposition/action; E2 не извършва lifecycle transition, а точният downstream owner остава OPEN. F-03 е отразен: mandatory class set произтича само от одобрен declared scope; pending signals/timers остават E2-D07. Не е установено основание за сливане на E2 attribution uncertainty с D6E/R16 attribution термините или за използване на E2 като holder-termination proof.

**Review conclusion:** Консолидираната Draft 0.1 е единният текущ E2 G0 design source. Overall-result aggregation/precedence остава OPEN; evidence schema/persistence location и owner/reviewer roles/lifecycle authority също остават OPEN. E2-D01…D12 не са затворени; exact path/namespace/method/visibility/budget/attribution решенията и G0-JA acceptance липсват. Consistency Review Draft 0.2 не открива материално противоречие между тези три E2 документа, но не затваря нито един OPEN ред. Няма G0 approval, policy acceptance или runtime proof.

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
6. **G0-VAL-E2:** приемат ли се консолидираната E2 G0 Design Specification Draft 0.1, точната E2 surface, declared-scope/actual-coverage границите, mandatory class set, per-class criteria, шестте result semantics, overall-result aggregation, разделянето на observation/disposition evidence, evidence schema/persistence, downstream authority owner и остатъчните рискове след разрешаване на E2-D01…D12 и cross-cutting OPEN точките и независимо review? Draft 0.1 е само документ за review, не е човешко приемане.
7. **Conditional decisions:** кои конкретни условия и остатъчни рискове Emo желае да приеме условно по M2 §2б? Няма предварително попълнени записи.

## 5. Следваща документална стъпка

Canonical E2 G0 design source остава `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md`. E2 Surface Specification Draft 0.3 и E2 G0 Design Contract Draft 0.1 остават историческа lineage. E2 Independent Review Draft 0.1 и Consistency Review Draft 0.2 са исторически review inputs/checkpoints.

Текущите supplementary proposals са Per-Class Contract Draft 0.12 за E2-D04…D06/D08 и D09 Completion & Budget Proposal Draft 0.7 за E2-D09. Per-Class Draft 0.12 остава WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED. Gemini targeted follow-up review на Draft 0.11 върна PASS по четирите изрично поставени проверки; Gemini преди това е прегледал Draft 0.10, затова този резултат е ограничен follow-up review, а не напълно blind independent sign-off, technical approval или human acceptance. ADV-02 е разрешен в Draft 0.11; ADV-01 остава OPEN и е отложен към E2-D05 subtype-specific ownership/attribution contract. UID namespace/mapping и process/thread credential semantics остават OPEN; E2-D04 остава OPEN.

Независимият documentary review `E2-D09-INDEPENDENT-REVIEW-01` на D09 Draft 0.5 спрямо canonical E2 Design Spec Draft 0.1, Per-Class Contract Draft 0.3, Human Decision Sheet Draft 0.2 и Register Draft 0.8 завърши с `FAIL — MATERIAL FINDINGS` по F-01. Минималната корекция е записана в D09 Draft 0.6; Draft 0.7 синхронизира само текущите документни препратки. F-02…F-06 са non-material и не са включени в тази корекция; F-07 остава optional. Прегледът на Draft 0.5 не се представя като PASS за Draft 0.6 или Draft 0.7.

E2-D10 Attribution Proposal Draft 0.5 е текущият синхронизиран supplementary document-only proposal. Той запазва разделянето между observed object, target-UID relation и object role, subtype-specific evidence и положително evidence за `EXCLUDED`. Спрямо Draft 0.4 единствената семантична промяна е уточняването на lineage authority: `parent_per_class_record_ref` е каноничното child→parent ребро, а Per-Class `finding_refs` е производен reverse index. ChatGPT independent documentary review и отделният colleague review на Draft 0.5 са PASS. Тези review резултати не представляват human policy approval; Draft 0.5 остава PROPOSED / NOT APPROVED. Не се въвеждат универсален numeric threshold, allowlist или mapping към D6E/R16.

**Следваща тясна документална стъпка:** owner review на E2-D04 UID Namespace and Task-Credential Semantics Analysis Draft 0.2 заедно с Adversarial Review Draft 0.1. Фокусът е върху трите findings и owner-level семантичните въпроси: authoritative namespace на lease target UID; приет common comparison namespace; process-leader или task-level credential evidence unit. Draft 0.2 е корекция на анализа, не прието решение и не е повторно независимо/външно одобрена. Преди Per-Class Draft 0.12 да бъде променян, трябва да има ясно owner decision там, където се изисква човешки избор; E2-D04/E2-D03/E2-D11 и HD-E2-07 остават OPEN. Human Decision Sheet не се попълва вместо собственика; не се променя нито един OPEN статус или execution permission.

E2-D01…D03/D11 inventory-dependent scope остава отделно и изисква изрично разрешение за read-only Lab inventory. HD-E2-01…08 остават изрични човешки решения. Няма разрешение за Claude task, Lab inventory, execution, runtime действия или Phase 1C-1.


**Версия 0.20 (локален pointer-sync кандидат):** след owner documentary review на предходния четиридокументен комплект актуализира текущите указатели към Per-Class Draft 0.12 и Human Decision Sheet Draft 0.5; сдвоява този Register с Master R7.1. Записва, че DOC-01 е адресиран в Per-Class Draft 0.12 (актуални header pointers и вече завършен review step), DOC-02 е адресиран чрез pointer-only Sheet Draft 0.5, а DOC-03 е актуализиран в Master R7.1 така, че owner-reported upload-ът да се отнася само до предходния R7.0 комплект; новите R7.1 кандидати са локални и не се твърди, че са качени в Lab. Не променя критерии, техническа семантика, human decisions, OPEN/NOT APPROVED статуси, authority или execution permission.

## 6. Change / evidence log

- Draft 0.3 запазва G0 closure register и D6E sub-register от Draft 0.2.
- Draft 0.4 актуализира E2 sub-register въз основа на E2 G0 Design Contract Draft 0.1 и E2 Surface Specification Draft 0.3.
- Draft 0.5 установява `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md` като единствен текущ E2 G0 design review target; предходните E2 документи остават lineage.
- Draft 0.5 изрично записва F-01/F-02 separation на E2 observation/result и downstream disposition/action, като downstream lifecycle owner остава OPEN.
- Draft 0.5 записва F-03 mandatory class set само от одобрен declared scope; pending signals/timers остават E2-D07.
- Добавени са три cross-cutting OPEN точки: overall-result aggregation/precedence, evidence schema/persistence location и owner/reviewer roles; те не заменят E2-D01…D12.
- E2-D01…D12 са отразени като OPEN; не е маркирано нито едно решение като прието или затворено.
- Запазено е разграничението E2 G0 design criterion срещу E3(b) G1/G2 evidence и AW-4 отделен G1/G2 evidence ред.
- Draft 0.6 актуализира §5 спрямо наличните E2 design, human decision и consistency review документи; не променя критериите или approval статусите.
- Draft 0.7 регистрира E2 Per-Class Enumeration & Failure Contract Draft 0.1 като допълващ proposal за E2-D04…D06 и D08; canonical E2 Design Specification не се заменя.
- Draft 0.8 синхронизира supplementary proposal references към Per-Class Draft 0.3 и D09 Draft 0.5; статутите остават PROPOSED / NOT APPROVED и OPEN.
- Draft 0.7 не затваря E2-D04…D06/D08 или други OPEN редове; proposal-ът очаква независимо review.
- Запазени са E2 / BL-1/BL-2 / D6E authority и lifecycle границите.
- G0-VAL-E2 и G0-D6E остават OPEN; G0 остава OPEN; D6.6b остава NOT APPROVED.
- Не са изпълнявани команди, тестове, DB/Lab/runtime операции или промени.
- Не е дадено разрешение за Claude execution, sandbox implementation, Phase 1C-1, Production, commit или push.

- Draft 0.8 синхронизира E2 sub-register с Per-Class Contract Draft 0.3 и D09 Completion & Budget Proposal Draft 0.5.
- Записва ChatGPT source-alignment review на D09 като documentary consistency review, не като независим reviewer sign-off.
- Актуализира Human Decision Sheet reference към Draft 0.2; не попълва нито едно човешко решение.
- E2-D01…D12, трите cross-cutting точки, HD-E2-01…08, G0-VAL-E2 и G0 остават OPEN; D6.6b остава NOT APPROVED.
- Не се дава execution authority и не се разрешава Lab/DB/runtime работа.

- **Draft 0.19 (локален pointer-sync кандидат):** актуализира текущите Per-Class препратки в G0-VAL-E2, §2.2 и §5 към Draft 0.11; записва Gemini targeted follow-up PASS по четирите поставени проверки, без да го представя като пълно техническо одобрение или human acceptance; ADV-02 е разрешен, ADV-01 остава OPEN за E2-D05. Сдвоява Register Draft 0.19 с Master R7.0 и непроменения Human Decision Sheet Draft 0.4. Per-Class Draft 0.11 SHA-256 е локално проверен: `feb4124be9b5b14e4b4fd761b850dcabd3ea0a3c3d72c73878fcaa8050baeeca` (76,194 bytes; 620 lines). Източниковите Register 0.18 и Master R6.9 бяха прочетени чрез пълния Files text export; raw-byte материализацията им не беше достъпна, затова не се твърди byte-for-byte baseline verification. Не се променят технически/човешки решения, OPEN/NOT APPROVED статуси, authority или execution permission. Не са извършвани Lab/DB/runtime операции, тестове, Project upload, commit или push.

## 7. Ограничения

- Не са изпълнявани команди, тестове, DB заявки или Lab/Production операции.
- Не е променян код, ledger, permissions, ACL, mounts, users, systemd units или runtime.
- Не е дадено разрешение за sandbox implementation, Phase 1C-1, Production, commit или push.
- Не се променят OPEN статуси и не се маркира G0 като затворен.
- D6E-MX-AC01…AC12 остават PROPOSED / NOT APPROVED.
- E2-D01…D12 и трите cross-cutting OPEN точки остават OPEN; консолидираната E2 G0 Design Specification Draft 0.1 е DOCUMENTED FOR REVIEW, NOT APPROVED; Surface Specification Draft 0.3 и Design Contract Draft 0.1 са запазени като lineage.
- Регистърът е работна чернова и подлежи на review/изрично приемане.


- Draft 0.9 records independent review `E2-D09-INDEPENDENT-REVIEW-01` of D09 Draft 0.5: `FAIL — MATERIAL FINDINGS`, with MAJOR finding F-01 and non-material findings F-02…F-06; F-07 is optional.
- D09 Draft 0.6 contains the minimal correction for F-01 only. It preserves simultaneous `TIMEOUT` and `INCOMPLETE` facts without choosing mapping or precedence. The review verdict for Draft 0.5 is not represented as a PASS for Draft 0.6.
- E2-D09, HD-E2-04/05/07, G0-VAL-E2, G0, all HD-E2-01…08 and E2-D01…D12 remain OPEN; D6.6b remains NOT APPROVED. No execution permission or human decision is created.
- No Lab/DB/runtime/code/test/permission/production operation, commit or push was performed.


- Draft 0.10 synchronizes current document pointers: D09 Draft 0.7, Human Decision Sheet Draft 0.3, and Register Draft 0.10. Historical references to the exact D09 Draft 0.5 review source set (Sheet Draft 0.2 / Register Draft 0.8) are intentionally retained as historical lineage.
- D09 Draft 0.7 is a pointer-only revision of the F-01-corrected Draft 0.6; no semantic or approval change is implied.
- All E2-D01…D12, cross-cutting items, HD-E2-01…08, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED. No execution permission, human decision, Lab operation, commit or push is created.


- Draft 0.11 records E2-D10 Attribution Proposal Draft 0.1 as a supplementary document-only proposal and changes the next documentary action to owner review. No independent review, human acceptance or status transition is implied.
- Draft 0.12 updates current D10 pointers to Draft 0.3; records the four incorporated documentary corrections without calling the colleague review independent; explicitly avoids claiming the Human Decision Sheet pointer is current (its header still names Register Draft 0.10); and keeps Register 0.11 unchanged as the prior baseline.
- All E2-D01…D12, cross-cutting items, HD-E2-01…08, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED. No execution permission, human decision, Lab operation, commit or push is created.
- Draft 0.12 is a pointer/status synchronization candidate only: current D10 references now identify Draft 0.3; no OPEN status, criterion, acceptance, authority or execution boundary changes.
- Draft 0.13 corrects the §5 next-step pointer from Master R6.2 to Master R6.4 so the Register and Master candidate versions form one consistent review set; no technical content, criterion, human decision, OPEN status, authority or execution boundary changes.
- Draft 0.14 updates only the §5 next-step pointer from Master R6.4 to Master R6.5, pairing Register 0.14 with Master R6.5; no technical content, criterion, human decision, OPEN status, authority or execution boundary changes.

- **Draft 0.15:** синхронизира активните D10 pointers от Draft 0.3 към Draft 0.5 и paired Master pointer от R6.5 към R6.6; записва двата документални PASS резултата без да ги представя като human approval. Не променя E2-D10/HD-E2-03/G0/G0-VAL-E2/D6.6b статуси, criteria, policy или execution authority. Draft 0.5 SHA-256: `89cfd37e94b705cc6a157ec170ff7fdec5d476609525dd3695ae3e4e5602046c`.

- **Draft 0.16:** синхронизира текущите Per-Class препратки (G0-VAL-E2 ред, §2.2, §5) от Draft 0.3 към Draft 0.5 и записва в §5 E2-D04 / Per-Class Draft 0.5 като избрана от собственика (2026-12-12) следваща стъпка; паралелно с Master R6.7. Не променя E2-D04/E2-D05/E2-D06/E2-D08/E2-D10/HD-E2-01…08/G0/G0-VAL-E2/D6.6b статуси, criteria, policy или execution authority. Draft 0.5 SHA-256: `cb3a57df6fd0a8ad0adabcacf400cd7f42e242c13eeee2bfe7a44e88b4aee8a4`.
- **Draft 0.16 (уточнение):** в §2.2 ред E2-D04 колоната „Резултат от документалния review“ е уточнена спрямо Per-Class Draft 0.5 (предложени, но неприети граници за snapshot/enumeration и race handling). Не променя колоната „Какво остава необходимо за G0“, статуси, criteria, human decisions или execution authority.


- **Draft 0.17 (локален pointer-sync кандидат):** актуализира текущите Per-Class препратки към Draft 0.9 в G0-VAL-E2, §2.2 и §5; добавя към E2-D04 изричното разграничение между enumeration completeness и attribution certainty и OPEN зависимостите за UID namespace/mapping и process/thread credential semantics; записва, че тези нерешени зависимости, когато могат да променят finding set, блокират `COMPLETE_NO_FINDING` и CLEAN. Записва ChatGPT source-alignment review на Draft 0.9 като PASS за техническа съгласуваност, без technical approval или human acceptance. Синхронизира указателите към Human Decision Sheet Draft 0.4 и paired Master R6.8. E2-D01…D12, HD-E2-01…08, трите cross-cutting точки, G0-VAL-E2 и G0 остават OPEN; D6.6b остава NOT APPROVED. Не променя policy, human decisions, authority или execution permission.

- **Draft 0.18 (локален pointer-sync кандидат):** отстранява F-08, като §2.2 вече сочи към Human Decision Sheet Draft 0.4 и правилния worksheet pointer към Register Draft 0.17; §5 сочи към paired Master R6.9. Sheet Draft 0.4 и Per-Class Draft 0.9 не са променяни. Запазва всички OPEN/NOT APPROVED статуси и всички authority/execution граници.


**Версия 0.21 (локален документален continuity кандидат):** добавя E2-D04 UID Namespace and Task-Credential Semantics Analysis Draft 0.2 и ChatGPT Adversarial Review Draft 0.1 като текущи supporting review documents; записва verdict `PASS WITH MATERIAL FINDINGS` за Draft 0.1 и че F-01…F-03 са адресирани документално в Draft 0.2, което все още не е повторно независимо/външно прието. Запазва UID namespace authority, comparison namespace, task credential unit, task coverage, race/visibility и reviewer authority като OPEN. Сдвоява Register Draft 0.21 с Human Decision Sheet Draft 0.6 и Master R7.2. Отбелязва owner-reported upload само за Analysis Draft 0.1; Draft 0.2 и adversarial review са нови локални файлове и upload-ът им не се твърди. Не променя E2-D04, E2-D03, E2-D11, HD-E2-07, G0-VAL-E2, G0, D6.6b, human decisions, authority или execution permission.
