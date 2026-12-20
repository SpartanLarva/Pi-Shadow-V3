# REPO-IMPORT-001 — Bounded Security and Publication Review

**Review date:** 2026-12-20  
**Repository/ref reviewed:** `SpartanLarva/Pi-Shadow-V3`, `development/v3-build` at `46f3acc36e954731f61004270c9afeff5ecb536e`; public default branch `main` at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`  
**Authority:** Owner-approved DL-024; publication rules in `PISHADOW_V3.md` §6; DL-015, DL-022 and DL-025  
**Disposition:** **REVIEW COMPLETE WITH LIMITATIONS — OWNER ACCEPTED RESIDUAL PUBLIC-HISTORY EXPOSURE UNDER DL-026; NO HISTORY REWRITE AUTHORIZED.**

## 1. Scope and method

This is a proportionate, read-only review of the public repository and active development branch. It covers repository visibility and access controls, public content and publication rules, bounded credential-pattern searches, dependency inventory, automation/workflow presence, and a sample of data-bearing files. It is not a penetration test, host audit, exhaustive historical secret scan or release certification.

Evidence reviewed:
- GitHub repository metadata, branch objects and repository rulesets.
- Recursive Git tree for the active development branch (766 files; tree response not truncated).
- `PISHADOW_V3.md` §6, `CLAUDE.md` public-repository rules, `.gitignore` and `.gitattributes`.
- Six targeted GitHub code searches on the default branch for common credential indicators: `BEGIN PRIVATE KEY`, `ghp_`, `AKIA`, `api_key`, `password =`, and `secret =`.
- First rows of representative audit, data-contract and experiment-result CSV files.
- Current branch corrections and the immediately preceding public commit related to the local-path disclosure.

No code, dependencies, GitHub settings, Lab, Production or runtime configuration were changed. No test or vulnerability scanner was run.

## 2. Findings

### F1 — Confirmed accidental publication of a private local filesystem path

**Severity: MODERATE. Status: CURRENT CONTENT CORRECTED; HISTORICAL EXPOSURE REMAINS.**

Commit `d2a792d0c91fdda18496d90893dabaf1e8220893` briefly added the exact Owner-provided local Windows archive path to two new public documents. This violates `PISHADOW_V3.md` §6, which prohibits private-machine filesystem paths in new documents.

Corrective commits:
- `6188297958c50dd449473fdb482134ad04a9794c` — removed the path from the recovery review.
- `46f3acc36e954731f61004270c9afeff5ecb536e` — removed it from `CURRENT_STATE.md` and recorded the incident.

The exact path is absent from the current versions of both files. However, the original commit remains in public Git history and may persist in clones and caches. No history rewrite was performed. The disclosure is a local filesystem path, not an authentication credential. **Further remediation is an Owner-reserved decision.**

### F2 — Public repository and approved historical exposure

**Severity: KNOWN / OWNER-ACCEPTED.**

GitHub reports the repository as public and `allow_forking: true`. This is consistent with the temporary public development workspace in DL-022. Public content and Git history should be treated as permanently disclosed; deleting the repository later cannot guarantee removal of third-party clones or caches.

The 403 imported historical records under `history/v3-baseline/` are explicitly approved by DL-015 to remain byte-for-byte unchanged, including their historical internal LAN addresses and private filesystem paths. This review does not treat those expressly approved records as a new violation and does not alter them. The exception does not extend to new documents or commits.

### F3 — Main branch protection is absent

**Severity: MODERATE; APPLICATION DEFERRED BY OWNER.**

GitHub reports `main.protected = false`; the repository rulesets endpoint returns an empty list. DL-025 approves only protection against branch deletion and force-push, but the Owner explicitly deferred manual application. No setting was changed. Do not treat `main` as protected until the Owner applies the settings and a fresh read confirms them.

The connector did not expose a collaborator-list endpoint in this review, so the complete collaborator/access roster is **NOT VERIFIED**.

### F4 — Dependency and automated-check inventory is absent

**Severity: MODERATE / NOT ASSESSED.**

The active branch tree contains no recognized dependency manifest or lockfile (for example `requirements*.txt`, `pyproject.toml`, `poetry.lock`, `Pipfile`, `package.json`, `uv.lock` or equivalent). No `.github/` workflow files are present in the branch tree. Consequently, dependency versions cannot be reliably enumerated and checked against known vulnerabilities from repository metadata, and no repository CI/dependency workflow was evidenced. This is a reproducibility and supply-chain visibility gap, not evidence that a specific dependency is vulnerable. No dependency file or workflow was introduced by this review.

### F5 — Credential-pattern search limitation

**Severity: NOT VERIFIED / NO MATCHES IN BOUNDED SEARCH.**

The six targeted GitHub code searches returned no matches on the default branch. The search interface used here covers the default branch; it does not establish that the active development branch, every historical commit or every blob is free of secrets. A dedicated GitHub secret-scanning alert view was not available through the connected read interface. Therefore, secret-scanning status and exhaustive secret absence are **NOT VERIFIED**. No authentication secret was confirmed by the bounded checks.

The `.gitignore` contains useful exclusions for common local environment and credential files. It is only a safety net: it cannot prevent already tracked files or historical commits from being published and does not replace review of the full diff.

### F6 — Sampled data-bearing files

**Severity: NO VIOLATION IDENTIFIED IN THE SAMPLES; NOT AN EXHAUSTIVE DATA AUDIT.**

Sampled rows from `audits/vision_vs_raw_20261205_discrepant_sample.csv`, `data_contract/vision_symbol_month_contract_v1_1_20261206.csv`, `protocols/results/EXP_0001_gate_by_symbol_day.csv` and `protocols/results/trial_ledger.csv` contain symbol/month/timestamp classifications, source-file/hash/coverage metadata and aggregated experiment statistics. The sampled rows are not raw OHLC bars, trading positions or account balances. This is a sample-based observation only; the full contents of every data file were not classified in this review.

## 3. Risk summary and required disposition

| Finding | Current disposition | Owner action |
|---|---|---|
| F1 — local path in public history | Current files scrubbed; prior public commit remains | **Decision required:** accept residual historical exposure or explicitly authorize a defined history-remediation action |
| F2 — public repo / historical records | Consistent with DL-015 and DL-022 | No change in this review |
| F3 — `main` unprotected | Known and deferred under DL-025 | Owner applies minimal settings later; verify after application |
| F4 — no dependency inventory / CI | Assessment not possible from repository manifests | Consider separately when implementation scope warrants it; no task created here |
| F5 — exhaustive secret scan unavailable | NOT VERIFIED | Use GitHub security UI or another authorized full-history scanner if assurance is required |
| F6 — sampled data files | No issue identified in sampled rows | No action from this bounded sample |

## 4. Overall conclusion

The bounded review is complete, but the repository is **not certified free of publication or supply-chain risk**. The most immediate confirmed issue is F1: a private local path entered one public commit and remains in public Git history despite correction of current files. The Owner accepted that residual exposure under DL-026 on 2026-12-20. The current-file correction stands. No history rewrite, force-push or repository deletion is authorized. No access-setting change, secret rotation, dependency installation or production action was performed by this review.

The review does not replace the required final pre-deployment security check for material changes made after this date. Human Approval remains the sole production gate.


## 5. Owner disposition

On 2026-12-20 the Owner explicitly accepted the residual public-history exposure described in F1 and agreed with the recommendation to leave Git history unchanged. This is recorded as DL-026. The current-document corrections remain in place. No history rewrite, force-push, repository deletion or destructive remediation is authorized. The acceptance does not relax the publication rules for future commits.
