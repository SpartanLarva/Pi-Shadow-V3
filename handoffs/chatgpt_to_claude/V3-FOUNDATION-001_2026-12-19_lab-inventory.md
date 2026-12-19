# V3-FOUNDATION-001 — Read-only Lab inventory for V3 build

**Task ID:** V3-FOUNDATION-001
**Date issued:** 2026-12-19
**Issued by:** ChatGPT (within the Owner's explicit project-wide working authorization)
**Priority:** P0
**Working branch:** development/v3-build
**Base:** main at 33539df3df07e23677f595a26a7f7ab9a1d2b0b7

## Objective

Establish the current, evidence-backed state of the existing Lab environment relevant to building Pi Shadow V3 from a clean V3 architecture. Identify what already exists, what actually runs, what produces usable data, and what is missing. This inventory is the immediate input to the unified V3 backbone, practical development roadmap, and first implementation slice.

## Context

The project goal is a new V3 research laboratory from market data through discovery, scientific validation, economic evaluation, candidate review, and human-approved Dry execution. V2 code, schemas, worker layout, queues, DSL, Factory and dashboard are not to be copied as V3 architecture. Prior experience and scientific lessons may inform requirements.

Relevant repository context:
- README.md — project goal and repository role.
- PISHADOW_V3.md — safety and evidence principles.
- DECISION_LOG.md — accepted decisions and boundaries.
- architecture/V3_ARCHITECTURE_RECONSTRUCTION_DRAFT_01.md — documentary reconstruction only; not an approved target architecture.
- The Owner-provided V3 backbone discussion identifies a seven-group/approximately 30 logical-worker proposal, the nine-area functional framing, scientific safeguards, and a proposed thin end-to-end synthetic-candidate slice. These are inputs to evaluate, not an instruction to copy every proposed worker into code.

The Owner has now explicitly authorized routine project organization, architecture work within existing safety boundaries, and implementation planning without asking for permission at each ordinary step. Critical architecture/policy/risk/production decisions remain with the Owner. The immediate task below is strictly read-only.

## Scope

Inspect only the existing Lab resources relevant to V3's current starting point:
1. Existing V3 project directories and source files, including (if present) the V3 backbone draft, architecture draft, project context, current implementation, audits and test material.
2. Current market-data sources and collection paths that may be available to V3. Determine whether they are V3-native, shared infrastructure, or V2-only.
3. Data stores and actual data availability: data types, symbols/instruments, time coverage, granularity, approximate row/file counts and freshness where safely measurable.
4. Existing V3 workers/components and their real status.
5. Current relevant processes/services and recent evidence of successful production of data or artifacts.
6. Existing tests and whether they can be run safely without modifying system state.
7. Machine constraints that materially affect the first implementation slice (CPU, memory, storage, Python/runtime versions).

For each relevant component or capability, distinguish:
- EXISTS — source/configuration/resource is present.
- RUNNING — a process/service is currently active.
- PRODUCING — there is direct recent evidence it produces the expected output.
- CONSUMED — a downstream V3 component actually reads/uses that output.
- NOT IMPLEMENTED — no implementation found within the inspected scope.
- UNKNOWN / NOT VERIFIED — evidence is insufficient.

Do not infer PRODUCING from RUNNING or CONSUMED from EXISTS. Include evidence for every positive status and describe the bounded scope of negative findings.

## Restrictions

- READ ONLY. Do not edit, create, delete, rename, migrate, install, upgrade, configure, restart, stop or launch anything on Lab.
- Do not modify V2, V3, databases, services, processes, scheduled jobs, environment settings or repository state on Lab.
- Do not run commands that may mutate data or create persistent artifacts. Do not run migrations, collectors, workers, backtests or test suites unless their read-only nature is certain; otherwise report them as not run.
- Do not use sudo. If a necessary inspection genuinely requires elevated access, report the exact command, why it is needed, and what fact it would establish. The Owner will execute sudo if appropriate.
- Never expose credentials, tokens, private keys, account balances, private user data, internal IPs/hostnames/account names or private absolute filesystem paths in GitHub artifacts. Do not copy secret-bearing configuration or raw private data into the repository. Use sanitized project-relative paths and generic resource labels.
- Do not assume V2 assets are approved V3 dependencies. Classify their ownership and coupling only.
- Do not decide unresolved architecture, data-source, persistence, deployment or risk questions. Present evidence and implications.
- No production access or production-affecting actions.

## Expected deliverables

1. A concise inventory report in Channel B, with:
   - inspection date and exact Lab environment identity described only in a safe generic form;
   - inspected scope and commands/methods used;
   - component/status matrix using the statuses above;
   - data-source and data-availability summary;
   - actual producer/consumer evidence;
   - tests/checks actually run and exact outcomes, or explicit NOT RUN;
   - resource constraints relevant to the first slice;
   - gaps, uncertainties, and any exact sudo commands that need Owner execution.
2. A short recommendation for the smallest safe first V3 implementation slice, grounded in what exists. Do not implement it in this task.
3. Any evidence too sensitive for the public repository must remain on Lab; report only its type and why it was excluded. Do not attach raw private evidence.

## Acceptance criteria

- The report clearly separates EXISTS, RUNNING, PRODUCING and CONSUMED.
- Every claim about live state is supported by direct evidence from this inspection.
- No V2 component is labelled a V3 component without proof of V3 ownership/use.
- No changes are made to Lab or Production.
- Public report content passes the repository's §6 safety restrictions.
- The report identifies the next concrete implementation step rather than proposing a broad audit.

## Required verification

- Record read-only commands and their actual outputs or concise measured results.
- Verify timestamps/freshness using the source's own metadata where available; do not infer freshness from file names alone.
- Recheck any claimed running service/process with a second direct observation where feasible.
- If any command's read-only nature is uncertain, do not run it.
- Do not claim tests were run unless they were actually executed.
- Review the complete report for secrets and private infrastructure details before committing.

## Handoff

Commit the report on `development/v3-build` and make it available on GitHub. Do not create another branch for this task. Do not modify main. ChatGPT will independently review the report and use it to prepare the unified V3 backbone and staged development roadmap.
