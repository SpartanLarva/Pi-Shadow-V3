# Phase 1C-0 — VERIFY-AT-LEASE E2 Independent Document Review (DRAFT 0.1)

**Статус:** INDEPENDENT DOCUMENT REVIEW — NOT APPROVAL.  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **D6.6b:** NOT APPROVED.  
**Обхват:** сравнение на `PHASE_1C_0_VERIFY_AT_LEASE_E2_SURFACE_SPEC_DRAFT_03.md`, `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_CONTRACT_DRAFT_01.md` и E2 записите в G0 Decision & Criteria Register Draft 0.4.  
**Ограничение:** само документален review. Не са извършвани Lab/DB/runtime операции, inventory, команди, тестове или code changes. Не се променя нито един OPEN статус и не се дава execution authority.

---

## 1. Заключение

Двата E2 документа са съгласувани по основните инварианти:
- E2 е G0 design criterion; E3(b) и AW-4 са отделни G1/G2 evidence.
- Шестте E2 резултата са запазени като предложения.
- Declared scope и actual coverage са отделни.
- Има общ per-class enumeration contract.
- E2 е read-only и не доказва holder termination.
- E2 attribution uncertainty не се слива с R16/D6E attribution classes.
- Access Ledger остава source of truth за exclusivity.

Това е достатъчна основа за следваща редакция, но **не е G0 acceptance**. Има три материални точки за изчистване и един source-of-truth проблем.

## 2. Review findings

### F-01 — E2 result срещу lifecycle authority

**Наблюдение:** `RESIDUAL_FOUND` има предложено последствие UID да остане `QUARANTINED`, но E2 е read-only и няма право да пише/затваря Access Ledger или да променя pool lifecycle.

**Необходима редакция:** да се запише недвусмислено, че E2 произвежда observation, per-class results и overall result, но не извършва quarantine/lifecycle/ledger transition. `RESIDUAL_FOUND` означава, че UID не може да бъде считан за clean/available по предложената fail-closed policy. Кой отделен owner/компонент прилага lifecycle действието остава OPEN до изрично определяне и приемане. Не се измисля име на нов компонент и не се делегира authority по подразбиране.

**Статус:** OPEN — DESIGN CLARIFICATION + HUMAN AUTHORITY DECISION.

### F-02 — Evidence field `decision/action`

**Наблюдение:** E2 evidence record включва `decision/action`, което може да се прочете като E2 decision/execution authority.

**Необходима редакция:** разделяне на E2 observation/result evidence от downstream disposition/action evidence, ако такова бъде определено от одобрения authority owner. Точната schema, persistence location, owner и връзката между двата вида evidence остават OPEN. Не се добавят непотвърдени полета или storage locations.

**Статус:** OPEN — DESIGN CLARIFICATION.

### F-03 — `CLEAN_WITHIN_DECLARED_SCOPE` и mandatory classes

**Наблюдение:** CLEAN изисква успешно завършване на всички задължителни класове. Pending signals/timers обаче са условни в източника и E2-D07 оставя OPEN дали са задължителни.

**Необходима редакция:** mandatory class set се определя само от изрично одобрения declared scope. Нерешен клас не се изключва мълчаливо и не се отчита като успешно проверен. Pending signals/timers не се приемат за задължителни преди изричното решение по E2-D07.

**Статус:** OPEN — DESIGN CLARIFICATION + HUMAN SCOPE DECISION.

### F-04 — Source detail за mount/memory-backed objects

Surface Specification Draft 0.3 е по-конкретна от Design Contract Draft 0.1: посочва target-UID ownership или mount в namespace на UID, както и отворени memfd/shm обекти, свързани с UID. При консолидацията трябва да се запази по-пълната формулировка. Това е source-derived логическа граница, не твърдение за реална Lab visibility или наличен enumeration метод.

**Статус:** DOCUMENT ALIGNMENT.

### F-05 — Дублиране и source-of-truth риск

Surface Specification Draft 0.3 и G0 Design Contract Draft 0.1 повтарят значителна част от E2 surface, result semantics, per-class contract и authority boundaries. Draft 0.3 е по-новият и по-пълен документ по declared-scope/actual-coverage, result integrity и E2-D01…D12; Design Contract съдържа полезен acceptance checklist и по-изчерпателен списък на забранените действия.

**Препоръчана минимална стъпка:** една консолидирана E2 G0 Design Specification като единствен canonical E2 design source. В нея да се включат пълната source-derived surface от Draft 0.3, read-only/authority boundary и acceptance checklist от Design Contract, уточненията F-01…F-03 и всички OPEN точки. Съществуващите документи се запазват като lineage; не се изтриват в рамките на този review. Следващият G0 Register трябва да сочи един canonical E2 документ, а не две равнопоставени спецификации.

**Статус:** NEEDS DOCUMENT CONSOLIDATION. Не е human approval.

## 3. Проверка на съгласуваността

| Област | Резултат |
|---|---|
| E2 = G0 design criterion | СЪГЛАСУВАНО |
| E3(b) и AW-4 = отделно G1/G2 evidence | СЪГЛАСУВАНО |
| Шест E2 result classes | СЪГЛАСУВАНО като предложения |
| Declared scope / actual coverage | СЪГЛАСУВАНО |
| Per-class enumeration contract | СЪГЛАСУВАНО като логическа структура; методите остават OPEN |
| Read-only boundary | СЪГЛАСУВАНО; F-01/F-02 изискват по-ясно разделяне на резултат от действие |
| BL-1/BL-2 separation | СЪГЛАСУВАНО |
| D6E/R16 attribution separation | СЪГЛАСУВАНО |
| Overall-result aggregation/precedence | OPEN |
| Evidence schema/persistence | OPEN |
| Owner/reviewer roles | OPEN |
| Timeout/budget | OPEN |
| E2-D01…D12 | OPEN |
| G0 / D6.6b | OPEN / NOT APPROVED |

## 4. Следващ минимален ход

1. Подготвяне на една консолидирана E2 G0 Design Specification — нова draft версия, без промяна на approval статусите.
2. Независим consistency pass на консолидирания текст спрямо E2-D01…D12 и G0 Register Draft 0.4.
3. Подготовка на кратък human decision sheet само за решенията, които не могат да бъдат взети документално.
4. Read-only Lab inventory се разглежда отделно и само след изрично разрешение. G1/G2 evidence остава за съответната фаза.

## 5. Непроменени граници

- G0 остава OPEN; G0-VAL-E2 остава OPEN; D6.6b остава NOT APPROVED.
- E2-D01…D12 и трите cross-cutting точки остават OPEN.
- Няма приета E2 operational policy.
- Няма разрешение за Claude execution, sandbox implementation, Lab/DB/runtime inventory, тестове, E2/E3(b), AW-4, Phase 1C-1, Production, commit или push.
- Не се променя Access Ledger, UID lifecycle, permissions, ACL, mounts, users, systemd или runtime.
- Няма G0 closure и няма твърдение за runtime proof.

**Заключение:** E2 Draft 0.3 и Design Contract Draft 0.1 са съгласувани в основните си инварианти, но преди human acceptance е необходима една канонична спецификация и изчистване на F-01…F-03. Следващият ход е консолидация на документацията, не техническо изпълнение.
