# Phase 1C-0 D6.6b --- G0 Decision & Criteria Register (DRAFT 0.60)

**Статус:** WORKING REGISTER --- NOT APPROVED.\
**G0:** OPEN. **D6.6b:** NOT APPROVED.\
**Основа:** M2 (синхронизирана редакция), G0-3 rev. с R30-E1/DB1, G0
Closure Assessment A2; Claude-reported bounded V3 source trace for
E2-D04.\
**Обхват:** документална организация на G0 решенията и acceptance
criteria. Не представлява приемане на политика/риск, G0 closure или
разрешение за техническа работа.\

**Текущи authority pointers (Draft 0.60 local candidate):**
- Master Continuity R10.12.
- Human Decision Sheet Draft 0.44 (filename suffix 45).
- Access Ledger Launch-Writer Integration Contract Draft 2.4.
- Production V3 Integration Design Proposal Draft 0.8.
- Supporting UID Producer/Broker Invocation-Binding Contract Draft 0.6;
only §§2 and 4 are relied on; §3 candidate sequence is NOT ADOPTED.
- Claude Independent Documentary Review Task Draft 0.6 (historical review task for the R10.11 package; successor review task not prepared in this repair).

Тези файлове са локални кандидати; upload в Lab не е потвърден.

### Historical version lineage --- Versions 0.8--0.19 (superseded snapshots)

**Версия 0.8:** синхронизира E2 sub-register с Per-Class Enumeration &
Failure Contract Draft 0.3 (допълващ proposal за E2-D04...D06 и D08) и
E2-D09 Completion & Budget Proposal Draft 0.5. Запазва E2 G0 Design
Specification Draft 0.1 като единствен canonical E2 G0 design source.
Записва ChatGPT source-alignment review на D09 като НЕЗАВИСИМО
НЕПОТВЪРДЕН; изискваният независим review и всички човешки решения
остават OPEN. Не затваря критерии и не дава техническо разрешение.
**Версия 0.9:** записва независимия review на D09 Draft 0.5
(`FAIL — MATERIAL FINDINGS`, F-01 MAJOR) и минималната семантична
корекция в Draft 0.6; не променя човешки решения или OPEN статуси.
**Версия 0.10:** синхронизира текущите препратки към D09 Draft 0.7,
Human Decision Sheet Draft 0.3 и този Register Draft 0.10. Историческите
препратки към source set-а за review (Sheet 0.2 / Register 0.8 / D09
0.5) се запазват като исторически факти. Не променя дизайн семантика,
решения, статуси или разрешения. **Версия 0.11:** записва съществуващия
E2-D10 Attribution Proposal Draft 0.1 като supplementary document-only
proposal и актуализира следващата документална стъпка към owner review
на Draft 0.1. Не променя E2-D10, HD-E2-03 или други OPEN статуси; не
представлява review, приемане, G0 closure или разрешение за изпълнение.
**Версия 0.12:** актуализира текущите D10 препратки от Draft 0.1 към
синхронизирания Draft 0.3 и записва четирите корекции F-01...F-04 като
документална история, без да ги представя като независим review или
човешко приемане. Запазва E2-D10, HD-E2-03, всички други OPEN статуси и
D6.6b NOT APPROVED; не променя критерии, policy или разрешения.

**Версия 0.13 (предходен кандидат):** коригира следващата Master
препратка в §5 от R6.2 към R6.4, за да съвпада с provenance-corrected
Master и тогавашния pointer-alignment комплект. Запазва се като
исторически кандидат; не е приет.

**Версия 0.14 (предходен кандидат):** актуализира единствено §5 да сочи
към Master R6.5 и така съгласува Register 0.14 с Master R6.5. Запазен е
като предходен кандидат. **Версия 0.15 (предходен кандидат):**
синхронизира активните D10 препратки към Draft 0.5 и §5 към Master R6.6.
Записва документалните review PASS резултати отделно от човешкото
одобрение. Не променя D10 criteria, policy, human decisions, OPEN
статуси или execution authority. **Версия 0.16 (предходен кандидат):**
синхронизира текущите Per-Class препратки от Draft 0.3 към Draft 0.5
(редове в G0-VAL-E2, §2.2 и §5). Draft 0.5 е WORKING TECHNICAL DESIGN
PROPOSAL --- NOT APPROVED; E2-D04 §4 е потвърден от потребителя за
документална интеграция, което не е техническо одобрение; E2-D04 остава
OPEN; Draft 0.5 няма независимо техническо ревю. Актуализира и §5
„Следваща тясна документална стъпка" към E2-D04 / Per-Class Draft 0.5 по
решение на собственика от 2026-12-12 (D10 остава OPEN и pending). Не
променя criteria, policy, human decisions, OPEN статуси или execution
authority. **Версия 0.18 (локален pointer-sync кандидат):** коригира
текущия worksheet pointer в §2.2 от Human Decision Sheet Draft 0.3 към
Draft 0.4 и отразява, че Draft 0.4 сочи към Register Draft 0.17;
синхронизира следващата документална стъпка към paired Master R6.9. Не
променя технически критерии, policy, човешки решения, OPEN статуси,
authority или execution permission. **Версия 0.28 (предходен
кандидат):** добавя E2-D04 process-role adjudication и оставя HD-E2-09
OPEN. **Версия 0.29 (предходен кандидат):** записва изричното owner
acceptance на HD-E2-09 (2026-12-13): experiment worker използва
per-invocation leased UID от V3 UID pool; предишното `User=v3-research`
за worker е стеснено/заменено; `v3-research` остава само при доказана
отделна launcher/control нужда; worker-ът е директен broker client;
broker principal е `(unit, InvocationID)`; broker daemon е отделен
service identity. Избира pool-backed per-invocation worker identity на
архитектурно ниво, но не одобрява D6.6b implementation, UID journal, FD
recipient isolation, broker implementation или E2 semantics.
`DynamicUser` не е избран за worker identity model; конкретните static
pool mechanics остават OPEN.

**Версия 0.19 (предходен локален pointer-sync кандидат):** синхронизира
активните Per-Class препратки към Draft 0.11 в G0-VAL-E2, §2.2 и §5;
записва резултата от Gemini targeted follow-up review на Draft 0.11 като
PASS в рамките на четирите поставени проверки, без да го представя като
пълно техническо одобрение или human acceptance; ADV-01 остава OPEN за
E2-D05, а ADV-02 е разрешен в Draft 0.11. Сдвоява Register Draft 0.19 с
Master R7.0 и Human Decision Sheet Draft 0.4. Не променя технически
критерии, policy, човешки решения, OPEN/NOT APPROVED статуси, authority
или execution permission; актуализира само документалните указатели и
записва review disposition-а.

------------------------------------------------------------------------

## 1. Правила за четене

-   **PROPOSED** = предложен текст/критерий; не е приет.
-   **NEEDS HUMAN DECISION** = изисква изрично решение на Emo.
-   **NEEDS DESIGN / REVIEW** = липсва завършен документален критерий
    или независимо ревю.
-   **G1/G2 EVIDENCE** = реално доказателство за по-късна фаза; не е
    условие за G0 само по себе си, освен ако източникът изрично не казва
    друго.
-   **NOT A G0 PREREQUISITE** = остава OPEN/NOT EXECUTED, но не блокира
    G0 по M2.
-   Нито един статус в този регистър не означава `ACTIVE`,
    `UNDER REVIEW` или `REVOKED` по M2 §2б. Тези статуси се използват
    само след изрично прието условно G0 решение.
-   Предложен acceptance criterion не става одобрен, докато Emo не го
    приеме изрично.
-   **DOCUMENTED FOR REVIEW** означава, че има проследим документален
    материал и извършен review; не означава policy acceptance, G0
    approval или runtime proof.

## 2. G0 closure register

  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  ID          Област              Какво трябва да бъде решено/одобрено в G0    Draft acceptance criterion (за           Необходимо бъдещо          Текущ статус
                                                                               преглед, не е приет)                     доказателство / фаза       
  ----------- ------------------- -------------------------------------------- ---------------------------------------- -------------------------- ------------------------------------------------------------------------------------------
  G0-CN3-E1   CN-3 начален        Дали CN3-X е приемлив за началния Phase 1C   За всяка изрично изброена роля CN3-X     Няма runtime evidence за   **NEEDS HUMAN DECISION** --- CN3-X е предложение; ролите не са приети.
              режим               обхват и кои конкретни роли са включени      се прилага: само изцяло неекспониран     самото E1 решение.         
                                                                               интервал се доставя; всяко               CN3-E2 измерване и         
                                                                               пълно/частично пресичане с експониран    CN3-E3/E4 дизайн са само   
                                                                               интервал се отказва (`DENY`), без        за бъдещ преход към        
                                                                               частично стесняване и без нов            CN3-Y.                     
                                                                               exposure. Няма мълчаливо допускане за                               
                                                                               идентичност.                                                        

  G0-AW1      Access Ledger       Одобрение на критерия за изчерпателност на   Критерият трябва да изисква за всеки     Реален writer              **CRITERION DRAFT / NEEDS REVIEW**
              writers             writer inventory                             writer: идентичност/UID, процес, write   inventory + идентичности   
                                                                               path и типове записи; нито един writer   на Lab; G1--G2 evidence.   
                                                                               извън одобрения списък не е допустим.                               

  G0-AW2      Permissions / ACL   Одобрение на критерия за права и видимост    Критерият трябва да проверява права на   Read-only измерване на     **CRITERION DRAFT / NEEDS REVIEW**
              / mounts                                                         ledger файла и директорията, ACL и       реални права/ACL/mounts;   
                                                                               mount visibility; само AW-1 writers      G1--G2 evidence.           
                                                                               могат да пишат; principals нямат                                    
                                                                               видимост/достъп до ledger. Не се                                    
                                                                               променят права в рамките на този                                    
                                                                               регистър.                                                           

  G0-AW3      FD-OWNERSHIP        Одобрение на статичния критерий за всеки     За всеки реален път, който стартира      Проверка на реалните       **CRITERION DRAFT / NEEDS REVIEW**
                                  principal-start path                         principal, статичният преглед доказва,   principal-start paths;     
                                                                               че writable ledger FD и L не се          G1--G2 evidence.           
                                                                               наследяват; обхватът на start paths                                 
                                                                               трябва да е изчерпателен.                                           

  G0-AW5      Concurrent writer   Одобрение на границите на откриване и        Документът трябва точно да посочва       Реална проверка спрямо     **NEEDS DESIGN / REVIEW + HUMAN RISK ACCEPTANCE**
              boundary            остатъчния риск                              какво откриват `(seq, head)` + replay    одобрения критерий;        
                                                                               и какво не откриват; временна            G1--G2 evidence.           
                                                                               конкурентна намеса, която може да                                   
                                                                               остане неоткрита, не се представя като                              
                                                                               предотвратена.                                                      

  G0-VAL-E2   VERIFY-AT-LEASE     Одобрение на точната read-only surface,      E2 проверява само изрично одобрената и   E2 е G0 design             **DOCUMENTED FOR REVIEW / NEEDS DESIGN REVIEW + HUMAN ACCEPTANCE.** Консолидираната E2
              E2 surface          declared-scope/actual-coverage contract,     декларирана surface; declared scope се   criterion. Реални          G0 Design Specification Draft 0.1 остава canonical design source.
                                  per-class                                    записва отделно от actual coverage. За   остатъчни обекти и         `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_12.md` е
                                  enumeration/completeness/race/visibility     всеки задължителен клас се дефинират     negative controls са       текущият supplementary WORKING TECHNICAL DESIGN PROPOSAL --- NOT APPROVED за
                                  criteria, result                             target relation, read-only observation   отделен E3(b) G1/G2        E2-D04...D06 и D08. Draft 0.12 запазва предложеното `SEMANTICS_UNRESOLVED` само за
                                  classification/aggregation, fail-closed      method, completeness, race/visibility    evidence ред, OPEN / NOT   Process gate-а, отделното `completeness_result = COMPLETE`, fail-closed правилото и
                                  правила и evidence contract при всяко UID    handling и evidence. Mandatory class     EXECUTED и само след       липсата на overall-result mapping/precedence; ADV-01 за E2-D05 остава OPEN и изисква
                                  lease                                        set се определя само от изрично          отделно изрично            отделен subtype contract. Gemini targeted follow-up review на Draft 0.11 е PASS по
                                                                               одобрения declared scope; нерешен клас   разрешение.                четирите поставени въпроса; това не е пълен технически sign-off или human acceptance.
                                                                               не се изключва мълчаливо. Pending                                   SHA-256: `b8096747fc8a61abdd301cc7ceb49d18a839d3c95ccb5012b1555f15bf57a79b` (77,692
                                                                               signals/timers остават предмет на                                   bytes; 627 lines; locally verified). E2-D04 остава OPEN.
                                                                               E2-D07. За Process класа enumeration                                `PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_07.md` е
                                                                               completeness и attribution certainty                                PROPOSED / NOT APPROVED; ChatGPT source-alignment pass не е независим sign-off.
                                                                               са отделни измерения: ако нерешен UID                               E2-D01...D12 и трите cross-cutting OPEN точки остават OPEN; G0-VAL-E2 не е затворен.
                                                                               namespace/mapping или                                               
                                                                               process-versus-thread credential                                    
                                                                               semantics могат да променят target-UID                              
                                                                               finding set, Process class не може да                               
                                                                               бъде `COMPLETE_NO_FINDING` и не може                                
                                                                               да подкрепя                                                         
                                                                               `CLEAN_WITHIN_DECLARED_SCOPE`; от                                   
                                                                               неразрешена comparison semantics не се                              
                                                                               извежда non-match. Тези зависимости                                 
                                                                               остават OPEN по E2-D03/E2-D11 и                                     
                                                                               Per-Class Draft 0.12 §§4.5--4.7.                                    
                                                                               Резултатите се класифицират per-class;                              
                                                                               residual finding → UID `QUARANTINED`,                               
                                                                               без cleanup/reissue;                                                
                                                                               incomplete/error/timeout/attribution                                
                                                                               uncertainty → fail-closed по                                        
                                                                               предложената посока.                                                
                                                                               `CLEAN_WITHIN_DECLARED_SCOPE` не е                                  
                                                                               универсална гаранция и не е BL                                      
                                                                               recovery proof. Overall-result                                      
                                                                               aggregation остава изрично OPEN до                                  
                                                                               отделно решение. E2 observation/result                              
                                                                               evidence е отделено от downstream                                   
                                                                               disposition/action evidence; точният                                
                                                                               downstream lifecycle owner остава                                   
                                                                               OPEN. Access Ledger остава authority                                
                                                                               за exclusivity; E2 не извършва                                      
                                                                               lifecycle/ledger действия.                                          

  G0-BL12     BL-1 / BL-2         Одобрение на писмен lifecycle за             За всеки клас отказ протоколът задава    D-state/kernel/runtime     **NEEDS DESIGN / REVIEW + HUMAN ACCEPTANCE OF OPERATIONAL CONSEQUENCES**
              recovery            `recover_uncertain`, D-state holder,         предпоставки, безопасно действие, stop   измерванията са по-късни   
                                  termination и host restart                   condition и доказателство, че старият    и изискват отделно         
                                                                               holder вече не може да пише. UID не се   разрешение; те не се       
                                                                               връща във `FREE`, докато е възможен      симулират като вече        
                                                                               жив writer. Изрично са описани V2        доказани.                  
                                                                               последствията и кога е необходим host                               
                                                                               restart.                                                            

  G0-D6E      D6.6b.e auto-stop   Одобрение на точните правила за trigger      D6E Trigger / Authority Matrix Draft     T31--T33 са предложени,    **NEEDS DESIGN / REVIEW + HUMAN POLICY/RISK ACCEPTANCE.** Draft 0.3 е DOCUMENTED FOR
              / quarantine /      classification, DENY, UID quarantine, unit   0.3 е ред-по-ред работна матрица за      неизпълнени;               REVIEW, NOT APPROVED; G0-D6E остава OPEN.
              evidence            stop, `pool_unsafe`, attribution,            T01--T09 и предлага AC01--AC12. Тя       измерване/тестове само в   
                                  authority, ledger границите и evidence       правилно запазва: R16 whole-unit-stop    съответната фаза и след    
                                  preservation                                 като подкрепена посока, но не като       отделно разрешение.        
                                                                               автоматично разрешение; по-късното       Runtime доказателствата    
                                                                               G0-1 изискване за точни правила и        не се заместват от тази    
                                                                               независим review; отделянето на DENY,    матрица.                   
                                                                               quarantine, stop, termination proof,                                
                                                                               `pool_unsafe` и ledger действия;                                    
                                                                               различните attribution класове и OPEN                               
                                                                               mappings; липсата на приети K/W,                                    
                                                                               thresholds, owners и reset. Критериите                              
                                                                               остават PROPOSED / NOT APPROVED.                                    

  G0-D6G      D6.6b.g V2 impact   Одобрение на подхода за read-only V2         Преди евентуална промяна трябва да има   Read-only V2 inventory и   **NEEDS HUMAN AUTHORIZATION FOR TECHNICAL INVENTORY / NOT EXECUTED**
                                  inventory и impact review преди всяка        пълен read-only опис на V2               review; отделно            
                                  промяна на права/mounts                      зависимостите и независим impact         техническо разрешение е    
                                                                               analysis. Този ред не разрешава          необходимо.                
                                                                               промени на permissions/mounts.                                      

  G0-D6P      D6.6b.p             Одобрение на завършен ACK/recovery           За всеки сценарий протоколът задава      Реалното systemd/runtime   **NEEDS DESIGN / REVIEW + HUMAN ACCEPTANCE OF OPERATIONAL COST**
              ACK/recovery        protocol и failure matrix                    кой ACK-ва, как се удостоверява ACK,     поведение остава NOT       
                                                                               timeout/failure behavior, recovery       VERIFIED; не се променят   
                                                                               owner, stop condition и крайния случай   units в тази работа.       
                                                                               без ACK. Неописан отказ не се третира                               
                                                                               като успешно възстановяване.                                        

  G0-JA       G0-07 / J-A         Изрично решение и формулировка за            Документите недвусмислено казват, че     Няма доказателство,        **NEEDS DOCUMENT ALIGNMENT + HUMAN DECISION**
              boundary            изключване на root/M2 от защитната граница   root/M2 са извън защитата; не се         което да превърне          
                                                                               твърди гаранция срещу root/M2.           изключването в защита;     
                                                                               Остатъчната граница е изрично приета     това е граница на          
                                                                               от Emo.                                  обхвата/риск.              

  G0-COND     Conditional G0      За всяко условно решение да има отделен      Всеки приет запис съдържа уникален ID,   Доказателствата се         **NO RECORDS CREATED / NO CONDITIONAL DECISIONS ACCEPTED**
              decisions (M2       запис, който Emo изрично приема              прието условие, приет остатъчен риск,    получават в указаната      
              §2б)                                                             acceptance criterion, G1/G2              G1/G2 фаза; review         
                                                                               verification phase, необходимо           trigger се следи спрямо    
                                                                               доказателство и review trigger. Само     тях.                       
                                                                               Emo променя `ACTIVE` / `UNDER REVIEW`                               
                                                                               / `REVOKED`; отрицателно доказателство                              
                                                                               води до `UNDER REVIEW` и блокира G0                                 
                                                                               closure до изрично решение.                                         
  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## 2.1 D6E sub-register --- резултат от review на Trigger / Authority Matrix Draft 0.3

**Източник:** `PHASE_1C_0_D6_6b_E_TRIGGER_AUTHORITY_MATRIX_DRAFT_03.md`
(Project copy, прегледана след качване).\
**Статус на матрицата:** DOCUMENTED FOR REVIEW --- NOT APPROVED. Всички
D6E-MX-AC01...AC12 са PROPOSED / NOT APPROVED. Тази таблица не превръща
критериите в приети решения.

  ---------------------------------------------------------------------------------------------------------
  ID            Обхват на критерия                     Резултат от документалния   Какво остава
                                                       review                      необходимо за G0
  ------------- -------------------------------------- --------------------------- ------------------------
  D6E-MX-AC01   Source, наблюдаем condition,           Частично описано в          Да се дефинират
                classifier и evidence contract за      T01--T09; някои точни       точните условия,
                всеки trigger                          source conditions и         owners и evidence за
                                                       evidence contracts          всеки trigger
                                                       остават OPEN                

  D6E-MX-AC02   Scope request / worker / unit / UID    Разграниченията са          Изричен scope за всеки
                / pool                                 описани, но точният scope   trigger
                                                       за някои                    
                                                       failure/escalation случаи   
                                                       остава OPEN                 

  D6E-MX-AC03   Разделяне на DENY, quarantine, stop,   Документално                Да бъде прието като
                termination proof и `pool_unsafe`      разграничение е налице      критерий; без
                                                                                   inference между
                                                                                   състоянията

  D6E-MX-AC04   Забрана за автоматичен stop преди      Съгласувано с G0-1; R16 е   Точни stop rules,
                точни правила и независим review       само подкрепена посока      authority, mechanism,
                                                                                   outcomes и
                                                                                   independent-review
                                                                                   contract

  D6E-MX-AC05   K/W, thresholds, windows, counters,    Всички остават OPEN; не     Изрично дефиниране или
                quarantine threshold, reset            са измислени стойности      изрично прието
                                                                                   изключване с основание

  D6E-MX-AC06   Отделни attribution                    Четирите D6E finding        Дефиниции,
                definitions/consequences               класа са разделени; R16     доказателствен праг и
                                                       impossible attribution и    изрични
                                                       E2                          mappings/последствия
                                                       `ATTRIBUTION_UNCERTAIN`     
                                                       не са слети с тях           

  D6E-MX-AC07   R16 pool escalation остава proposal    Съгласувано и изрично       Изрично човешко
                до human acceptance                    отбелязано                  приемане или
                                                                                   отхвърляне; до тогава
                                                                                   не е активна policy

  D6E-MX-AC08   Authority owner за DENY, quarantine,   Нивата A0--A6 са            Изрични owners и
                stop, pool latch, ledger, recovery     аналитични; owners не са    независим reviewer;
                                                       разпределени                без implicit
                                                                                   delegation

  D6E-MX-AC09   Stop failure/unknown не е              Документално                Да бъде прието като
                termination proof и не освобождава     разграничение е налице      критерий и свързано с
                UID                                                                одобрения BL recovery
                                                                                   lifecycle

  D6E-MX-AC10   Reset/unquarantine отделен proof,      Изискването е посочено;     Одобрен lifecycle,
                authority, evidence retention          owners и proof остават      authority и proof
                                                       OPEN                        

  D6E-MX-AC11   D6E няма ledger                        Съгласувано с D6E Draft     Да остане изрично
                write/close/exposure/data-delivery     0.4 и G0-3 границата        ограничение в приетия
                authority                                                          договор

  D6E-MX-AC12   Evidence preservation; cleanup е       Посоката е документирана;   Точен evidence catalog
                отделна човешка операция               catalog, persistence,       и retention/integrity
                                                       retention/integrity         contract
                                                       детайлите остават OPEN      
  ---------------------------------------------------------------------------------------------------------

**Review conclusion:** Draft 0.3 подобрява проследимостта и разделя
правилно attribution термините, но не затваря G0-D6E. Критичните G0
липси остават: точни stop triggers и независим review;
K/W/threshold/reset; authority owners; attribution definitions/mappings;
evidence catalog/retention; unquarantine/recovery proof. Не се променя
нито един human decision или execution permission.

## 2.2 E2 sub-register --- консолидиран review target: VERIFY-AT-LEASE E2 G0 Design Specification Draft 0.1

**Текущ canonical design target:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md` (единствен
canonical E2 G0 design source).\
**Историческа lineage:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_SURFACE_SPEC_DRAFT_03.md` и
`PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_CONTRACT_DRAFT_01.md`; те са
source documents за консолидацията, не паралелни текущи E2 design
sources. Independent Review Draft 0.1 е исторически review input;
Consistency Review Draft 0.2 е исторически checkpoint.\
**Статус:** DOCUMENTED FOR REVIEW --- NOT APPROVED. Консолидираната
спецификация събира source-derived minimum logical surface, declared
scope/actual coverage, per-class enumeration contract, result-integrity,
authority boundary и evidence separation. Това е напредък в
документалната определеност, не policy acceptance, затваряне на E2 или
runtime evidence.

**Текущи допълващи предложения (не заменят canonical Design Spec):** -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_12.md`
--- текущият E2-D04...D06/D08 supplementary WORKING TECHNICAL DESIGN
PROPOSAL --- NOT APPROVED. Draft 0.12 запазва Process-only
`SEMANTICS_UNRESOLVED`, отделното `completeness_result = COMPLETE`,
fail-closed gate-а и липсата на overall-result mapping/precedence;
Gemini targeted follow-up review е PASS по четирите поставени проверки,
не пълен технически sign-off или human acceptance. ADV-01 остава OPEN за
E2-D05 subtype contract; UID namespace/mapping и process/thread
credential semantics също остават OPEN. SHA-256:
`b8096747fc8a61abdd301cc7ceb49d18a839d3c95ccb5012b1555f15bf57a79b`
(77,692 bytes; 627 lines; locally verified). Drafts 0.3--0.11 се
запазват като исторически версии. -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_NAMESPACE_AND_TASK_CREDENTIAL_SEMANTICS_ANALYSIS_DRAFT_04.md`
--- текущият supporting technical analysis за E2-D04 UID
coordinate-frame и task credential semantics; TECHNICAL ANALYSIS ---
WORKING DOCUMENT --- NOT APPROVED. Draft 0.4 включва Claude-reported
source trace: no UID allocator, pool record/journal, UID-bearing lease,
launcher or E2 `target_uid` caller found in searched V3 scope. The
Access Ledger lease is an experiment launch lease keyed by
unit/invocation, not a UID lease. Owner-accepted authority coordinate
remains conditional; no concrete V3 pool-owning component or target UID
producer identified. Static pool versus `DynamicUser` remains OPEN.
SHA-256:
`28f4932422c18d87a46a48e183cd61d0984986ddbc77eb4c987511d78695015e`
(38,844 bytes; 390 lines; locally verified). -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_TARGET_UID_AUTHORITY_COORDINATE_DECISION_PROPOSAL_DRAFT_02.md`
--- отделен owner-decision record; owner-accepted initial user namespace
на UID-pool-owning kernel като authority coordinate, conditional on
allocator→pool→lease lineage proof. Не е технически sign-off; lineage
остава OPEN. SHA-256:
`9ad932834526887668f3e1c1517a02e624e88031075b738ab8a3f231247383d2`
(9,657 bytes; 123 lines; locally verified). -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_SOURCE_TRACE_ADJUDICATION_DRAFT_01.md`
--- ChatGPT documentary adjudication of the owner-provided Claude source
trace; verdict `LINEAGE NOT ESTABLISHED IN THE SEARCHED V3 SCOPE`. It
distinguishes reported V3 source absence from global absence and
recommends no V2 search as the next step because V2 is legacy and the V3
trace does not point to it. Not independently verified by ChatGPT. -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_INVOCATION_BINDING_CONTRACT_DRAFT_02.md`
--- historical producer/launcher contract snapshot (superseded by Broker Contract Draft 0.5 and subsequently by Draft 0.6). Draft 0.2 added
the pre-execution E2 invariant, separates planned invocation/unit
identity from post-start actual unit/cgroup attestation, and records the
whole-visible-`/proc` collision constraint for a persistent/shared
`v3-research` UID. Static pool versus `DynamicUser`, broker-facing
principal UID versus E2 lease target UID semantics, non-pool namespace
authority, Access Ledger ordering and downstream gate remain OPEN; NOT
APPROVED. SHA-256:
`2f204361f3c5c61b55f11bf64d745e31294cfb28e5029b1bc3dd1c423cdef43c`
(23,169 bytes; 218 lines; locally verified). -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_ROLE_AND_PRE_EXECUTION_ADVERSARIAL_DESIGN_REVIEW_DRAFT_01.md`
--- focused documentary adversarial review; verdict
`PASS WITH MATERIAL DESIGN FINDINGS — CONTRACT REVISION REQUIRED`.
Identifies shared/persistent UID collision and post-start self-match
hazards. Recommends separate logical broker/control and lease execution
identities under current E2 scope; separate numeric UID remains a
recommendation, not owner decision. SHA-256:
`072a86fc50b0a50e6e7545567f099ab4c005dfe1324ea7b95c2e64eb77bbe214`
(13,977 bytes; 156 lines; locally verified). -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_NAMESPACE_AND_TASK_CREDENTIAL_SEMANTICS_ADVERSARIAL_REVIEW_DRAFT_01.md`
--- ChatGPT adversarial review на Analysis Draft 0.1; verdict
`PASS WITH MATERIAL FINDINGS`; F-01 MODERATE (proc status UID rendering
namespace), F-02 MODERATE (thread-group/TGID vs PGID), F-03 MINOR
(thread-group user-namespace consistency). Това не е независим външен
sign-off или техническо приемане. SHA-256:
`ee62ded4c8c10ab914197be8fc817cbe3f56035054debf44ba94b264751576a3`
(13,577 bytes; 149 lines; locally verified). -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_07.md`
--- E2-D09; WORKING TECHNICAL DESIGN PROPOSAL --- NOT APPROVED. ChatGPT
source-alignment review е извършен спрямо текущия source set, но не
представлява независим review или човешко приемане. -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D10_ATTRIBUTION_PROPOSAL_DRAFT_05.md` ---
E2-D10; WORKING TECHNICAL DESIGN PROPOSAL --- PROPOSED / NOT APPROVED.
Draft 0.5 запазва корекциите от Draft 0.3 и добавя канонично lineage
ребро `parent_per_class_record_ref`; Per-Class `finding_refs` е
производен reverse index, възстановим от child records; несъответствие
се отчита и запазва без мълчалива поправка. Независимият документален
review на ChatGPT и отделният review на колегата са PASS; това не е
human policy approval или E2-D10 closure. SHA-256:
`89cfd37e94b705cc6a157ec170ff7fdec5d476609525dd3695ae3e4e5602046c`.
E2-D10 и HD-E2-03 остават OPEN. -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_12.md` ---
исторически worksheet snapshot; pointer-only revision, чийто header сочеше към
Register Draft 0.27. Всички HD-E2-01...08 остават OPEN; worksheet-ът не
представлява human acceptance или G0 approval. -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_SOURCE_INSPECTION_TASK_DRAFT_01.md`
--- owner-authorized bounded read-only source-inspection handoff; Claude
reports execution complete within the searched V3 source/docs scope.
Results are captured in
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_SOURCE_TRACE_ADJUDICATION_DRAFT_01.md`;
ChatGPT has not independently verified Lab source or hashes.

**Current E2-D04 disposition (supersedes the historical row below):** HD-E2-09, RUNNING-01, ABORT-02 (responsibility boundary only), UNIT-IDENTITY-03, ORDER-04 Option A, UNIT-SCOPE-05 Option B, OS-level sole-writer and same-writer `recover_uncertain()` responsibility are ACCEPTED. Lab systemd 259.5 and `GetUnitByPIDFD` / `GetUnitByInvocationID` presence are OWNER-REPORTED VERIFIED by introspection only; actual method invocation, effective authorization and end-to-end attestation remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED.

  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  ID         Обхват                        Резултат от документалния review                                                                                                                                                                                                                                                                                                                Какво остава необходимо за
                                                                                                                                                                                                                                                                                                                                                                                           G0
  ---------- ----------------------------- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- -----------------------------------------------------------------------------------------------------------------
  E2-D01     Scratch/work roots и shared   Назовани са principal                                                                                                                                                                                                                                                                                                                           Изчерпателен path inventory,
             writable paths                scratch/work root, shared                                                                                                                                                                                                                                                                                                                       recursion/subdirectory,
                                           writable locations, `/tmp`,                                                                                                                                                                                                                                                                                                                     symlink и mount-point
                                           `/var/tmp`, `/dev/shm`; точни                                                                                                                                                                                                                                                                                                                   те правила
                                           principal/shared paths не са                                                                                                                                                                                                                                                                                                                    
                                           зададени                                                                                                                                                                                                                                                                                                                                        

  E2-D02     Nested/bind/overlay/dynamic   tmpfs/overlay/bind mount                                                                                                                                                                                                                                                                                                                        Приет mount traversal,
             mounts                        класовете са включени; липсва                                                                                                                                                                                                                                                                                                                   nested mount handling и
                                           точен traversal и handling на                                                                                                                                                                                                                                                                                                                   правило за непълна видимост
                                           динамични промени                                                                                                                                                                                                                                                                                                                               

  E2-D03     Host/target namespaces        Запазено е изискването за цел                                                                                                                                                                                                                                                                                                                   ия Изчерпателен PID/procfs,
                                           `/proc`, а не само последния                                                                                                                                                                                                                                                                                                                    mount, IPC и socket
                                           principal cgroup; не е заявен                                                                                                                                                                                                                                                                                                                   а namespace scope и изрични
                                           недоказана host-wide coverage                                                                                                                                                                                                                                                                                                                   exclusions

  E2-D04*    Process enumeration and UID   Historical snapshot only; current disposition is defined in the paragraph above.                                                                                                                                                                                                                                                                —
             attribution

  E2-D05     memfd, POSIX/SysV IPC,        Категориите са изброени                                                                                                                                                                                                                                                                                                                         Enumeration, visibility и
             abstract AF_UNIX, message                                                                                                                                                                                                                                                                                                                                                     ownership/attribution
             queues                                                                                                                                                                                                                                                                                                                                                                        критерий за всеки тип

  E2-D06     `at`, `cron`, transient       Категориите са изброени                                                                                                                                                                                                                                                                                                                         Задължителни подтипове,
             systemd                                                                                                                                                                                                                                                                                                                                                                       ownership и критерий за
                                                                                                                                                                                                                                                                                                                                                                                           пълнота

  E2-D07     Pending signals/timers        Запазено е условното източник                                                                                                                                                                                                                                                                                                                   ово Изрично решение дали са
                                           формулиране „където са прилож                                                                                                                                                                                                                                                                                                                   ими задължителни; ако да ---
                                           и проверими"                                                                                                                                                                                                                                                                                                                                    точен обхват и наблюдаемост

  E2-D08     Permission/visibility         Непроверена задължителна обла                                                                                                                                                                                                                                                                                                                   ст Точни failure classes,
             failures и races              не се представя като clean                                                                                                                                                                                                                                                                                                                      snapshot boundary и
                                                                                                                                                                                                                                                                                                                                                                                           класификация на
                                                                                                                                                                                                                                                                                                                                                                                           race/visibility gaps

  E2-D09     Timeout/budget и completion   `TIMEOUT` и `INCOMPLETE` са                                                                                                                                                                                                                                                                                                                     Независимият review на D09
                                           дефинирани като предложени                                                                                                                                                                                                                                                                                                                      Draft 0.5 е
                                           резултати; няма приета стойно                                                                                                                                                                                                                                                                                                                   ст `FAIL — MATERIAL FINDINGS`
                                                                                                                                                                                                                                                                                                                                                                                           по F-01: Draft 0.5
                                                                                                                                                                                                                                                                                                                                                                                           неправилно изключва timeout
                                                                                                                                                                                                                                                                                                                                                                                           като причина за
                                                                                                                                                                                                                                                                                                                                                                                           `INCOMPLETE`. Draft 0.6
                                                                                                                                                                                                                                                                                                                                                                                           коригира тази материална
                                                                                                                                                                                                                                                                                                                                                                                           семантична грешка и запазва
                                                                                                                                                                                                                                                                                                                                                                                           едновременното записване на
                                                                                                                                                                                                                                                                                                                                                                                           `TIMEOUT` и `INCOMPLETE` без
                                                                                                                                                                                                                                                                                                                                                                                           mapping/precedence. Draft
                                                                                                                                                                                                                                                                                                                                                                                           0.7 е само pointer-sync
                                                                                                                                                                                                                                                                                                                                                                                           revision и пренася
                                                                                                                                                                                                                                                                                                                                                                                           корекцията без промяна на
                                                                                                                                                                                                                                                                                                                                                                                           семантиката. F-02...F-06 са
                                                                                                                                                                                                                                                                                                                                                                                           non-material и не са
                                                                                                                                                                                                                                                                                                                                                                                           включени в минималната
                                                                                                                                                                                                                                                                                                                                                                                           корекция; F-07 остава
                                                                                                                                                                                                                                                                                                                                                                                           optional. Приет completion
                                                                                                                                                                                                                                                                                                                                                                                           criterion, benchmark
                                                                                                                                                                                                                                                                                                                                                                                           evidence и човешко HD-E2-04
                                                                                                                                                                                                                                                                                                                                                                                           решение остават необходими;
                                                                                                                                                                                                                                                                                                                                                                                           числов budget остава OPEN.

  E2-D10     Residual vs legitimate        `ATTRIBUTION_UNCERTAIN` е отд                                                                                                                                                                                                                                                                                                                   елен Human policy/residual-risk
             object; attribution           резултат; D10 Draft 0.5 запаз                                                                                                                                                                                                                                                                                                                   ва decision по HD-E2-03;
             uncertainty                   отделните оси за target-UID                                                                                                                                                                                                                                                                                                                     subtype-specific evidence
                                           relation и object role,                                                                                                                                                                                                                                                                                                                         attributes и
                                           subtype-specific evidence и                                                                                                                                                                                                                                                                                                                     corroboration/exclusion
                                           положително evidence за                                                                                                                                                                                                                                                                                                                         thresholds; всички
                                           `EXCLUDED`. В §4 lineage е                                                                                                                                                                                                                                                                                                                      mappings/последствия остават
                                           определено                                                                                                                                                                                                                                                                                                                                      OPEN.
                                           `parent_per_class_record_ref`                                                                                                                                                                                                                                                                                                                   
                                           като канонично child→parent                                                                                                                                                                                                                                                                                                                     
                                           ребро; Per-Class \`finding_ref                                                                                                                                                                                                                                                                                                                  
                                           производен reverse index,                                                                                                                                                                                                                                                                                                                       
                                           възстановим от child records;                                                                                                                                                                                                                                                                                                                   
                                           несъответствие се запазва кат                                                                                                                                                                                                                                                                                                                   
                                           integrity/consistency error б                                                                                                                                                                                                                                                                                                                   
                                           silent repair. ChatGPT                                                                                                                                                                                                                                                                                                                          
                                           independent documentary revie                                                                                                                                                                                                                                                                                                                   
                                           отделният colleague review на                                                                                                                                                                                                                                                                                                                   
                                           Draft 0.5 са PASS. Това остав                                                                                                                                                                                                                                                                                                                   
                                           PROPOSED / NOT APPROVED; няма                                                                                                                                                                                                                                                                                                                   
                                           универсален numeric threshold                                                                                                                                                                                                                                                                                                                   
                                           allowlist или D6E/R16 mapping                                                                                                                                                                                                                                                                                                                   

  E2-D11     Privileges/visibility         Спецификацията не твърди cove                                                                                                                                                                                                                                                                                                                   rage Минимален read-only
                                           отвъд реалната видимост на                                                                                                                                                                                                                                                                                                                      visibility/privilege
                                           observer; не разрешава права                                                                                                                                                                                                                                                                                                                    contract; fail-closed при
                                                                                                                                                                                                                                                                                                                                                                                           липса на необходимата
                                                                                                                                                                                                                                                                                                                                                                                           видимост

  E2-D12     Root/M2 и други exclusions    Root/M2 са посочени като извъ                                                                                                                                                                                                                                                                                                                   н Отделно човешко приемане по
                                           защитната граница; GP3 не е                                                                                                                                                                                                                                                                                                                     G0-JA и точен запис на
                                           гарантирана                                                                                                                                                                                                                                                                                                                                     останалите exclusions
  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

*E2-D04 row above is a historical snapshot only. The current disposition is the paragraph immediately before the table; do not use the historical row as current status.

### E2 cross-cutting OPEN points (допълват, но не заменят E2-D01...D12)

  --------------------------------------------------------------------------
  Област                   Резултат от Design      Какво остава необходимо
                           Contract Draft 0.1      за G0
  ------------------------ ----------------------- -------------------------
  Overall-result           Изрично е посочено,     Отделно дефиниране и
  aggregation/precedence   че различни per-class   review на
                           outcomes могат да       aggregation/precedence
                           съществуват             или изрично прието
                           едновременно; не е      ограничение/остатъчен
                           зададен приоритет       риск; без silent clean
                                                   path

  Evidence schema и        Предложен е минимален   Одобрена точна schema и
  persistence location     набор evidence fields   persistence boundary,
                                                   без втори source of
                                                   truth за
                                                   exclusivity/lifecycle

  Owner/reviewer roles     Ролите не са            Изрично определяне на
                           определени от           отговорници и независим
                           наличните източници     reviewer; не се
                                                   назначават по
                                                   предположение
  --------------------------------------------------------------------------

Тези точки са допълнителни cross-cutting OPEN items, извлечени
първоначално от Design Contract Draft 0.1 и консолидирани в E2 G0 Design
Specification Draft 0.1. Те не преномерират и не затварят E2-D01...D12.

### E2 result classification и lifecycle граници

Документалният review на консолидираната E2 G0 Design Specification
Draft 0.1 установи, че тя запазва шест отделни резултата: -
`CLEAN_WITHIN_DECLARED_SCOPE`; - `RESIDUAL_FOUND`; - `INCOMPLETE`; -
`ERROR`; - `TIMEOUT`; - `ATTRIBUTION_UNCERTAIN`.

Те са предложени classifications, а не приета operational policy.
Спецификацията правилно запазва следните граници:

1.  `CLEAN_WITHIN_DECLARED_SCOPE` означава само, че няма finding в
    декларираната и успешно проверена surface; не е универсална гаранция
    и не е BL-1/BL-2 recovery proof.
2.  `RESIDUAL_FOUND` води по предложената fail-closed посока до
    `QUARANTINED`, без автоматично cleanup или reissue.
3.  `INCOMPLETE`, `ERROR` и `TIMEOUT` не се третират като clean; UID
    остава unavailable по предложената fail-closed посока.
4.  `ATTRIBUTION_UNCERTAIN` остава отделен E2 резултат; няма автоматично
    mapping към R16 „impossible attribution" или D6E
    `unattributed`/`conflicting`.
5.  E2 е read-only и не извършва process termination, cleanup,
    `recover_uncertain`, ledger close или pool lifecycle transition.
6.  Access Ledger остава единственият source of truth за exclusivity; E2
    evidence не създава втори lifecycle authority.

**Cross-document review:** Консолидираната E2 G0 Design Specification
Draft 0.1 запазва границите, съпоставени с E2/BL/D6E Alignment Note
Draft 0.1, BL-1/BL-2 Recovery Decision Tree Draft 0.1 и D6E Trigger /
Authority Matrix Draft 0.3. F-01/F-02 са отразени чрез разделяне на E2
observation/result от downstream lifecycle disposition/action; E2 не
извършва lifecycle transition, а точният downstream owner остава OPEN.
F-03 е отразен: mandatory class set произтича само от одобрен declared
scope; pending signals/timers остават E2-D07. Не е установено основание
за сливане на E2 attribution uncertainty с D6E/R16 attribution термините
или за използване на E2 като holder-termination proof.

**Review conclusion:** Консолидираната Draft 0.1 е единният текущ E2 G0
design source. Overall-result aggregation/precedence остава OPEN;
evidence schema/persistence location и owner/reviewer roles/lifecycle
authority също остават OPEN. E2-D01...D12 не са затворени; exact
path/namespace/method/visibility/budget/attribution решенията и G0-JA
acceptance липсват. Consistency Review Draft 0.2 не открива материално
противоречие между тези три E2 документа, но не затваря нито един OPEN
ред. Няма G0 approval, policy acceptance или runtime proof.

## 3. Изрично извън G0 --- запазва се като OPEN, без да блокира G0

  -----------------------------------------------------------------------
  ID                   Елемент                  Класификация
  -------------------- ------------------------ -------------------------
  G1G2-AW4             AW-4 = TD1-E3(a),        **NOT A G0
                       тестове за наследени     PREREQUISITE. OPEN /
                       writable FD              NOT EXECUTED.**
                                                Самостоятелно изрично
                                                разрешение преди
                                                изпълнение.

  G1G2-VAL-E3B         VERIFY-AT-LEASE E3(b),   **G1/G2 EVIDENCE; NOT A
                       реални остатъчни         G0 PREREQUISITE. OPEN /
                       обекти + negative        NOT EXECUTED.** Не се
                       controls                 смесва с AW-4; отделно
                                                изрично разрешение.

  OUT-TD2              TD-2 / TD1-E4            Извън началния G0
                       prevention               обхват; OPEN / NOT
                       qualification            VERIFIED. Не се
                                                представя като
                                                capability.

  G2-T34-36            T34--T36                 Downstream G2
                                                prerequisites;
                                                предложени и
                                                неизпълнени. Sandbox
                                                предварително, след
                                                това отделно разрешение
                                                за Lab PROD и
                                                повторение; само PROD
                                                резултатите затварят
                                                G2.

  G2-T28-29            T28/T29                  Не са G0 prerequisites;
                                                повторение само ако
                                                промяна на
                                                kernel/system задейства
                                                критерия.
  -----------------------------------------------------------------------

## 4. Човешки решения --- оставени празни умишлено

Този регистър не попълва решения вместо Emo.

1.  **CN3-E1:** приемлив ли е CN3-X за началния обхват и кои точно роли
    са включени?
2.  **TD-1 residual risk:** приема ли се detection-only границата,
    включително че GP3 не е гарантирана и временна конкурентна намеса
    може да остане неоткрита?
3.  **G0-07/J-A:** приема ли се изрично root/M2 да са извън защитната
    граница?
4.  **BL-1/BL-2 и D6.6b.p:** приемат ли се описаните оперативни
    последствия (включително възможен host restart и допълнителни
    човешки действия), след като протоколите бъдат завършени и
    прегледани?
5.  **D6.6b.e:** приемат ли се предложените stop/quarantine/evidence
    правила след финализиране и независимо ревю? D6E Trigger / Authority
    Matrix Draft 0.3 е само документ за review; не е човешко приемане.
6.  **G0-VAL-E2:** приемат ли се консолидираната E2 G0 Design
    Specification Draft 0.1, точната E2 surface,
    declared-scope/actual-coverage границите, mandatory class set,
    per-class criteria, шестте result semantics, overall-result
    aggregation, разделянето на observation/disposition evidence,
    evidence schema/persistence, downstream authority owner и
    остатъчните рискове след разрешаване на E2-D01...D12 и cross-cutting
    OPEN точките и независимо review? Draft 0.1 е само документ за
    review, не е човешко приемане.
7.  **HD-E2-09 / E2-D04 process-role reconciliation --- ACCEPTED (owner,
    2026-12-13):** actual experiment worker работи под per-invocation
    leased UID от V3 UID pool; по-ранното `User=v3-research` worker
    решение е стеснено/заменено. `v3-research` се запазва само при
    доказана отделна launcher/control нужда. Worker-ът е директен broker
    client; няма proxy. Broker principal остава `(unit, InvocationID)`.
    Това не одобрява D6.6b, broker implementation, FD recipient
    isolation или E2 technical semantics.
8.  **Conditional decisions:** кои конкретни условия и остатъчни рискове
    Emo желае да приеме условно по M2 §2б? Няма предварително попълнени
    записи.

## Historical section --- Draft 0.2 next documentary step (superseded)

HD-E2-09 остава ACCEPTED. Systemd `ExecStartPre=!` е promising candidate
за реален InvocationID преди worker `ExecStart` и E2 pre-execution. Не е
одобрена архитектура или Lab proof.

Owner-provided Claude source-only report (2026-12-13T10:13Z) adjudicates
as `PARTIAL LIBRARY CAPABILITY ONLY`: `ledger_v3.py` pure transitions
and `ledger_store.py` append-only persistence exist in the searched
working tree, but there is no production writer/caller, no actual
systemd InvocationID attestation, no UID pool/E2 producer, no broker
consumer, and no UID/E2 lineage in the launch record. `ledger_v3.py` and
`ledger_store.py` are reported untracked; HEAD was not reread. See
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_WRITER_AND_PRESTART_BINDING_SOURCE_ADJUDICATION_DRAFT_01.md`.
This is owner-provided source evidence, not independent ChatGPT Lab
verification.

**Изпълнен source-only handoff и adjudication:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_RUNNING_SEMANTICS_AND_ABORT_RESUME_INSPECTION_TASK_DRAFT_01.md`
е изпълнен според owner-provided доклада от 2026-12-13T10:29Z.
Adjudication:
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_RUNNING_SEMANTICS_AND_ABORT_RESUME_SOURCE_ADJUDICATION_DRAFT_01.md`.
Резултатът е `SEMANTICS UNRESOLVED`: code consumers третират `RUNNING`
като записано authorization/lease състояние, но документацията не
дефинира домейн значението; няма production abort/recovery caller.

**Historical Integration Contract pointer at the Draft 0.2 snapshot (superseded):**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_02.md`.
Pre-start append остава NOT APPROVED. OPEN остават owner decision за
значението на `RUNNING` и приемането на lease clock от append; единствен
trusted abort/recovery authority; както и съвместимостта между
глобалната уникалност на `unit` в Ledger и повторната употреба на
systemd unit име.

**Следващият ход към Draft 0.2 snapshot (исторически; не е текуща инструкция):** owner decision review за двата въпроса в Human
Decision Sheet Draft 0.21. Преди implementation трябва отделно да се
разреши и unit-name uniqueness constraint. Няма основание за ново Ledger
state или schema change на този етап.

Статус към Draft 0.2 snapshot (исторически и superseded): OPEN са били E2 observer independence/visibility; helper effective
credentials/capabilities; actual `GetUnitByPIDFD` behavior on Lab;
kernel `SCM_PIDFD`; UID 0/reserved UID exclusion; D6.6b
failure/quarantine lifecycle; FD recipient isolation; E2 UID
mapping/task credentials. D6.6b NOT APPROVED; E2-D04/E2-D03/E2-D11 and
G0-VAL-E2/G0 OPEN; Per-Class Draft 0.12 unchanged / NOT APPROVED.

## 5. Historical limitations snapshot --- Draft 0.28 (superseded)

-   ChatGPT не е изпълнявал команди, тестове, DB заявки или
    Lab/Production операции. Claude е извършил само изрично разрешената
    read-only source/docs inspection в `/home/lab/pishadow_v3`, според
    owner-provided report; няма DB/runtime/host inventory или изпълнение
    на код/тестове.

-   Не е променян код, ledger, permissions, ACL, mounts, users, systemd
    units или runtime.

-   Не е дадено разрешение за sandbox implementation, Phase 1C-1,
    Production, commit или push.

-   Не се променят OPEN статуси и не се маркира G0 като затворен.

-   D6E-MX-AC01...AC12 остават PROPOSED / NOT APPROVED.

-   E2-D01...D12 и трите cross-cutting OPEN точки остават OPEN;
    консолидираната E2 G0 Design Specification Draft 0.1 е DOCUMENTED
    FOR REVIEW, NOT APPROVED; Surface Specification Draft 0.3 и Design
    Contract Draft 0.1 са запазени като lineage.

-   Регистърът е работна чернова и подлежи на review/изрично приемане.

-   Draft 0.9 records independent review `E2-D09-INDEPENDENT-REVIEW-01`
    of D09 Draft 0.5: `FAIL — MATERIAL FINDINGS`, with MAJOR finding
    F-01 and non-material findings F-02...F-06; F-07 is optional.

-   D09 Draft 0.6 contains the minimal correction for F-01 only. It
    preserves simultaneous `TIMEOUT` and `INCOMPLETE` facts without
    choosing mapping or precedence. The review verdict for Draft 0.5 is
    not represented as a PASS for Draft 0.6.

-   E2-D09, HD-E2-04/05/07, G0-VAL-E2, G0, all HD-E2-01...08 and
    E2-D01...D12 remain OPEN; D6.6b remains NOT APPROVED. No execution
    permission or human decision is created.

-   No Lab/DB/runtime/code/test/permission/production operation, commit
    or push was performed.

-   Draft 0.10 synchronizes current document pointers: D09 Draft 0.7,
    Human Decision Sheet Draft 0.3, and Register Draft 0.10. Historical
    references to the exact D09 Draft 0.5 review source set (Sheet Draft
    0.2 / Register Draft 0.8) are intentionally retained as historical
    lineage.

-   D09 Draft 0.7 is a pointer-only revision of the F-01-corrected Draft
    0.6; no semantic or approval change is implied.

-   All E2-D01...D12, cross-cutting items, HD-E2-01...08, G0-VAL-E2 and
    G0 remain OPEN; D6.6b remains NOT APPROVED. No execution permission,
    human decision, Lab operation, commit or push is created.

-   Draft 0.11 records E2-D10 Attribution Proposal Draft 0.1 as a
    supplementary document-only proposal and changes the next
    documentary action to owner review. No independent review, human
    acceptance or status transition is implied.

-   Draft 0.12 updates current D10 pointers to Draft 0.3; records the
    four incorporated documentary corrections without calling the
    colleague review independent; explicitly avoids claiming the Human
    Decision Sheet pointer is current (its header still names Register
    Draft 0.10); and keeps Register 0.11 unchanged as the prior
    baseline.

-   All E2-D01...D12, cross-cutting items, HD-E2-01...08, G0-VAL-E2 and
    G0 remain OPEN; D6.6b remains NOT APPROVED. No execution permission,
    human decision, Lab operation, commit or push is created.

-   Draft 0.12 is a pointer/status synchronization candidate only:
    current D10 references now identify Draft 0.3; no OPEN status,
    criterion, acceptance, authority or execution boundary changes.

-   Draft 0.13 corrects the §5 next-step pointer from Master R6.2 to
    Master R6.4 so the Register and Master candidate versions form one
    consistent review set; no technical content, criterion, human
    decision, OPEN status, authority or execution boundary changes.

-   Draft 0.14 updates only the §5 next-step pointer from Master R6.4 to
    Master R6.5, pairing Register 0.14 with Master R6.5; no technical
    content, criterion, human decision, OPEN status, authority or
    execution boundary changes.

-   **Draft 0.15:** синхронизира активните D10 pointers от Draft 0.3 към
    Draft 0.5 и paired Master pointer от R6.5 към R6.6; записва двата
    документални PASS резултата без да ги представя като human approval.
    Не променя E2-D10/HD-E2-03/G0/G0-VAL-E2/D6.6b статуси, criteria,
    policy или execution authority. Draft 0.5 SHA-256:
    `89cfd37e94b705cc6a157ec170ff7fdec5d476609525dd3695ae3e4e5602046c`.

-   **Draft 0.16:** синхронизира текущите Per-Class препратки (G0-VAL-E2
    ред, §2.2, §5) от Draft 0.3 към Draft 0.5 и записва в §5 E2-D04 /
    Per-Class Draft 0.5 като избрана от собственика (2026-12-12)
    следваща стъпка; паралелно с Master R6.7. Не променя
    E2-D04/E2-D05/E2-D06/E2-D08/E2-D10/HD-E2-01...08/G0/G0-VAL-E2/D6.6b
    статуси, criteria, policy или execution authority. Draft 0.5
    SHA-256:
    `cb3a57df6fd0a8ad0adabcacf400cd7f42e242c13eeee2bfe7a44e88b4aee8a4`.

-   **Draft 0.16 (уточнение):** в §2.2 ред E2-D04 колоната „Резултат от
    документалния review" е уточнена спрямо Per-Class Draft 0.5
    (предложени, но неприети граници за snapshot/enumeration и race
    handling). Не променя колоната „Какво остава необходимо за G0",
    статуси, criteria, human decisions или execution authority.

-   **Draft 0.17 (локален pointer-sync кандидат):** актуализира текущите
    Per-Class препратки към Draft 0.9 в G0-VAL-E2, §2.2 и §5; добавя към
    E2-D04 изричното разграничение между enumeration completeness и
    attribution certainty и OPEN зависимостите за UID namespace/mapping
    и process/thread credential semantics; записва, че тези нерешени
    зависимости, когато могат да променят finding set, блокират
    `COMPLETE_NO_FINDING` и CLEAN. Записва ChatGPT source-alignment
    review на Draft 0.9 като PASS за техническа съгласуваност, без
    technical approval или human acceptance. Синхронизира указателите
    към Human Decision Sheet Draft 0.4 и paired Master R6.8.
    E2-D01...D12, HD-E2-01...08, трите cross-cutting точки, G0-VAL-E2 и
    G0 остават OPEN; D6.6b остава NOT APPROVED. Не променя policy, human
    decisions, authority или execution permission.

-   **Draft 0.18 (локален pointer-sync кандидат):** отстранява F-08,
    като §2.2 вече сочи към Human Decision Sheet Draft 0.4 и правилния
    worksheet pointer към Register Draft 0.17; §5 сочи към paired Master
    R6.9. Sheet Draft 0.4 и Per-Class Draft 0.9 не са променяни. Запазва
    всички OPEN/NOT APPROVED статуси и всички authority/execution
    граници.

**Версия 0.21 (локален документален continuity кандидат):** добавя
E2-D04 UID Namespace and Task-Credential Semantics Analysis Draft 0.2 и
ChatGPT Adversarial Review Draft 0.1 като текущи supporting review
documents; записва verdict `PASS WITH MATERIAL FINDINGS` за Draft 0.1 и
че F-01...F-03 са адресирани документално в Draft 0.2, което все още не
е повторно независимо/външно прието. Запазва UID namespace authority,
comparison namespace, task credential unit, task coverage,
race/visibility и reviewer authority като OPEN. Сдвоява Register Draft
0.21 с Human Decision Sheet Draft 0.6 и Master R7.2. Отбелязва
owner-reported upload само за Analysis Draft 0.1; Draft 0.2 и
adversarial review са нови локални файлове и upload-ът им не се твърди.
Не променя E2-D04, E2-D03, E2-D11, HD-E2-07, G0-VAL-E2, G0, D6.6b, human
decisions, authority или execution permission. **Версия 0.22 (предходен
локален документален continuity кандидат):** добавя
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_TARGET_UID_AUTHORITY_COORDINATE_DECISION_PROPOSAL_DRAFT_01.md`
като отделен owner-decision proposal за authoritative coordinate на
lease `target_uid`. Предложената посока е initial user namespace на
kernel instance, който притежава persistent UID pool, но тя е изрично
source-consistent inference/recommendation, не установен факт или прието
решение. Документът описва source facts, алтернативи, mapping contract и
fail-closed последствия; изисква потвърждение на allocator→pool→lease
lineage. UID authority, comparison namespace и task credential evidence
unit остават OPEN; Per-Class Draft 0.12 не се променя. Сдвоява Register
Draft 0.22 с Sheet Draft 0.7 и Master R7.3. Не променя критерии, policy,
human decisions, OPEN/NOT APPROVED статуси, authority или execution
permission.

**Версия 0.22 change log (local documentary continuity candidate):**
adds the Target UID Authority Coordinate Decision Proposal Draft 0.1 and
updates only the active continuity pointers to Sheet Draft 0.7 / Master
R7.3. The recommendation (initial user namespace of the UID-pool-owning
kernel) is explicitly not accepted; confirmation of allocator→pool→lease
identity lineage remains required. Per-Class Draft 0.12 and Analysis
Draft 0.2 are not modified. All E2-D04/E2-D03/E2-D11, HD-E2-01...08,
cross-cutting OPEN items, G0-VAL-E2 and G0 remain OPEN; D6.6b remains
NOT APPROVED. No Lab/DB/runtime work, implementation, tests, Claude
execution, permissions, production, commit or push is authorized.

**Версия 0.24 (локален source-inspection authorization кандидат):**
записва изричното owner разрешение от 2026-12-13 за ограничена read-only
source inspection от Claude по allocator→UID-pool record→Access
Ledger/lease→launcher→E2 target_uid lineage. Добавя Task Draft 0.1 с
точни scope/prohibitions/evidence requirements; разрешението не включва
DB/runtime/host inventory, изпълнение на код/тестове, промени,
permissions, production, commit или push. Актуализира supporting
references към Analysis Draft 0.3 и Target UID Authority Proposal Draft
0.2; синхронизира Sheet Draft 0.9 и Master R7.5. Lineage остава OPEN до
преглед на реални source evidence; всички HD-E2-01...08,
E2-D04/E2-D03/E2-D11, G0-VAL-E2 и G0 остават OPEN; D6.6b остава NOT
APPROVED.

**Версия 0.23 (локален документален decision-and-analysis кандидат):**
записва изричното owner решение от 2026-12-13 за initial user namespace
на kernel instance, който притежава persistent UID pool, като
authoritative coordinate за lease `target_uid`, условно на доказване на
allocator→pool record→lease lineage. Добавя Proposal Draft 0.2 и
Analysis Draft 0.3; common comparison coordinate е същият initial user
namespace, а proc-status-rendered UID стойностите трябва да бъдат mapped
към него. Изрично документира, че наличните източници разграничават UID
pool journal и Access Ledger, но не доказват allocator namespace
coordinate или запазване на UID до lease. Актуализира Sheet pointer към
Draft 0.8 и paired Master към R7.4. Не попълва HD-E2-01...08;
E2-D04/E2-D03/E2-D11, G0-VAL-E2 и G0 остават OPEN; D6.6b остава NOT
APPROVED. Няма Lab/DB/runtime inspection, Claude execution,
implementation, tests, permission changes, production action, commit или
push.

**Версия 0.25 (локален documentary source-trace adjudication
кандидат):** записва резултата от owner-provided Claude read-only source
trace за `/home/lab/pishadow_v3`:
`LINEAGE NOT ESTABLISHED IN THE SEARCHED V3 SCOPE`. В проверения scope
не са намерени UID allocator, UID pool record/journal, UID-bearing
lease, launcher или E2 `target_uid` caller. Access Ledger lease-ът е
experiment launch lease по `unit`/`invocation_id`, не UID lease. Добавя
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_SOURCE_TRACE_ADJUDICATION_DRAFT_01.md`
и Analysis Draft 0.4; уточнява, че owner-accepted initial-user-namespace
coordinate остава conditional design decision, но няма идентифициран
concrete V3 pool-owning component. Не препоръчва V2 search без отделно
owner искане; V2 е legacy, а източникът на allocator не е посочен.
Static pool versus `DynamicUser` остава OPEN. Per-Class Draft 0.12 и
всички HD-E2-01...08/E2-D01...D12/G0-VAL-E2/G0 OPEN статуси се запазват;
D6.6b остава NOT APPROVED. Няма ChatGPT Lab verification,
DB/runtime/host inventory, code/test execution, changes, permissions,
production, commit или push. **Версия 0.26 (локален V3 UID
producer-contract кандидат):** записва изричното потвърждение на
собственика от 2026-12-13, че бъдещата UID identity/provisioning и
trusted launcher capability е V3-owned, а не V2 или неуточнен външен
allocator. Добавя
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_INVOCATION_BINDING_CONTRACT_DRAFT_02.md`.
Запазва като отделен исторически owner-accepted baseline един
`v3-research` UID + trusted system-level launcher с experiment identity
чрез system unit/cgroup. Не решава дали broker-facing `v3-research` UID
е същият като E2 lease target UID или отделен lease-owned principal;
static pool versus `DynamicUser`, namespace coordinate за non-pool mode,
invocation-binding source of truth и E2 mapping/technical acceptance
остават OPEN. Не променя Per-Class Draft 0.12, HD-E2-01...08,
G0/G0-VAL-E2 или D6.6b статуса; няма implementation или execution
permission.

**Версия 0.26 change log:** добавя V3 UID Producer and
Invocation-Binding Contract Draft 0.1; записва owner-confirmed V3
ownership на бъдещата identity/provisioning + trusted launcher
capability; запазва prior owner-accepted stable `v3-research`
UID/system-level launcher посоката и отваря изрично
broker-principal-versus-E2-target-UID relationship reconciliation. Не
избира static pool/`DynamicUser`, не променя Per-Class Draft 0.12, human
decisions, OPEN статути, техническо одобрение или execution authority.

**Версия 0.27 (локален adversarial design-review continuity кандидат):**
добавя UID-role and pre-execution review Draft 0.1 и
Producer/Invocation-Binding Contract Draft 0.2. Записва
whole-visible-`/proc` collision при shared/persistent `v3-research` UID
и self-match hazard при E2 след стартиране на target-UID task; коригира
proposed sequence към pre-execution E2 и post-start actual unit/cgroup
attestation. Препоръката за отделен lease-owned execution UID остава
техническа препоръка, не owner decision. Static pool/`DynamicUser`,
namespace coordinate за non-pool mode, Access Ledger state/order,
downstream gate и broker peer-identity contract остават OPEN. Per-Class
Draft 0.12, HD-E2-01...08, G0/G0-VAL-E2 и D6.6b статусите не се
променят.

## 6. Change / evidence log

-   Draft 0.3 запазва G0 closure register и D6E sub-register от Draft
    0.2.

-   Draft 0.4 актуализира E2 sub-register въз основа на E2 G0 Design
    Contract Draft 0.1 и E2 Surface Specification Draft 0.3.

-   Draft 0.5 установява
    `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md` като
    единствен текущ E2 G0 design review target; предходните E2 документи
    остават lineage.

-   Draft 0.5 изрично записва F-01/F-02 separation на E2
    observation/result и downstream disposition/action, като downstream
    lifecycle owner остава OPEN.

-   Draft 0.5 записва F-03 mandatory class set само от одобрен declared
    scope; pending signals/timers остават E2-D07.

-   Добавени са три cross-cutting OPEN точки: overall-result
    aggregation/precedence, evidence schema/persistence location и
    owner/reviewer roles; те не заменят E2-D01...D12.

-   E2-D01...D12 са отразени като OPEN; не е маркирано нито едно решение
    като прието или затворено.

-   Запазено е разграничението E2 G0 design criterion срещу E3(b) G1/G2
    evidence и AW-4 отделен G1/G2 evidence ред.

-   Draft 0.6 актуализира §5 спрямо наличните E2 design, human decision
    и consistency review документи; не променя критериите или approval
    статусите.

-   Draft 0.7 регистрира E2 Per-Class Enumeration & Failure Contract
    Draft 0.1 като допълващ proposal за E2-D04...D06 и D08; canonical E2
    Design Specification не се заменя.

-   Draft 0.8 синхронизира supplementary proposal references към
    Per-Class Draft 0.3 и D09 Draft 0.5; статутите остават PROPOSED /
    NOT APPROVED и OPEN.

-   Draft 0.7 не затваря E2-D04...D06/D08 или други OPEN редове;
    proposal-ът очаква независимо review.

-   Запазени са E2 / BL-1/BL-2 / D6E authority и lifecycle границите.

-   G0-VAL-E2 и G0-D6E остават OPEN; G0 остава OPEN; D6.6b остава NOT
    APPROVED.

-   Не са изпълнявани команди, тестове, DB/Lab/runtime операции или
    промени.

-   Ограничената read-only source inspection от Claude по Task Draft 0.1
    е отчетена като изпълнена; резултатът е adjudicated в
    `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_SOURCE_TRACE_ADJUDICATION_DRAFT_01.md`.
    Това не разрешава нова inventory, DB/runtime/host inspection,
    code/test execution, writes, permissions, sandbox implementation,
    Phase 1C-1, Production, commit или push.

-   Draft 0.8 синхронизира E2 sub-register с Per-Class Contract Draft
    0.3 и D09 Completion & Budget Proposal Draft 0.5.

-   Записва ChatGPT source-alignment review на D09 като documentary
    consistency review, не като независим reviewer sign-off.

-   Актуализира Human Decision Sheet reference към Draft 0.2; не попълва
    нито едно човешко решение.

-   E2-D01...D12, трите cross-cutting точки, HD-E2-01...08, G0-VAL-E2 и
    G0 остават OPEN; D6.6b остава NOT APPROVED.

-   Не се дава execution authority и не се разрешава Lab/DB/runtime
    работа.

-   **Draft 0.19 (локален pointer-sync кандидат):** актуализира текущите
    Per-Class препратки в G0-VAL-E2, §2.2 и §5 към Draft 0.11; записва
    Gemini targeted follow-up PASS по четирите поставени проверки, без
    да го представя като пълно техническо одобрение или human
    acceptance; ADV-02 е разрешен, ADV-01 остава OPEN за E2-D05. Сдвоява
    Register Draft 0.19 с Master R7.0 и непроменения Human Decision
    Sheet Draft 0.4. Per-Class Draft 0.11 SHA-256 е локално проверен:
    `feb4124be9b5b14e4b4fd761b850dcabd3ea0a3c3d72c73878fcaa8050baeeca`
    (76,194 bytes; 620 lines). Източниковите Register 0.18 и Master R6.9
    бяха прочетени чрез пълния Files text export; raw-byte
    материализацията им не беше достъпна, затова не се твърди
    byte-for-byte baseline verification. Не се променят
    технически/човешки решения, OPEN/NOT APPROVED статуси, authority или
    execution permission. Не са извършвани Lab/DB/runtime операции,
    тестове, Project upload, commit или push.

-   Draft 0.28 records the process-role reconciliation: the earlier
    accepted `User=v3-research` experiment-worker model and later
    per-invocation UID-pool lease direction are not yet reconciled. The
    precise term is broker-client/research principal (`v3-research`),
    not broker daemon identity (`pishadow-data` in the historical
    model).

-   The working recommendation is that the actual experiment worker use
    the per-invocation lease-owned UID, while `v3-research` remains a
    launcher/control principal only if separately justified. This
    narrows/supersedes the earlier worker decision and is explicitly
    NEEDS OWNER DECISION; no proxy, process tier, pool selection or
    implementation is approved.

-   `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_RESEARCH_AND_UID_POOL_PROCESS_ROLE_ADJUDICATION_DRAFT_01.md`
    is documentary analysis only. E2-D04, G0-VAL-E2, G0 and D6.6b
    statuses remain OPEN / NOT APPROVED; Per-Class Draft 0.12 remains
    unchanged.

-   Paired with Human Decision Sheet Draft 0.13 and Master Continuity
    R7.9. No Lab/DB/runtime action, tests, code, permissions,
    production, commit or push.

## 7. Historical status archive

### Historical record --- Draft 0.29 owner decision and broker binding update

-   HD-E2-09 is ACCEPTED by the owner on 2026-12-13. The previously
    referenced file
    `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_BROKER_PEER_IDENTITY_AND_INVOCATION_BINDING_ADJUDICATION_DRAFT_01.md`
    is not present in the supplied R10.9 document set and is not relied
    on as current evidence. The current worksheet's HD-E2-09 record is
    the owner-decision reference.

-   Pool-backed per-invocation UID is selected as the experiment worker
    OS identity model. This is not D6.6b approval: pool journal,
    allocation/recovery, recipient isolation and real tests remain OPEN.

-   Corrected the broker identity chain to the later D6.5/D6.6 history:
    `SCM_PIDFD` per message → systemd unit/InvocationID → cgroup
    cross-check; `(unit, InvocationID)` is the broker authorization
    principal. The historical unsafe `SO_PEERCRED → pidfd_open(pid)`
    fallback remains rejected.

-   `v3-research` is not the worker UID and is not a proxy. It is
    optional as a constrained launch-request/control principal only if
    an actual caller is demonstrated.

-   The UID-pool journal and Access Ledger remain separate authorities.
    No third source of truth is introduced.

-   E2-D04, E2-D03, E2-D11, G0-VAL-E2 and G0 remain OPEN; D6.6b remains
    NOT APPROVED; Per-Class Draft 0.12 remains unchanged.

-   No Lab/DB/runtime/host inspection, code, tests, permission changes,
    production, commit or push.

-   Draft 0.29 supersedes the former §5 owner-decision request: HD-E2-09
    is now accepted. The next action is the broker/launcher
    invocation-binding contract review, not another request for the same
    decision.

-   Draft 0.30 adds the systemd `ExecStartPre=!` gate as a documentary
    candidate only. No human decision is changed; HD-E2-09 remains
    accepted and all other OPEN/NOT APPROVED statuses are preserved.

-   Draft 0.31 records the source-grounded Phase 1B library boundary and
    missing production caller. The next task is exact source-level
    API/caller review, not new architecture.

-   Draft 0.32 adds a bounded Claude source-only handoff. It is not
    executed and does not authorize runtime, DB, tests, writes or
    implementation.

## 8. Draft 0.33 --- Claude source report adjudication

-   Owner-provided Claude report (2026-12-13T10:13Z) verdict:
    `PARTIAL LIBRARY CAPABILITY ONLY`.
-   Reusable capability: pure `ledger_v3.prepare` / `_prep_launch`
    transitions and append-only `Ledger.append` store with cooperative
    thread/flock serialization, write-ahead marker, write/fsync, apply
    and recovery behavior.
-   No production writer/caller, no broker consumer, no E2 module, no
    UID allocator/pool journal/target UID producer, no PIDFD helper or
    `GetUnitByPIDFD` client, and no `InvocationID` source was found in
    the searched V3 source scope.
-   Launch record key set has no target UID, UID lease reference or E2
    result reference. `unit` and `invocation_id` are caller-provided
    strings; inspected source does not attest them to the actual systemd
    invocation.
-   "Single writer" is cooperative serialization, not process/UID
    authorization. File mode `0o600` at creation does not establish
    existing file/directory ownership or a trusted writer boundary.
-   `ledger_v3.py` and `ledger_store.py` are reported untracked;
    repository HEAD was not reread. No commit/push or code change is
    authorized.
-   Systemd `ExecStartPre=!` remains a candidate only; no
    unit/helper/runtime evidence exists in the searched source. The
    report also identifies Phase 1A `SO_PEERCRED → PID → cgroup`
    documentation as conflicting with later D6.5/D6.6 `SCM_PIDFD` design
    history; source implementation is absent.
-   Next: documentary integration contract for one trusted V3-owned
    pre-start writer reusing the existing library, resolving writer
    authority, actual invocation binding, UID/E2 cross-reference, append
    ordering and failure recovery. No new Ledger/journal, proxy or
    implementation.
-   All existing OPEN/NOT APPROVED statuses and Per-Class Draft 0.12 are
    preserved. No Lab/DB/runtime/host inventory, tests, permissions,
    production, commit or push.

## 9. Draft 0.34 --- Access Ledger launch-writer integration contract

-   Added
    `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_01.md`.
-   Reuse-only direction: one trusted V3-owned launch-writer path over
    existing `ledger_v3` + `ledger_store`; no second Ledger, UID
    journal, proxy or silent schema expansion.
-   Proposed cross-record correlation: trusted `launch_attempt_ref`,
    conditionally mapped to existing Ledger `launch_id` only after
    semantic confirmation; UID-pool and E2 evidence retain their own
    authority and carry the same correlation key.
-   E2 remains read-only with respect to Access Ledger and UID
    lifecycle. E2 evidence must be durable before Ledger authorization;
    exact evidence persistence/schema remains OPEN.
-   `ExecStartPre=!` and PIDFD → systemd unit/InvocationID remain
    candidate only; actual Lab behavior is not verified.
-   **Critical unresolved semantic gate:** Claude report says
    `_prep_launch` produces `RUNNING`. The writer append proposed before
    `ExecStart` is invalid unless source review proves `RUNNING` means
    authorization/lease active, not worker actually started. Do not
    reinterpret state or add `PREPARED` without separate review.
-   Failure after successful append but before worker start requires an
    authorized `close(aborted)`/recovery caller; none was found in the
    source report.
-   Next: bounded read-only source adjudication of `_prep_launch` state
    semantics, downstream consumers, `close(outcome=aborted)` and
    resume/recovery callers. No tests, runtime, DB, writes or
    implementation.
-   HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN; E2-D04 OPEN; G0/G0-VAL-E2
    OPEN; D6.6b NOT APPROVED; Per-Class Draft 0.12 unchanged.

## 10. Draft 0.35 --- RUNNING semantics inspection handoff

-   Added bounded handoff
    `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_RUNNING_SEMANTICS_AND_ABORT_RESUME_INSPECTION_TASK_DRAFT_01.md`.
-   Scope: static source/docs/tests inspection only for `_prep_launch`
    state semantics, downstream `RUNNING` consumers, `launch_id`,
    `close(outcome=aborted)`, resume/expiry, recovery and caller
    classification.
-   Explicitly prohibits tests/application execution, DB, `/proc`,
    systemd/runtime, writes, permissions, implementation, commit and
    push.
-   The decisive result must be one of `PRE-START SEMANTICS COMPATIBLE`,
    `PRE-START SEMANTICS INCOMPATIBLE`, or `SEMANTICS UNRESOLVED`.
-   Pre-start Ledger append remains NOT APPROVED pending that evidence.
    No new state or schema is authorized.
-   HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN; E2-D04 OPEN; G0/G0-VAL-E2
    OPEN; D6.6b NOT APPROVED; Per-Class Draft 0.12 unchanged.

## 11. Draft 0.36 --- RUNNING semantics adjudication and owner-decision gate

-   The bounded Claude source-only report dated 2026-12-13T10:29Z is
    adjudicated in
    `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_RUNNING_SEMANTICS_AND_ABORT_RESUME_SOURCE_ADJUDICATION_DRAFT_01.md`.
-   Verdict: `SEMANTICS UNRESOLVED`. Code consumers treat `RUNNING` as a
    recorded authorization/lease; documentation does not define that
    domain meaning. No production abort/recovery caller was found in the
    searched scope.
-   Pre-start Ledger append remains NOT APPROVED.
-   Owner decisions required: domain meaning of `RUNNING` and acceptance
    of lease time starting at append; single trusted abort/recovery
    authority and trigger.
-   Additional OPEN issue: permanent Ledger uniqueness of `unit` may
    conflict with reusable systemd unit names/restarts.
-   Integration Contract Draft 0.2 supersedes Draft 0.1 as current
    documentary pointer. No new Ledger state/schema is proposed.
-   HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN; E2-D04 OPEN; G0/G0-VAL-E2
    OPEN; D6.6b NOT APPROVED; Per-Class Draft 0.12 unchanged / NOT
    APPROVED.
-   No implementation, tests, DB/runtime, `/proc`, systemd runtime,
    permissions, production action, commit or push.

## 12. Draft 0.37 --- owner acceptance of D04 RUNNING meaning and coordinator responsibility

Owner decisions received 2026-12-13:

-   `HD-E2-D04-RUNNING-01`: **ACCEPTED**. `RUNNING` means durable
    authorization/lease recorded, not worker-start proof. Lease time
    starts at durable append and includes pre-start delay. No new
    state/schema.
-   `HD-E2-D04-ABORT-02`: **ACCEPTED --- responsibility boundary only**.
    One trusted V3 launch coordinator owns append → activation/start and
    coordination of failure/uncertain-outcome reconciliation.

The coordinator's exact evidence-based abort trigger, crash recovery
across process/host interruption, idempotency, uncertain-append
resolution and resume protocol remain OPEN. The source-only report's
`SEMANTICS UNRESOLVED` verdict is preserved as the finding about the
inspected source/docs; owner acceptance supplies the domain definition
but is not source/runtime verification.

**Remaining immediate technical blocker:** the Ledger's reported
permanent/global `unit` uniqueness must be reconciled with systemd
unit-name reuse/restart semantics. No uniqueness relaxation or naming
scheme is selected. Writer OS authorization, actual PIDFD/systemd
binding, E2 persistence/lineage, append degradation/recovery, broker and
FD recipient isolation remain OPEN.

Historical pointers at the cited revision (superseded): Integration Contract Draft 0.3; Human Decision Sheet
Draft 0.22; Master Continuity R8.8. E2-D04 remains OPEN; G0 and
G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED; Per-Class Draft 0.12
remains unchanged / NOT APPROVED. Pre-start append remains NOT APPROVED.

Owner reports that the updated documents were uploaded to Lab. This is
owner-reported only; no independent Lab hash/content verification is
claimed. No code, tests, DB/runtime, permissions, production action,
commit or push was performed or authorized.

## 13. Draft 0.38 --- bounded Ledger `unit` identity/systemd lifecycle source review

**Owner action:** owner confirmed upload of the R8.8 document set; this
is owner-reported and not independently Lab-verified. Owner agreed to
proceed with the next source-only review.

**Prepared handoff:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_LEDGER_UNIT_IDENTITY_AND_SYSTEMD_REUSE_INSPECTION_TASK_DRAFT_01.md`.

**Question:** does the actual V3 launch design provide a distinct
systemd `unit` name for every Ledger launch/resume attempt, or does it
reuse a stable unit name in conflict with Ledger's reported
permanent/global uniqueness?

**Required evidence:** exact Ledger validation/uniqueness/replay lines;
exact V3 unit definitions and launch callers; restart/retry/resume
lifecycle intent; source-vs-doc-vs-test-vs-inference separation;
scenario matrix; one bounded verdict. No assumptions based solely on
general systemd support for template/transient units.

**Allowed scope:** static V3 source and documentation inspection only.
No tests/application execution, DB, `/proc`, systemd manager/runtime,
host inventory, permissions, writes, implementation, production,
staging, commit or push.

**Verdict options:**
`COMPATIBLE — EXISTING PER-ATTEMPT UNIT IDENTITY PROVEN`;
`INCOMPATIBLE — STABLE UNIT REUSE REQUIRED`;
`UNRESOLVED — UNIT LIFECYCLE NOT SPECIFIED`. No naming scheme or
uniqueness relaxation is authorized.

**Current gate:** unit uniqueness vs systemd lifecycle OPEN. Pre-start
Ledger append NOT APPROVED. HD-E2-09 and both accepted D04 owner
decisions remain ACCEPTED; HD-E2-01...08 OPEN; E2-D04/G0/G0-VAL-E2 OPEN;
D6.6b NOT APPROVED; Per-Class Draft 0.12 unchanged / NOT APPROVED.

## 14. Draft 0.39 --- adjudication of Ledger unit-identity/systemd lifecycle review

**Claude source-only report:** 2026-12-13T11:41Z; verdict
`UNRESOLVED — UNIT LIFECYCLE NOT SPECIFIED`.

**Ledger behavior reported:** `_prep_launch` applies permanent/global
uniqueness checks to `launch` and `resume`; existing `unit`, `launch_id`
and `invocation_id` values remain in state indexes through close,
resume, lease lapse and expiry. Replay reconstructs the indexes.
Therefore each new launch/resume record requires a new value for all
three identifiers. This is a reported code fact, not an independently
verified ChatGPT repository inspection. The Ledger document does not
currently document the global `unit` uniqueness rule.

**Systemd/design evidence:** no experiment worker unit, launcher,
template/transient definition, production launch caller, restart policy
or retry design was found in the searched source scope. The only found
service/timer pair is an unrelated exchange-info collector. The report
excluded `protocols/results/` and `review_archives/`; V2 was not
searched. Systemd lifecycle behavior remains UNKNOWN.

**Adjudication:** neither per-attempt unit identity nor stable-unit
reuse is proven as an accepted V3 design. Do not relax Ledger
uniqueness, invent a naming scheme, infer a template/transient strategy,
or infer production intent from test fixture names.

**Next bounded task:** prepared
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_UNIT_LIFECYCLE_EVIDENCE_GAP_CLOSURE_INSPECTION_TASK_DRAFT_01.md`
to inspect only the two previously excluded V3 repository areas
`protocols/results/` and `review_archives/` for authoritative unit
lifecycle evidence. Historical/draft/test material must not be elevated
to current authority. V2 remains out of scope.

**Current gate:** unit uniqueness vs systemd lifecycle OPEN; detailed
abort/crash recovery OPEN; pre-start Ledger append NOT APPROVED.
HD-E2-09 and both D04 owner decisions remain ACCEPTED; HD-E2-01...08
OPEN; E2-D04/G0/G0-VAL-E2 OPEN; D6.6b NOT APPROVED; Per-Class Draft 0.12
unchanged / NOT APPROVED. No implementation/runtime authority, code
changes, tests, DB, permissions, production action, commit or push.

## Historical version 0.40 --- unit-lifecycle evidence-gap closure (status at that revision)

**Evidence received:** Claude source-only report dated
2026-12-13T11:54Z, verdict
`NO AUTHORITATIVE UNIT-LIFECYCLE DESIGN FOUND IN SEARCHED AREAS`. The
inspected areas were only `protocols/results/` and `review_archives/`.
Textual files in the former were searched; numeric `parquet`, `npz` and
`npy` files were not searched. The archives contained historical Ledger
copies/tests/docs and review diffs, not an authoritative worker/systemd
lifecycle decision.

**Combined source finding:** existing Ledger logic requires globally
unique `unit`, `launch_id` and `invocation_id` values for every launch
or resume record. Those indexes persist across close/lapse/expiry and
are rebuilt by replay. This is a reported source fact, not independent
ChatGPT repository verification.

**Adjudication:** the bounded evidence-gap search is complete. No
authoritative V3 unit-lifecycle design was found in the searched areas.
This does not prove repository-wide absence. No stable unit reuse
requirement was found. No naming mechanism is selected.

**New owner decision:** `HD-E2-D04-UNIT-IDENTITY-03` in Human Decision
Sheet Draft 0.25 asks whether one worker unit identity is used per
launch/resume attempt or reused stably. Recommended choice is one fresh
unit identity per attempt because it preserves current Ledger
uniqueness. This is a semantic cardinality decision only;
template/transient/static creation mechanism and trusted systemd
attestation remain later technical design questions.

**Historical status at Draft 0.40:** owner decision OPEN. Unit identity
policy OPEN at that revision. This status is historical and superseded by the subsequent explicit
owner acceptance recorded in the later HD-E2-D04-UNIT-IDENTITY-03 decision record. Exact
systemd mechanism OPEN. Detailed abort/crash recovery OPEN.
E2-D04/G0/G0-VAL-E2 OPEN. D6.6b NOT APPROVED. Per-Class Draft 0.12
unchanged / NOT APPROVED. Pre-start Ledger append NOT APPROVED. No
implementation/runtime authorization, code changes, tests, DB,
permissions, production action, commit or push.

## Historical version 0.41 --- owner acceptance of worker-unit identity cardinality

Owner accepted `HD-E2-D04-UNIT-IDENTITY-03` on 2026-12-13: **Option A
--- one distinct, globally non-reused worker systemd unit identity for
every Access Ledger launch/resume attempt.**

This is a semantic identity-cardinality decision aligned with the
existing Ledger permanent/global uniqueness rule for `unit`. Stable
unit-name reuse is not accepted. The decision does not select static,
template-instance, transient or another systemd creation mechanism and
does not prove actual systemd behavior.

**Status:** HD-E2-D04-UNIT-IDENTITY-03 ACCEPTED --- OPTION A. Exact
unit-creation mechanism, actual systemd unit/InvocationID attestation,
restart/retry semantics, abort/crash recovery, writer OS authorization,
E2 persistence/lineage, degraded-append reconciliation, broker
implementation and FD isolation remain OPEN. E2-D04/G0/G0-VAL-E2 remain
OPEN. D6.6b remains NOT APPROVED. Pre-start Ledger append remains NOT
APPROVED. No implementation/runtime authorization, code changes, tests,
DB, permissions, production action, commit or push.

## Historical version 0.42A --- systemd InvocationID ordering and pre-start mechanism adjudication

**Claude report:** source-only systemd mechanism comparison dated
2026-12-13T12:09Z; verdict
`NO CANDIDATE PROVEN — DESIGN CONTRACT INCOMPLETE`.

**Reported source facts:** - `_UNIT` accepts
`pishadow-exp-[A-Za-z0-9._-]{1,120}.service`; conventional
template-instance names containing `@` are rejected. - No V3
coordinator, launcher, worker unit, PIDFD helper, E2 module, UID-pool
producer or production Ledger caller was found in the searched source
scope. - Static and transient candidates may fit the unit-name
expression but have no existing V3 design/caller. The report did not
inspect external D6.5/D6.6 documents or verify Lab systemd version.

**Independent official systemd documentation check:** - `$INVOCATION_ID`
is assigned when a unit transitions from inactive to activating or
active and is passed to all processes in that unit. - Required
`ExecStartPre=` commands run before `ExecStart=`; failure prevents
`ExecStart=`. `ExecStartPre=` is not for long-running processes;
children forked by it are killed before the next service process. -
`GetUnitByPIDFD()` returns the actual unit ID and InvocationID for a
PIDFD and is documented as added in systemd 253.

These general documentation facts do not establish the Lab systemd
version, effective unit credentials, filesystem access or runtime
behavior.

**Sequence adjudication:** distinguish systemd unit activation from
worker `ExecStart=`. The candidate order is: systemd activation →
short-lived pre-start helper → actual PIDFD / `GetUnitByPIDFD()`
attestation → independent E2 → durable Access Ledger append → worker
`ExecStart=`. `$INVOCATION_ID` is not itself authority. The previously
accepted phrase `append → activation/start` is ambiguous and requires
owner clarification; the responsibility owner remains the single trusted
launch coordinator.

**Additional uniqueness gap:** Ledger's permanent uniqueness is enforced
at append. If systemd activation happens first, a crash before append
can leave an activated unit name absent from Ledger history. A durable
pre-activation attempt identity is required. Existing
`launch_attempt_ref` plus the future UID-pool lease record is a
candidate correlation anchor, but no UID-pool producer or permanent
non-reuse guarantee is proven. Do not add a second registry/journal.

**New owner decision:** `HD-E2-D04-ORDER-04` in Human Decision Sheet
Draft 0.27 asks whether to accept activation → pre-start attestation →
E2 → append → worker ExecStart, or defer. Recommended Option A.

**Status:** per-attempt unit identity ACCEPTED. Exact systemd mechanism
OPEN. Event ordering OPEN pending owner decision. Durable pre-activation
attempt identity OPEN. Lab systemd version/API availability OPEN. Writer
OS authorization, abort/crash recovery, E2 persistence/lineage,
degraded-append reconciliation, broker implementation and FD isolation
OPEN. E2-D04/G0/G0-VAL-E2 OPEN; D6.6b NOT APPROVED. Pre-start Ledger
append NOT APPROVED. No implementation, tests, DB/runtime, permissions,
production action, commit or push.

## Historical version 0.42B --- current E2-D04 status and next owner decision

**Accepted owner decisions:** - `HD-E2-D04-RUNNING-01`: `RUNNING` means
durable authorization/lease recorded. - `HD-E2-D04-ABORT-02`: one
trusted launch coordinator owns launch and failure/uncertain-outcome
reconciliation. - `HD-E2-D04-UNIT-IDENTITY-03`: one distinct globally
non-reused worker unit identity per Ledger launch/resume attempt.

**New decision OPEN:** `HD-E2-D04-ORDER-04` asks the owner to confirm
systemd activation → pre-start actual PIDFD/InvocationID attestation →
independent E2 → Ledger append → worker `ExecStart=`. This distinguishes
systemd unit activation from worker execution and is required if the
Ledger record must contain actual systemd-assigned InvocationID.

**Historical pointers at the cited revision (superseded):** Integration Contract Draft 0.8; Human Decision
Sheet Draft 0.27; Master Continuity R9.3; Claude read-only Pre-Start
Order & Attempt-Identity Durability Review Task Draft 0.1.

**Current gates:** exact systemd mechanism OPEN; event ordering OPEN;
durable pre-activation attempt identity OPEN; Lab systemd version/API
availability OPEN; writer OS authorization OPEN; abort/crash recovery
OPEN; E2 persistence/lineage OPEN; degraded-append reconciliation OPEN;
broker implementation and FD isolation OPEN. E2-D04/G0/G0-VAL-E2 OPEN;
D6.6b NOT APPROVED; pre-start Ledger append NOT APPROVED.

## Historical version 0.43 --- owner acceptance of HD-E2-D04-ORDER-04

**Owner decision:** `HD-E2-D04-ORDER-04` ACCEPTED --- OPTION A, on
2026-12-13.

**Accepted order:** systemd unit activation → short-lived pre-start
actual PIDFD / `GetUnitByPIDFD()` InvocationID attestation with cgroup
cross-check → independent E2 read-only gate → durable Access Ledger
append → worker `ExecStart=`. Systemd activation is not worker start;
`$INVOCATION_ID` is corroborating data, not an authorization source by
itself.

**Decision scope:** event ordering only. No implementation, systemd unit
mechanism, UID-pool behavior, writer permission, runtime/API capability,
E2 implementation, crash recovery, tests, G0/G0-VAL-E2, D6.6b,
production or pre-start append execution is approved.

**Historical pointers at the cited revision (superseded):** Integration Contract Draft 0.9; Human Decision
Sheet Draft 0.28; Master Continuity R9.4; Claude Read-Only Pre-Start
Order & Attempt-Identity Durability Review Task Draft 0.2.

**Next blocker:** prove a durable pre-activation attempt identity and
unit-name non-reuse anchor that survives crash-before-Ledger-append,
using an existing V3 authority such as `launch_attempt_ref` / UID-pool
lease record only if its actual producer and permanence guarantee are
evidenced. No second registry/journal.

**Current gates:** event ordering ACCEPTED; exact systemd mechanism
OPEN; durable pre-activation attempt identity OPEN; Lab systemd
version/API availability OPEN; writer OS authorization OPEN; abort/crash
recovery OPEN; E2 persistence/lineage OPEN; degraded-append
reconciliation OPEN; broker implementation and FD isolation OPEN.
E2-D04/G0/G0-VAL-E2 OPEN; D6.6b NOT APPROVED; pre-start Ledger append
NOT APPROVED.

## Historical version 0.44 --- post-acceptance continuity synchronization

**Owner decision remains:** HD-E2-D04-ORDER-04 ACCEPTED --- OPTION A, as
recorded in Draft 0.43. No change to decision scope.

**Historical pointers at the cited revision (superseded):** Integration Contract Draft 0.9; Human Decision
Sheet Draft 0.29; Master Continuity R9.5; Claude Read-Only Pre-Start
Order & Attempt-Identity Durability Review Task Draft 0.2.

**Next technical action:** bounded read-only review of the durable
pre-activation attempt identity and unit-name non-reuse anchor,
including actual V3 producer/consumer lineage, crash-before-append
windows, and systemd version/API evidence. The prepared Claude task is a
handoff artifact; it has not been executed in this session.

**Gates:** event ordering ACCEPTED; durable pre-activation attempt
identity OPEN; exact systemd mechanism OPEN; Lab systemd version/API
availability OPEN; writer OS authorization OPEN; abort/crash recovery
OPEN; E2 persistence/lineage OPEN; degraded-append reconciliation OPEN;
broker implementation and FD isolation OPEN. E2-D04/G0/G0-VAL-E2 OPEN;
D6.6b NOT APPROVED; pre-start Ledger append NOT APPROVED. No
implementation, tests, DB/runtime, permissions, production action,
commit or push.

## Historical version 0.45 --- bounded result: no pre-activation identity producer found

**Evidence received:** owner-provided Claude read-only report dated
2026-12-13T13:06Z for `/home/lab/pishadow_v3`, branch `main`, HEAD
`d0f4d1581f08df5c54cec14849de086327051f23`. The bounded search found no
`launch_attempt_ref` producer, UID-pool lease producer, planned-unit
name reservation or pre-activation durable non-reuse authority in the
searched paths/file types. Ledger uniqueness is enforced only on append.
The report did not inspect `/tmp/Project`, Phase 1A registry contents,
host systemd version or runtime; absence claims remain bounded to its
stated search scope.

**Adjudication:** the report confirms that Ledger uniqueness protects
only names represented by durable Ledger records. A systemd activation
that crashes before append has no Ledger record; the report says an
unknown unit/InvocationID is rejected by `find_launch`, so broker
authorization fails closed. This does not create permanent historical
non-reuse for that unrecorded activation.

**New owner decision OPEN:** `HD-E2-D04-UNIT-SCOPE-05` asks whether the
accepted non-reuse policy applies to (A) every systemd activation,
including pre-append failures, or (B) only durable Ledger launch/resume
attempts that can proceed to worker `ExecStart=`. Option B is
recommended because it preserves the accepted Ledger-scoped wording and
does not introduce a parallel identity registry; it explicitly leaves
failed pre-start helper activations outside permanent project-level
history. No option is assumed accepted.

**Historical pointers at the cited revision (superseded):** Integration Contract Draft 1.0; Human Decision
Sheet Draft 0.30; Master Continuity R9.6.

**Next action:** obtain owner decision on HD-E2-D04-UNIT-SCOPE-05. Until
then, identity-scope ambiguity remains OPEN. Separately, Lab systemd
version/API availability remains OPEN and requires separately authorized
read-only runtime inspection; do not infer it from public man pages.

**Gates unchanged:** HD-E2-D04-ORDER-04 ACCEPTED (Option A event order);
HD-E2-D04-UNIT-IDENTITY-03 ACCEPTED; HD-E2-D04-UNIT-SCOPE-05 OPEN;
E2-D04/G0/G0-VAL-E2 OPEN; D6.6b NOT APPROVED; pre-start Ledger append
NOT APPROVED. No implementation, tests, DB/runtime, `/proc`, systemd
manager/runtime, host inventory, permissions, production action, commit
or push.

------------------------------------------------------------------------

## Version 0.46 --- owner decision and Lab systemd capability evidence

**HD-E2-D04-UNIT-SCOPE-05: ACCEPTED --- OPTION B.** Permanent unit-name
non-reuse is scoped to durable Access Ledger `launch`/`resume` attempts.
A pre-append activation that fails before durable append is not an
authorized worker launch; worker `ExecStart=` must not run and broker
authorization must remain absent. The project does not require permanent
project-level identity history for such helper-only activations. Reuse
is outside the accepted policy until systemd has released/unloaded the
failed unit. Ledger uniqueness for recorded attempts is unchanged.

**Lab systemd capability evidence --- owner-reported,
2026-12-13T13:29Z:** `systemctl --version` reported
`systemd 259 (259.5-0ubuntu3.4)`; D-Bus Manager `Version` reported
`259.5-0ubuntu3.4`; introspection reported `GetUnitByPIDFD` (`h` →
`osay`) and `GetUnitByInvocationID` (`ay` → `o`). This closes version
and method-availability evidence based on the owner-provided output. The
methods were not invoked and authorization was not checked. ChatGPT has
not independently verified Lab.

**Still OPEN:** actual method invocation and effective authorization;
`ExecStartPre` credentials/capabilities and Ledger write permission;
exact unit mechanism; abort/crash/uncertain-append recovery; E2
persistence/lineage; degraded-append reconciliation; broker
implementation and FD isolation. E2-D04, G0-VAL-E2 and G0 remain OPEN;
D6.6b NOT APPROVED; pre-start Ledger append NOT APPROVED.

**Historical pointers at the cited revision (superseded):** Master Continuity R9.7; Human Decision Sheet Draft
0.31; Integration Contract Draft 1.1.

**No authorization expansion:** this update does not approve API calls,
policy/permission changes, implementation, tests, DB/runtime changes,
production, commit or push.

## Version 0.47 --- authorization review scope and R9.7 upload confirmation

**Owner-reported upload:** R9.7 document set uploaded to Lab, confirmed
by the owner. No independent Lab hash/content verification is claimed.

**Next review authorized by owner:** bounded read-only inspection of
`GetUnitByPIDFD` D-Bus authorization/policy, actual existing systemd
unit/helper credentials and capabilities, and existing Ledger writer
callers plus file/directory access controls. No API invocation, unit
activation, policy/permission change, file edit, test, DB/runtime
mutation or implementation is authorized.

**Evidence status:** systemd version/API availability is OWNER-REPORTED
VERIFIED; method authorization and behavior remain OPEN. Effective
helper credentials remain NOT ESTABLISHED unless an actual deployed
helper exists. Ledger OS writer authorization, E2 read authorization,
worker write denial, and full principal/operation mapping remain OPEN.

**Gates unchanged:** E2-D04, G0-VAL-E2 and G0 OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT APPROVED. No architecture, principal, unit
mechanism or implementation decision is made by this review
authorization.

## Version 0.48 --- read-only authorization review findings

**Source:** owner-provided Claude report
`Pasted markdown(20261213-140304).md`; `/home/lab/pishadow_v3`, `main`,
HEAD `d0f4d1581f08df5c54cec14849de086327051f23`, checked
`2026-12-13T13:48Z`; SHA-256
`f7cbfe52e1df0c6859724411ce9682534bea0e88b2b457b22cfc1c53f1f6b957`.
**Verdict:** `PARTIALLY PROVEN`.

-   **D-Bus:** inspected systemd bus policy explicitly allows
    `GetUnitByPIDFD` and `GetUnitByInvocationID` in the default context.
    Effective authorization is not fully proven: local polkit rules, all
    other bus configuration and systemd 259.5 internal checks were not
    fully inspected. Neither method was invoked. PIDFD provenance
    remains OPEN.
-   **Pre-start:** no V3 coordinator/helper/worker unit exists in the
    inspected scope; proposed helper credentials/capabilities are
    `NOT PRESENT / NOT ESTABLISHED`.
-   **Ledger:** no production append caller, configured production
    Ledger path/file, or E2 component/evidence path was found in the
    inspected scope. `flock`/thread locks are cooperative, not OS
    authorization.
-   **Filesystem:** inspected V3 directories are `lab:lab`, mode `775`;
    `/home/lab` is `750`. ACLs and `lab` group membership are not fully
    inventoried. The report identifies `lab` as member of `sudo` and
    `lxd`. No real Ledger file ACL/owner/mode can be asserted without a
    path.
-   **No design selection:** this review selects no coordinator, writer
    principal, Ledger path, unit mechanism, capability set or new
    registry.

**Owner decision inputs:** define or explicitly defer (1) the
coordinator/ writer responsibility and (2) whether an OS-enforced Ledger
writer boundary is required, including the authority/path owner when a
Ledger is introduced. This register does not select a principal, path,
mode, group, ACL or capability set.

**Gates unchanged:** E2-D04, G0-VAL-E2 and G0 OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT APPROVED. No implementation or permission
change is authorized.

**Historical companion pointers recorded at Draft 0.48 (superseded):** Master Continuity R10.0;
Human Decision Sheet Draft 0.33 (file suffix 34); Access Ledger
Integration Contract Draft 1.4 (file suffix 14). Historical pointers
above remain historical and are not rewritten.

## Version 0.49 --- owner acceptance of OS-enforced Ledger writer boundary

**Owner decision (2026-12-13): ACCEPTED.** Access Ledger write, replace,
and rename authority must be OS-enforced and restricted to the trusted
V3 coordinator. Workers, `v3-research`, and other untrusted processes
must be denied direct write/replace/rename access. Privileged system
administration is a separate trusted boundary.

This accepts the required security property only. It does not select a
service UID, unit, Ledger path, owner/group, mode, ACL, capability set,
or implementation mechanism, and it does not authorize permission
changes or execution. `flock`/thread locks alone do not satisfy this
requirement.

**Status:** requirement ACCEPTED; implementation/design proof OPEN.
E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b NOT APPROVED; pre-start
Ledger append NOT APPROVED as implementation permission.

**Upload:** owner confirmed upload of the prior R9.9 files to Lab. R10.0
companion files are newly generated local artifacts; upload not
confirmed.

**Historical companion pointers recorded at Draft 0.49 (superseded):** Master Continuity R10.0;
Human Decision Sheet Draft 0.33 (file suffix 34); Access Ledger
Integration Contract Draft 1.4 (file suffix 14).

## Version 0.50 --- minimum OS-enforced Ledger writer contract proposal (2026-12-13)

**Accepted source decision carried forward:** owner accepted the
OS-level requirement that only the trusted V3 coordinator may write,
replace or rename the Access Ledger, while workers, `v3-research` and
other untrusted processes are denied those operations. Privileged system
administration is a separate trusted boundary.

**Draft 0.50 contribution:** the Access Ledger Integration Contract
Draft 1.5 now defines the minimum operation-level security property,
identity separation requirement, filesystem/parent-directory coverage,
positive and negative proof obligations, fail-closed conditions, and
unresolved choices. It deliberately selects no UID/GID, service account,
path, owner/group/mode/ACL, capability, unit mechanism or sandbox
configuration.

**Key evidence caveat:** the prior Claude report identifies `lab` as a
member of `sudo` and `lxd`; `getfacl` was unavailable and group
membership was not fully inventoried. Therefore the design must not
assume `lab` is an ordinary unprivileged principal. No actual
coordinator/worker process or configured production Ledger path was
found in the inspected scope.

**Required next evidence:** bounded source-only feasibility review of
the existing Ledger store's exact append/atomic-commit operations and
current V3 callers/configuration. Identify required filesystem
operations and whether the accepted boundary can be met without a
parallel Ledger or schema change. No host/DB/systemd/`/proc` runtime
inspection, tests, permission changes, implementation or production
action is included.

**Status:** accepted policy requirement; design contract proposal
defined; feasibility and effective OS authorization remain OPEN.
HD-E2-01...08, E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT APPROVED for implementation.

**Historical companion pointers recorded at Draft 0.50 (superseded):** Master Continuity R10.1;
Human Decision Sheet Draft 0.34 (file suffix 35); Access Ledger
Integration Contract Draft 1.5 (file suffix 15); Claude source-only
feasibility review task Draft 0.1 (file suffix 01).

## Historical version 0.51 --- source-feasibility result and owner recovery-role decision

**Owner decision recorded:** `recover_uncertain()` is ACCEPTED as an
exclusive responsibility of the same trusted Ledger writer identity used
for append/commit. A separate permanent recovery writer or independent
operator process is not part of the accepted model. This does not
authorize implementation or execution.

**Source review result:** Claude `PARTIALLY ESTABLISHED`, checked
2026-12-13T14:28Z at HEAD `d0f4d1581f08df5c54cec14849de086327051f23`. In
the inspected repository scope, append uses parent-directory
intent-marker create/unlink and fsync; failure handling may rename
markers; quarantine may create sidecars and truncate;
`recover_uncertain()` may truncate the Ledger and rename a marker. No
production caller, configured production path, or coordinator was found
in that scope.

**Acceptance criteria refinement:** the trusted writer boundary
necessarily includes parent-directory mutation for the current protocol.
It is not sufficient to grant only write access to the Ledger inode. The
broader directory authority and its ability to rename/unlink entries,
including the Ledger, is an explicit residual design/security constraint
requiring future OS-level proof. Sidecar marker creation is also within
the trusted writer boundary. Read-only consumers use `load_state()`;
`Ledger()` is not a read-only constructor because it opens `O_RDWR`.

**Liveness observation:** blocking exclusive `flock` can be delayed by
shared reader locks. This is a source-level risk only; no runtime stall
was measured and no locking change is authorized.

**Next evidence dependency:** a production Ledger path and real
coordinator/worker topology must first be established from a production
caller/configuration. Only then can a bounded read-only Lab
permission/credential inspection be scoped. No generic host-wide audit,
identity/path selection, implementation, tests, or permission changes
are authorized by this entry.

**Status:** source feasibility is PARTIALLY ESTABLISHED; effective OS
authorization remains OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b
NOT APPROVED; pre-start Ledger append NOT APPROVED for implementation.

**Historical companion pointers recorded at Draft 0.51 (superseded):** Master Continuity R10.2;
Human Decision Sheet Draft 0.35 (file suffix 36); Access Ledger
Integration Contract Draft 1.6 (file suffix 16).

## Version 0.52 --- bounded production path/topology result (2026-12-13)

**Evidence source:** owner-provided Claude read-only report checked
2026-12-13T14:39Z at `/home/lab/pishadow_v3`, `main`, HEAD
`d0f4d1581f08df5c54cec14849de086327051f23`. Verdict:
`NO PRODUCTION PATH/TOPOLOGY FOUND IN INSPECTED SCOPE`.

**Findings in the inspected scope:** - No configured production Access
Ledger path/key/environment variable or production Ledger caller was
found. - No V3 coordinator or worker unit was found. - The only V3 units
returned by the specified filters were
`pishadow-v3-exchangeinfo.service` and its timer. The service is an
Exchange Info collector, not a Ledger coordinator/worker. -
`PISHADOW_REGISTRY_DIR` is the Phase 1A registry path, not the V3 Access
Ledger. `EXCHANGE_INFO_DIR` belongs to the unrelated collector. - No
deployed entrypoint/unit calling `recover_uncertain()` was found in the
inspected scope. - Test and measurement Ledger paths are not production
paths.

**Scope limitation:** repository and systemd searches were bounded by
the report's stated filters/exclusions and run as `lab` without sudo.
This is not a host-wide absence claim. No runtime-opened path, `/proc`,
effective credentials, file/parent-directory metadata, ACL, mount
options or effective authorization was inspected. Candidate-path
metadata was `NOT APPLICABLE` because no production candidate was
evidenced.

**Adjudication:** the result blocks a meaningful path-specific effective
permission audit. Do not invent a path or unit name. The next
prerequisite is a production V3 integration/deployment design that
identifies the canonical Ledger path/configuration source and
coordinator/worker topology. Until then, keep the security contract
deployment-neutral. No UID/GID, account, unit name, filesystem
ownership/mode/ACL, capabilities or sandbox mechanism is selected.

**Owner decisions carried forward:** OS-enforced sole-writer policy
ACCEPTED; `recover_uncertain()` assigned to the same trusted writer
identity ACCEPTED. These are requirements/responsibility decisions, not
implementation authorization.

**Status:** source feasibility remains PARTIALLY ESTABLISHED; production
path/topology NOT FOUND IN INSPECTED SCOPE; effective OS authorization
OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT APPROVED for implementation.

**Historical companion pointers recorded at Draft 0.52 (superseded):** Master Continuity R10.3;
Human Decision Sheet Draft 0.36 (file suffix 37); Access Ledger
Integration Contract Draft 1.7 (file suffix 17).

## Version 0.53 --- Production V3 Integration Design Proposal Draft 0.1

**Owner authorization:** document-only Production V3 Integration Design
Proposal preparation ACCEPTED. This is not implementation approval.

**Proposal:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_01.md`.

The proposal defines a deployment-neutral logical flow:
coordinator/attempt correlation → durable UID lease → per-attempt
systemd activation and actual PIDFD/InvocationID attestation →
independent E2 read-only observation and durable evidence → trusted
existing Ledger append → worker `ExecStart` under the per-invocation
leased UID → direct broker request with per-message PIDFD validation.

It preserves source-of-truth separation: - UID-pool authority owns UID
lifecycle; - E2 owns observation evidence; - systemd owns actual
unit/invocation identity; - Access Ledger owns scientific launch
authorization/exclusivity; - broker owns per-request authorization; -
coordinator owns orchestration and reconciliation.

No second Ledger, UID journal, broker proxy, or general orchestration
layer is proposed.

**Critical open issue:** current Integration Contract Draft 1.7 has
stale recovery text inconsistent with the owner-accepted same-writer
`recover_uncertain()` responsibility. The proposal records this for
successor-contract reconciliation; it does not invent an automatic
recovery trigger. Pre-start helper credentials/process mapping versus
worker leased-UID credentials also remains a feasibility question.

**No deployment selections:** production path, unit names/mechanism,
account, UID/GID, permissions/ACL, capabilities, sandbox, E2 persistence
and schema remain OPEN.

**Status:** proposal DOCUMENTED --- NOT APPROVED; effective OS
authorization OPEN; E2-D04/G0-VAL-E2/G0 OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT AUTHORIZED.

## Version 0.54 --- Proposal Draft 0.1 cross-document review

**Review source set:** Master Continuity R10.4; Register Draft 0.53;
Human Decision Sheet Draft 0.37; Access Ledger Integration Contract
Draft 1.8; Production V3 Integration Design Proposal Draft 0.1.

**Review verdict:**
`PARTIALLY ALIGNED — MATERIAL DOCUMENTARY CORRECTIONS REQUIRED BEFORE INDEPENDENT REVIEW`.

**Findings recorded:** - F-01 MAJOR: proposal baseline/version pointers
were stale. - F-02 MAJOR: coordinator's sole authorized OS writer
principal versus possible pre-start helper process/credentials was
insufficiently explicit. - F-03 MAJOR: pre-start helper/E2 observer must
not execute under the leased target UID, or whole-visible `/proc` E2 may
observe the helper itself. - F-04 MAJOR: recovery contradiction remains
in current Contract Draft 1.8 §§4.1/7 and is acknowledged by §18.2;
accepted same-writer responsibility does not define an automatic
trigger/procedure. - F-05 MAJOR: durable pre-activation anchor
requirement in Contract §18.1 needs lifecycle reconciliation with
accepted Ledger-scoped Option B in §19.1. - F-06 MODERATE: durable
`launch_attempt_ref` producer/uniqueness and compatibility with existing
Ledger `launch_id` remain unproven.

**Corrected candidate:** Production V3 Integration Design Proposal Draft
0.2. Separate review report:
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_CROSS_DOCUMENT_REVIEW_DRAFT_01.md`.

**No decision/status changes:** no new human decision is requested;
E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b NOT APPROVED; pre-start
Ledger append NOT AUTHORIZED. This review is not independent sign-off
and is not implementation approval.

**Next dependency:** prepare a successor Contract revision reconciling
stale recovery body text without defining an automatic trigger; then
obtain an independent documentary review. No new table, journal, schema,
process identity, unit, path or permission is approved.

## Historical version 0.55 --- Access Ledger Contract Draft 1.9 reconciliation (superseded)

**Documentary result:** Contract Draft 1.9 corrects the normative
recovery wording in §§4.1/7 to match the accepted
same-trusted-writer-identity responsibility for `recover_uncertain()`.
It does not define or authorize an automatic recovery trigger or
procedure. Trigger, evidence, invocation procedure, idempotency,
crash/restart and resume remain OPEN; uncertain/degraded append remains
fail-closed.

**Identity-scope reconciliation:** Draft 1.9 distinguishes pending
pre-append activation correlation while the systemd unit may still be
active/loaded from permanent project-level identity history. Accepted
Option B remains unchanged: permanent non-reuse applies to durable
Ledger launch/resume attempts; a proven failed pre-append preparation
after systemd release/unload does not require permanent project-level
history. The pending reservation producer/lifecycle and crash
reconciliation remain OPEN.

**Companion pointer correction:** Production V3 Integration Design
Proposal Draft 0.3 corrects Draft 0.2's stale title/version metadata and
updates its authority pointers to Master R10.5 / Register 0.54 / Human
Decision Sheet Draft 0.38 / Contract 1.9.

**No status/decision change:** same-writer recovery responsibility
ACCEPTED; HD-E2-D04-ORDER-04 ACCEPTED (event order only);
HD-E2-D04-UNIT-SCOPE-05 ACCEPTED (Option B). E2-D04, G0-VAL-E2 and G0
remain OPEN; D6.6b NOT APPROVED; pre-start Ledger append NOT AUTHORIZED.
No implementation or runtime authorization.

**Independent review handoff:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_INDEPENDENT_DOCUMENTARY_REVIEW_TASK_DRAFT_01.md` prepared as a read-only document-review task. It does not authorize Lab/source/runtime/DB execution or edits.

## Historical version 0.56 --- E2-D04 documentary repair after independent review (superseded by Version 0.57)

**Historical local authority pointers recorded at Draft 0.56 snapshot (superseded):**
- Master Continuity R10.7 (local candidate).
- Human Decision Sheet Draft 0.40 (filename suffix 41; local candidate).
- Access Ledger Launch-Writer Integration Contract Draft 2.0 (local candidate).
- Production V3 Integration Design Proposal Draft 0.4 (local candidate).

**Independent review disposition:** the 2026-12-13 review returned
`FAIL — MATERIAL FINDINGS`. Version/header and pointer hygiene and
Contract section numbering were material findings. Draft 0.56 records
the documentary repair candidates; it does not represent that a new
independent review has passed.

**Additional OPEN dependencies:** helper is not a second writer principal
and must not run under the leased target UID; exact mechanism remains
OPEN. The three-way `committed` / `proven-absent` /
`uncertain/degraded` classification capability is not established by the
current source evidence and requires re-review of the primary 2026-12-13
14:28Z report/source. Coordinator/helper crash after systemd activation
but before durable append remains an explicit pending-attempt lifecycle
case; identity reuse remains blocked until release/unload is proven; no
worker start, Ledger authorization or UID release is inferred.

**No decision/status changes:** E2-D04, G0-VAL-E2 and G0 remain OPEN;
D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT
AUTHORIZED. No implementation, runtime, permission or production
authority is created.

## Version 0.57 --- E2-D04 identifier and cross-document pointer repair

**Historical local authority pointers recorded at Draft 0.57 snapshot (superseded):**
- Master Continuity R10.8.
- Human Decision Sheet Draft 0.41 (filename suffix 42).
- Access Ledger Launch-Writer Integration Contract Draft 2.1.
- Production V3 Integration Design Proposal Draft 0.5.
- Claude Independent Documentary Review Task Draft 0.3.

**Review of R10.7:** Claude returned `FAIL — MATERIAL FINDINGS`.
The previous three MAJOR findings were corrected in substance. Remaining
F-01 MAJOR concerned inconsistent Contract 2.0 identifiers. F-02/F-03/F-04
were moderate findings concerning the failure table, broker pointer and
historical pointer labels. F-05/F-06 were minor heading/header hygiene
findings.

**Documentary repairs recorded:** Contract 2.1 restores unique normative
subsection IDs, makes §19's current owner-decision status explicit,
separates historical addenda, adds the coordinator/helper pre-append crash
case to the normative failure table, and records the recovery evidence
classification as OPEN. Proposal 0.5 corrects the broker pointer to the
available UID Producer/Broker Invocation Binding Contract Draft 0.4
(§§2 and 4 only). Its §3 candidate launch/helper sequence is NOT ADOPTED
and is not relied on. The support contract is documentary only. Historical pointer labels
are superseded; historical headings are normalized.

**Review limitations:** the R10.7 reviewer did not read Master, Register
and Sheet fully. The R10.8 candidate has not yet received independent
review. No owner upload confirmation or independent Lab verification is
recorded.

**No decision/status changes:** HD-E2-01...08 remain OPEN; accepted
decisions remain ACCEPTED; E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b
remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED.
No implementation, runtime, permission or production authority is created.

------------------------------------------------------------------------

## Historical version 0.58 --- R10.8 independent-review reconciliation (superseded)

Claude's full-document review of the R10.8 package returned
`FAIL — MATERIAL FINDINGS (narrowed)`. Contract 2.1 and Proposal 0.5
were found substantively repaired. The remaining MAJOR findings were
Master R10.8 current-pointer and current-gates inconsistencies. Moderate
findings concerned historical closeout labels/statuses, the old helper
candidate, broker supporting-file identity and the missing broker
adjudication pointer. Minor findings concerned Proposal cross-references
and failure-table formatting.

Draft 0.58 repairs the current pointer block, labels all prior companion
pointers as historical snapshot records, marks the Draft 0.2 "next step"
section as historical, removes the false §1393 reference, and records the
missing broker adjudication artifact as unavailable in the supplied set.
The broker support contract is cited only for §§2 and 4; §3 is explicitly
NOT ADOPTED. The exact support-file hash/size/line count is recorded in
Master R10.9.

All accepted decisions remain ACCEPTED: HD-E2-09, RUNNING-01, ABORT-02,
UNIT-IDENTITY-03, ORDER-04 Option A, UNIT-SCOPE-05 Option B, OS
sole-writer, and same-writer `recover_uncertain()` responsibility.
HD-E2-01...08 remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN;
D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT
AUTHORIZED. No implementation or runtime authority is created.

------------------------------------------------------------------------

## Historical version 0.59 --- R10.11 pointer synchronization (2026-12-13)

This revision synchronizes current authority pointers after the R10.10
documentary review (Task Draft 0.5) and records the bounded R10.11 repair set. It synchronizes
the current Master, Sheet, Contract, Proposal, Broker support contract and
review-task pointers; marks obsolete version snapshots as historical; removes
the duplicate section number; and records current accepted E2-D04 decisions
without changing their scope.

No decision or gate changes. HD-E2-09 and accepted E2-D04 decisions remain
ACCEPTED. HD-E2-01...08 remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN;
D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED.
No implementation, runtime, permission or production authority is created.

------------------------------------------------------------------------

## Current version 0.60 --- R10.12 documentary reconciliation (2026-12-13)

This revision synchronizes the current authority pointers to Master R10.12, Human
Decision Sheet Draft 0.44 (filename suffix 45), Contract Draft 2.4, Proposal
Draft 0.8 and Broker support Contract Draft 0.6 after the independent R10.11
review; relabels Version 0.59 as historical; and corrects the table structure of
the historical E2-D04 snapshot row in §2.2 (cell text now stays inside its column
boundaries). The current E2-D04 disposition paragraph is unchanged.

All accepted decisions remain ACCEPTED: HD-E2-09, RUNNING-01, ABORT-02 (responsibility boundary only), UNIT-IDENTITY-03, ORDER-04 Option A, UNIT-SCOPE-05 Option B, OS-level sole-writer and same-writer `recover_uncertain()` responsibility. HD-E2-01...08 remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED; Per-Class Draft 0.12 remains NOT APPROVED. No implementation, runtime, permission or production authority is created.
