# V3-FOUNDATION-003 — Completion report

**Task ID:** V3-FOUNDATION-003
**Execution status:** COMPLETE WITH DEVIATIONS (88 sanitized copies published and verified; 7 inspected candidates deliberately not published, and the two path-dependent test files and two fixture-dependent ledger tests could not be run; details below)
**Date:** 2026-12-19

## Interpretation notes

1. **Starting HEAD.** The task names expected starting HEAD `47f28439f56a43863312ab28c866e663743159de`. The remote branch tip when I started was `2f0cae208bd8c56679728e8541893149b1368544`, the commit that issued this task. `git diff` between the two showed exactly one added file, the task itself, so I treated it as the expected state (the issuing commit sits on top of the named HEAD, as in the previous task) and not as concurrent work. I re-read the remote tip immediately before the source commit: still `2f0cae2`. Resulting heads: source commit `3c38709e28d965e8da15d24bd088d034ff4bda96`; the report is committed after it and its own SHA is not recorded in it (CLAUDE.md §4).
2. **Placeholders, not working paths.** The task asks for the smallest substitutions limited to machine-specific literals and forbids a made-up path or a new configuration mechanism. Where a path was hard-coded I replaced only the literal with a clearly marked placeholder: `<V3_REPO>` (the Lab V3 repository root), `<DATA_ROOT>` (the research data root), `<LAB_WORK_DIR>` (another Lab work directory used by one input), `<SERVICE_ACCOUNT>` (the service account in the unit file). The two placeholder families that already sat behind an existing environment variable (`PISHADOW_REGISTRY_DIR` in the registry scripts and the loader, `EXCHANGE_INFO_DIR` in the snapshot collector) stay overridable through that variable. Everything else needs the placeholder replaced by the user before it can run. The copies are therefore inspectable, not runnable as published. I did not add a header or comment to any file, so that each diff contains only the approved literals; the sanitized status of every copy is recorded here.
3. **Where "candidate" ended.** The V3-FOUNDATION-002 exclusion list has 149 entries. I inspected 95 of them as candidates (the path- and account-blocked files): 88 transferred and 7 held back (see "Candidates inspected and not published"). The remaining 54 entries (26 caches, 26 binary data files, 2 review packages) are not candidates under this task and stay excluded as in the previous report.
4. **Lineage effect of sanitizing.** Some transferred result and run-info files record the SHA-256 of the original scripts (for example `script_sha256` in `*.runinfo` files and in the unpublished access log). Those recorded values refer to the Lab originals; the table below is the mapping to the published copies. Nothing was changed in those records.

## Changes made

Added 88 sanitized copies at their original relative paths, none of which existed in GitHub: `audits/` (11), `collectors/` (5, including the service unit under `collectors/systemd/`), `data_contract/` (4), `docs/` (2), `protocols/` (64: 59 scripts and 5 specification documents), `registry/` (2). The set includes the priority items of the task: `data_contract/loader.py`, `build_classification.py`, `build_symbol_month_contract.py`, `test_access_policy.py`; `registry/register_hypothesis.py`, `registry/test_loader_guard.py`; the exchangeInfo collector, its service unit and README, the two Binance Vision downloaders; `docs/V3_PHASE_1B_LEDGER.md`; the incident record as a sanitized derivative; and the audit and protocol scripts and specifications. No existing file was edited; the existing timer unit in GitHub was not touched; `history/` is unchanged.

## Changed file paths

88 files, all status `A`, listed with hashes in the table below. This report is a further `A`: `handoffs/claude_to_chatgpt/V3-FOUNDATION-003-REPORT.md`.

## Commit SHA

Source commit: `3c38709e28d965e8da15d24bd088d034ff4bda96` (88 files). The report is committed separately afterwards and does not contain its own commit's SHA.

## Transformations (exact categories, no old values)

| Category | Replacement | Occurrences | Files |
|---|---|---:|---:|
| Lab V3 repository root path | `<V3_REPO>` | 114 | 62 |
| Research data root path | `<DATA_ROOT>` | 61 | 36 |
| Another Lab work-directory path (one input path in `protocols/a2_0_measure.py`) | `<LAB_WORK_DIR>` | 1 | 1 |
| Service account name (service unit: `User=` line; Phase 1B ledger document: one sentence about OS privilege membership) | `<SERVICE_ACCOUNT>` / "the Lab service account" | 2 | 2 |
| Bridge service name (incident record: one sentence about journal sessions) | "Lab bridge" | 1 | 1 |

Method: exact byte-string replacement only; line endings, whitespace, encoding and all other bytes unchanged. No other transformation (no reformatting, no import or path-logic rewriting).

Incident record (`docs/incidents/2026-12-08-holdout-metadata-read.md`, the one modified tracked file on Lab, the version in the worktree at inspection): two substitutions (one data path, one bridge name). Everything else in the record is unchanged.

## Candidates inspected and not published (7)

| Path | Lab status | Bytes | Original SHA-256 | Disposition and reason |
|---|---|---:|---|---|
| `registry/hypotheses.jsonl` | committed | 2086 | `69dec0e8bcf642d78239977a599f9d6355df0426c6ee0498691b4eab43d75267` | EXCLUDED. It is a hypothesis-registry record file whose records contain a home-path field. The ledger test suite pins its exact hash, so sanitizing the path field would break the frozen hash and lineage contract (task rule 8). It is a registry event record (rule 6). No fixture was invented. Owner decision needed only if a public copy is wanted. |
| `registry/access_log.jsonl` | committed | 10367958 | `17c854c91bfbfd5cf9c8b9be994e59687c1201572703bb946d7f14b04943429a` | EXCLUDED as the task directs (rule 6): account/activity record, one row per data read, carries the account name on every row. |
| `PISHADOW_V3.md` | committed | 98176 | `b3e187887eb663dbf88c56aa40082b3bf773ee6680f16fa9a31f46e60e5289c8` | DEFERRED (conflict, rule 9): the path already exists in this repository with different content (8,510 bytes, SHA-256 `5853d319a31c2e0368cbabed5090fd2aaafce26e3e36420fc664e708552e8079`). I did not create a parallel name and did not compare the two files' semantics. Needs a decision by independent review. |
| `protocols/results/ABS_H2_decomp_run.log` | committed | 220570 | `10be6f18df94b4fb71c5e0a71544061e94bec3b663da1941f0bb5fd723de23ce` | EXCLUDED: historical run log containing the home path; sanitizing it would alter an evidence record (rule 6). |
| `protocols/results/ABS_H2_run_a1.log` | committed | 139608 | `2b8c6367a8cdfcbeab09321bce5e8785c7246cca4813068d4fcd2e697c78dec7` | EXCLUDED: same reason (contains the home path). |
| `protocols/results/ABS_H2_run.log` | committed | 139607 | `131b263c9f64f1c78ab62580960ab9591a43acee132efd441b3e016780bc4633` | EXCLUDED: same reason. |
| `protocols/results/EXP_0002_H1_a1_run.log` | committed | 167 | `22dd3d97dd4861bf40990f6187e7bd5f9739bf50a3e62c9f90476d025845d306` | EXCLUDED: historical run log; sanitizing it would alter an evidence record (rule 6). |

All seven original SHA-256 values and sizes were re-read on Lab after the transfer and match.

## Tests and their actual results

| Check | Method | Result |
|---|---|---|
| Originals match Lab | `sha256sum -c` of the retrieved originals against hashes computed on Lab | 132 of 132 OK (includes all 88 candidates); archive had 136 entries, 0 unsafe paths, 0 links or special entries |
| Only approved substitutions | independent script: same line count per file, and reversing the placeholders on every changed line reproduces the original line exactly; original files confirmed not to contain any placeholder | 88 files, 0 unapproved changes, 149 changed lines, line endings preserved |
| Published bytes = sanitized bytes | SHA-256 of each file in the repository tree against the sanitized value | 88 of 88 match |
| Residual private literals | search of the published files for home or data-root paths, bridge and account strings, IPv4 addresses, credential words, key markers, token prefixes | 0 matches; the word `lab` remains only as a Python variable name in 4 scripts (read and confirmed) |
| Staged-diff review | added lines of `git diff --cached` searched for the same patterns | 0 matches |
| Other identifying content | search for names, host or login tools | the Owner's chosen first name appears in 4 of the transferred files; it also appears in 14 files already in GitHub outside `history/` and in 66 baseline files, and it is not an account or host identifier, so I left it unchanged; flagged for review. Public Binance URLs remain. The incident record keeps one journal session reference. |
| Python syntax | `ast.parse` over all 79 Python files, no bytecode written | 79 parsed, 0 errors |
| Import check | `loader.py` (with `access_policy.py`, `registry_contract.py`) copied to a temporary directory, `PISHADOW_REGISTRY_DIR` set to an empty temporary directory, then `import loader` | import OK; nothing written to the directory |
| Ledger test suite (2 fixture-dependent tests) | not re-run | NOT RUN: the fixture `registry/hypotheses.jsonl` is deliberately not published; the 158-pass / 2-fail result in V3-FOUNDATION-002 stands unchanged |
| `data_contract/test_access_policy.py`, `registry/test_loader_guard.py` | not run | NOT RUN (BLOCKED): they open the frozen registry file and absolute Lab paths that exist only as placeholders in the published copies; running them would need the unpublished fixture or edits to the tests, which the task forbids |
| All other transferred scripts | not run | NOT RUN: they need the market-data volume and the placeholders resolved |
| Baseline unchanged | tree object of `history/` and `git diff --cached --name-only -- history` | 0 files changed; baseline files unchanged |
| `main` unchanged | `git ls-remote` | `33539df3df07e23677f595a26a7f7ab9a1d2b0b7` before and after |

## Confirmation: Lab, main, Production, baseline

- **Lab worktree:** read-only access only. After the transfer the Lab V3 repository still shows HEAD `d0f4d15`, 274 tracked files, 1 modified, 20 untracked, 0 stashes and 320 files in total, identical to the baseline recorded in V3-FOUNDATION-002.
- **Three temporary items from V3-FOUNDATION-002:** left untouched and verified present (path list 7,539 bytes in the Lab temporary directory; archive 2,720,655 bytes and hash list 18,825 bytes in the Lab account home). They were not deleted.
- **New this task:** no file was created on Lab. The Owner pulled the originals by running two read-only commands from the Owner's own computer; the resulting archive and hash list exist only in the Owner's download folder.
- **Production, V2, databases, services and schedules:** not accessed. No sudo.
- **`main`:** unchanged at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`. **`history/v3-baseline/`:** unchanged.
- **Read-only Lab commands used:** inspection and hashing commands (`grep`, `ls`, `stat`, `git status/log/ls-files/stash list`, `sha256sum`) and the Owner-run `tar -c` to a file in the Owner's download folder plus `sha256sum`; no write command ran on Lab.



## Sanitized copies transferred (88 files)

Every row: Lab status at inspection (committed = tracked and unmodified), original size and SHA-256 (Lab-side value, re-verified from the retrieved copy), published size and SHA-256, and the substitutions made (category and count; old values are not printed). The published copies are NOT byte-identical to the originals.

| Path | Lab status | Original bytes | Original SHA-256 | Published bytes | Published SHA-256 | Substitutions |
|---|---|---:|---|---:|---|---|
| `audits/a1_2_exec_historical_exploratory.py` | committed | 8437 | `7cd159f41efec33f3a68670ebd168d0caf79de97df05cb72eed3698bf3073a25` | 8425 | `29f57a78ae403ed29103bb9fec407cc46a835c0a123ba1912d52908faeabea93` | V3 root path -> `<V3_REPO>` x1 |
| `audits/a1_2_exec_reconcile_selection_exploratory.py` | committed | 7374 | `456ae7bc26486ff1a7454166f81c4de4b8bb7b42f986408060dbc334c19058cb` | 7362 | `046cbe2bb3b2312df06393609ea05dcc579197140bcd6ee3aafb5eca3e860694` | V3 root path -> `<V3_REPO>` x1 |
| `audits/atr_tick_by_month.py` | committed | 3299 | `7a388bbb6d3084f52884d520069025cbda0606b3940fd51a536fa5d2d8ae55c2` | 3285 | `fa0e34f993f18d2e6430d1034349f753bc5a0ad5e71224d88c245d4a121e06d9` | data root path -> `<DATA_ROOT>` x2 |
| `audits/quote_data_audit.py` | committed | 3186 | `6980567c98d4d9ff9cd0abea8bcb919db3013e38bca2993cdb9158019ffcd395` | 3172 | `56d98696aac78f2cbc8e95aa507e06fdbfa7ab6199cf6403a26fe41de96f02b2` | data root path -> `<DATA_ROOT>` x2 |
| `audits/rs_bottom_robustness_exploratory.py` | committed | 6113 | `5b9669bb391028c27f55035647110be89a6811596b9b9660eb61f0d8baca19f8` | 6099 | `b67e3cd2d4d1f4cb1f91722928b269c297e80a7d054f9a93de130e8a48918e88` | data root path -> `<DATA_ROOT>` x2 |
| `audits/rs_bottom_tier_net_exploratory.py` | committed | 3650 | `41f4e80d6499ef31bad0b81c2e3b2b0919f41a19850cf3f4e6ced05c932edf93` | 3636 | `8be55e83dd6e9e7d6d10063fc1d68f0589215636a21d6d8b8174083a5c74dae9` | data root path -> `<DATA_ROOT>` x2 |
| `audits/tick_heuristic_check.py` | committed | 4591 | `56b5ba6d1f615fd7ff225957eeda279df0caadc061c54f0d25ee95d966210bb2` | 4577 | `49201fca979d3912eda4264f1c89abb763d8b749dad8091d36fa034280291e00` | data root path -> `<DATA_ROOT>` x2 |
| `audits/universe_checks_20261206.py` | committed | 5494 | `d0210bd3ae231eaadebefa5c19a5434129ae95b6a173993326bfcd35e25f2c71` | 5468 | `8929ebdd047b63fef97251aa3c5674e4bf23ae8b6e265db15bdca04e3d528b42` | data root path -> `<DATA_ROOT>` x2; V3 root path -> `<V3_REPO>` x1 |
| `audits/universe_coverage_report.py` | committed | 4466 | `f5d906cc4f38f2994ba49b0d6380b370713c2051935035052547c15dc735277e` | 4431 | `1f69f7df615cd36260d29804c2c3425cdd42d415255f30250e29e67a9526e843` | data root path -> `<DATA_ROOT>` x5 |
| `audits/vision_rest_arbiter.py` | committed | 3471 | `031f73008b6da81ea35bb629829fabccff3202e08bffc17b15611dc79be0385a` | 3457 | `c75d4babdad0b57abd3a16aebeeba2fd1955d7d91337012c14b94ff306dfac24` | data root path -> `<DATA_ROOT>` x2 |
| `audits/vision_vs_raw_compare.py` | committed | 4848 | `743e4677c6958967eb05fe4b44e2e4854e59f125dc508998fa3aa88f0367b719` | 4834 | `71b7aaf11693b2a3293f5f9ece1ce50f7f87496fabc2b1065264ee00be42142f` | data root path -> `<DATA_ROOT>` x2 |
| `collectors/README.md` | committed | 700 | `c75f1b762b64eda712f9c8503a0579f75411d44d9e40caeeca4608eace97299c` | 693 | `182692bda9cad6919581d2ea8cb989c6c4e8a67530daf0687267c0cacfeb0db3` | data root path -> `<DATA_ROOT>` x1 |
| `collectors/exchange_info_snapshot.py` | committed | 3904 | `07046e8bfe3dd3a7b40bd3021f214cf81a5a59364d53371cdeaa84cdbbe4cd23` | 3883 | `18871e9ad26a038e507b859218ac83220f88a967456eeba40fc3019c398d7de9` | data root path -> `<DATA_ROOT>` x3 |
| `collectors/systemd/pishadow-v3-exchangeinfo.service` | committed | 342 | `696d40474853d11a30b5888de2c7d949b77aa650247cc4b2a2edbd4b5420d06f` | 332 | `1f3f44543e1f9d0ad3da577b536a9f97aeb40f51f102482853f8bd5144c3cdb8` | account name -> neutral description x1; V3 root path -> `<V3_REPO>` x2 |
| `collectors/vision_1d_download.py` | committed | 3013 | `5ca8fa7f36ecd9fa6a856aeeabcc37f9bc4fd9038ed81e8ae2bf5b6f90160c21` | 2985 | `cf226796561435781c441962ed9d6546c66a8fbba39a8c902d55a9425dc2f1be` | data root path -> `<DATA_ROOT>` x4 |
| `collectors/vision_5m_download.py` | committed | 2897 | `e0c632e916c94801957bb71941d82cc4f9e53fd5e3f54737cdd7e554a2f2e619` | 2876 | `2c45dbec4c8e21fdbc385287676a7bb3c16f17832fba36fb1fc839cca82cf3e6` | data root path -> `<DATA_ROOT>` x3 |
| `data_contract/build_classification.py` | committed | 2523 | `763c93aa4c06117682a5c6075ca615b2e053088af7d652d472faede3d61373c8` | 2504 | `bf10fe291b4e853921aafb79d63592abb569f87f8a7e76210c777b487bdf7f6f` | data root path -> `<DATA_ROOT>` x1; V3 root path -> `<V3_REPO>` x1 |
| `data_contract/build_symbol_month_contract.py` | committed | 6704 | `db315f13c9febf8f0322de9749ccb1c26f28bcde4c19d5df61a0cc6d6025dd06` | 6654 | `40407b1870c8f480ff5d0c118ecf05efb8aec6f09e1298de75efe3980466e456` | data root path -> `<DATA_ROOT>` x2; V3 root path -> `<V3_REPO>` x3 |
| `data_contract/loader.py` | committed | 7401 | `b5967ea092904dd1e2dfc5f79cf400be2a3682368d7cbe729f238fcf16eab509` | 7361 | `ecaeccbdf5d84a0cabf2ca1b5801fa523efd317b7287e7afe962db162e54f469` | data root path -> `<DATA_ROOT>` x4; V3 root path -> `<V3_REPO>` x1 |
| `data_contract/test_access_policy.py` | committed | 18372 | `74b822842513c4af03e9c5ee7c7a41148c6d38350f6a88a48df8bb88a7b96790` | 18360 | `bfbfdc32d1158abae248cdd737c0a4f732758b24b6fcf372318ee8cf9c67330f` | V3 root path -> `<V3_REPO>` x1 |
| `docs/V3_PHASE_1B_LEDGER.md` | untracked | 11244 | `fff1f1d786f5272a2f93e9cbb0986867e88358f9b58cda7f9a95443b4bbddf16` | 11262 | `7c1699d2d7269bd2481611d76e800dcbe3323b5cacf68b610df938a448736b36` | account name -> neutral description x1 |
| `docs/incidents/2026-12-08-holdout-metadata-read.md` | modified | 3786 | `1514ab8272637bce138838843027bd57886e89304917d2a4db3cf5a9cdfa2b2a` | 3779 | `84022df19c3012126c8f94335924f5533b68ddc6aacae21a986ef5875d29a095` | bridge name -> neutral description x1; data root path -> `<DATA_ROOT>` x1 |
| `protocols/EXEC_1_spec.md` | committed | 7121 | `82bbfd3ac114dc96dde797f2788b6c3f6dc8da17900b93c802495a7325b63c6b` | 7114 | `63a601e80ee7db8ebec32e40d1c6a8992a8a68d14faf4a6ca1d8ea72631ebd0a` | data root path -> `<DATA_ROOT>` x1 |
| `protocols/EXP_0001_protocol.md` | committed | 16317 | `71c80d9e0b793153c8c1e61b5fae554276fba1e7d832234fd35dae15ade84a7b` | 16310 | `345617c2109b508d19253064455003ca445766f7804aa00ed091e5c66013711c` | data root path -> `<DATA_ROOT>` x1 |
| `protocols/FUNDING_1_spec.md` | committed | 4562 | `dc069e717ee5cfce0e6cb53442ccd1b00069089501ff1665d5503a613c8012f7` | 4555 | `60ab0b7aa48dc7e9215d1a83bf3f0fe9d5fe52f262b4e6a2407a4edd987a21d8` | data root path -> `<DATA_ROOT>` x1 |
| `protocols/PREM_1_spec.md` | committed | 5968 | `5fcce09bff6b1a1e1b6c2d2fe9c2cc47f537d556f9f5c30c9a1033dfd84e591a` | 5961 | `4071e92783891ef4f4474d8502e3ae48b3f01407b81e113350e7322fdae0296f` | data root path -> `<DATA_ROOT>` x1 |
| `protocols/VOLPKG_1_spec.md` | committed | 6539 | `6134febb7497625a0a49ffe16c7dc86c25dc7c32fc4be472a9095cf65bdaf42b` | 6532 | `fb2efc7adfe00f6b452a5bc8be16a7335ea655fdd2339b15743a48fe2baec0f5` | data root path -> `<DATA_ROOT>` x1 |
| `protocols/a1_0_freeze_universe.py` | committed | 651 | `dba26c4cc41da22de4499ee5630d3cbb2275b67f265737bfee9c5a45bbb40bd6` | 644 | `66afb0414d571ac3583fc583a39f745b949d21bf4b3bb993b86827a46c008940` | data root path -> `<DATA_ROOT>` x1 |
| `protocols/a1_0_measure.py` | committed | 5665 | `24fb59c8c7f44d51d6d518cb5213a92efb9208875d7209e563052ab24acd8ef8` | 5646 | `009b49d9af04e6e62d1ac26c2cc24cb21620d39014a62249af42056920455f86` | data root path -> `<DATA_ROOT>` x1; V3 root path -> `<V3_REPO>` x1 |
| `protocols/a1_2_measure.py` | committed | 19745 | `8745383bdb9ac592f2ad63d2e524a3368a7574f03d97054308284604450875b4` | 19724 | `c4ada44cce4c12848172fd653a5c61c775dd355fdac0a26f0ea6f607c8c021bc` | data root path -> `<DATA_ROOT>` x3 |
| `protocols/a2_0_data_sufficiency.py` | committed | 3488 | `3497544c2bb06c7b5ad03017cb97ca955f1433faee1199069e83b951fec7b34e` | 3481 | `d67edf75c11f11e48e5f779e7c503abdc0d410856b63ea9953cbc5ee14761a0a` | data root path -> `<DATA_ROOT>` x1 |
| `protocols/a2_0_measure.py` | committed | 11074 | `03daf407ec59481a38a0f048ada184c8ef2f235fb46a5e18bcf91838ab9b5ace` | 11062 | `bc5635540e987aa8982a8afe074bf36aeab1ad3e4e41916d367b0f70f26db6cd` | data root path -> `<DATA_ROOT>` x1; other Lab work-dir path -> `<LAB_WORK_DIR>` x1 |
| `protocols/abs_h2_checks.py` | committed | 6387 | `810758b5a95e541c6f33948741d5f3efb92a653cb4ac6a2a936785566023abf6` | 6351 | `c2131f8b05bf9e85b65a64aaacf1295898a737089998513ed5b2c0883a1cede8` | V3 root path -> `<V3_REPO>` x3 |
| `protocols/abs_h2_decomp_report.py` | committed | 1086 | `8ec4f01db839088449830fae77e7365a09aacaabe57c227025404c1ceea1e4a0` | 1074 | `bcb014a338a3f18abdf35249f5e7086ecede4d3fdf3b638e27d82bd9241d408c` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/abs_h2_decomp_run.py` | committed | 6827 | `643846a8dc7a3d2cc9cbeeb5a238db16f03b4f2c15e795b2c06d2c632ad85e3d` | 6803 | `daf01fdddddfe952a4df5ace00006c1202c04499e96fbc1d42c4a2bfb988dd47` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/abs_h2_donor_pairs_count.py` | committed | 3136 | `e3c7bac555bf10bf103b760d3fde85bf68f5a368eb71150c42194f6133e066c5` | 3124 | `1f637f2388e78cceb11a393106fe755a4e663a1507100e1f7fa89c3861b8d381` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/abs_h2_donor_test.py` | committed | 863 | `d832390705b8fb1b50bb21d2bfae56349ba2e2930cd26211e2caa7d8892a14fd` | 851 | `b652f03dc2ced817567085ec4440095c41e33d995572b232ab76b446c4dad346` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/abs_h2_drift_check.py` | committed | 3798 | `994f2492a50ca7a4d1a0b0bdf0d4c4a2a75686423c636c9a9e1fb426231d2822` | 3774 | `895633bd309dee1b8086db2a496cc96b392d37276c633e6f645336d06afae94c` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/abs_h2_indep_check.py` | committed | 1522 | `e66634cfe4ad685d1e8f61a5ad7ec5772f09d6248e16e10da2d6ec40e5aaf46e` | 1498 | `a84861e69058fdc700001ad57d16152839ee78b83be5b41af0e4216c53423845` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/abs_h2_market.py` | committed | 1661 | `837bb98e65b5cd4de533cba20468103dfb891dc1e65c3ac44aa1e9c8e94e01e8` | 1637 | `4d843c34cfa90074b88648dcb46ce22e491bdc7741d5dd88359cb8d0c7c6170a` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/abs_h2_overlap_count.py` | committed | 5377 | `db06ac0f3b3938a4cafe16985495a30f3425b92f00c09424669fa00a99b811d9` | 5341 | `81db6109b95aa932c238d90b99cd9d604e72e86feae28cb2c2bf96c29aeeac00` | V3 root path -> `<V3_REPO>` x3 |
| `protocols/abs_h2_placebo_count.py` | committed | 6107 | `d386617b4972e21a24dceb2a5f66c75259215459ec3a084f353e2f9fc2659dbe` | 6071 | `751a800fee32518d4d25c22670b2d84867f0cf466d32bb7864bdb0cd04488355` | V3 root path -> `<V3_REPO>` x3 |
| `protocols/abs_h2_placebo_prox_count.py` | committed | 3807 | `e450e008b970bf6534efe75539bd70f62b561b3b640b8e877a21f412cb39c495` | 3795 | `23972af7924a3406df5fcc10e7a10964efa378133c074c81b5f67c4a80c93dd8` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/abs_h2_report.py` | committed | 4158 | `60792d262f6af78aed726d1762744482dea5c3ddb20130960d65944ca62a4e1c` | 4134 | `21c7348009a0fd281ec386fb86438a1a0d8eb0d3c785ccbfe697a583cf685d82` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/abs_h2_run.py` | committed | 6320 | `45427c6d7fafef50497c1853d41b0d9578020473a13bdbe0e3b4be955caa20b9` | 6296 | `ee78b62c590c4ae2c8caedcffd290990d9953d0800614a3965c03299aa19777a` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/clustering1_data.py` | committed | 1167 | `15b63e13b181ec760371bbf70b2b489714a755c8cf42daa68bec02a31d332eb7` | 1155 | `0caddab857446bfeac62ec5334be57d12dca5725087cc9555d07c97fc2fda653` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/exec1.py` | committed | 6770 | `655b53c3d9112b6644f399d30f5954cdef6281d9b0c843d03f5f8a9982951d15` | 6763 | `611a86ce0ffa51185f3a1a130d5b2c4deabd20c40d25a901fba4a9048bcf739e` | data root path -> `<DATA_ROOT>` x1 |
| `protocols/exec1_report.py` | committed | 4507 | `60a0416502157d6d4e8e9c92a9acdb7451d5dcaf7cedaf3111fd66a2d5827c92` | 4500 | `f2136258550e16fe7ab717d0737281952f9d47aff426712f18c420708d48575f` | data root path -> `<DATA_ROOT>` x1 |
| `protocols/exec2.py` | committed | 4870 | `2e35cf05f44f2f375ca69c1f2d32c0343e5d3ab13711c24522fc6166e3017363` | 4858 | `6ab79956c1196f567abdccc51bfc19e564bbb9e29f8e55412851ca6689df53cd` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/exp0001_common.py` | committed | 922 | `dfb2187b69d911b79e659354db387a35a1deaa115325a237ea62fb98c90a733e` | 915 | `1feeb3672508de58643fa0a50fc12c78c3dfb377665e077444d601deef9a7a3a` | data root path -> `<DATA_ROOT>` x1 |
| `protocols/exp0001_events.py` | committed | 4078 | `9dcccf5856954c6d0943b6387af4ea7532b069d34d7ef27998d3dc7aa55ba394` | 4066 | `57a23a98049c04dba446f80d8ecca8d8b43653b1f4ad163ec7e12a8092ed304c` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/exp0001_g_selection.py` | committed | 3044 | `b2e1d2fa194c78af320586807722ca62016a9adf40acece7f2d5e067261989b9` | 3020 | `f4fea82dc827c5a43adaa7f518a7e78ab9d267364e8d1afcacbf36f6c6d9b375` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/exp0001_independent_check.py` | committed | 1080 | `7c2dd50744e16d9cd7848b75623bf511a9a248493f19246ad033363a0438f120` | 1068 | `024957206e080a3ce8de8bbf5e2edf9e89aff3e8bdd7947f1f9b7bad94c86dc3` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/exp0001_power_table.py` | committed | 4958 | `4d23200ebc80d0a8595f11c0eecbca1e0f3f234c79c6495be1b13936c827c92c` | 4934 | `4f6423878245a372664b84e70bf2d1e42e5d28acc3beaf3bf01e5f5ec092046a` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/exp0001_primary.py` | committed | 3602 | `72df1725b974b88d40f13606b28aa8c8d32e05fd954dbece194d236ed8727814` | 3578 | `d6891daf3e66025833fcd1452f3ad9ee02a08d7a70e38154d66e87caa3f4f5e2` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/exp0002_a1_report.py` | committed | 3103 | `48602d95772a10ccc70d74c369cfaf5a1c3a453f105c8cec1efb73f314b1212a` | 3079 | `f319825cc5ac2f54b0cba92046c52ebd408eb59dc2c9ce0b2b1b10b7a392a25c` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/exp0002_a1_run.py` | committed | 7781 | `b9c92fce5add874fa3b2564759e7d0368e4b606d852209b53a0a53b4172567fa` | 7745 | `0f4b7f479801936533ba01eb4cf8661166c40c7e84b869f342f2fdd46d2ac17f` | V3 root path -> `<V3_REPO>` x3 |
| `protocols/exp0002_a3_report.py` | committed | 3103 | `9a6e026f205f5e059f620f4161640ab7396ee707a3e60954a85113f4d41d67e5` | 3079 | `979711a784967ecf52f2be957c348b6529da47decf9fdd214b2a1e6e53565e95` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/exp0002_a3_run.py` | committed | 8030 | `1d17ae5038fd6d98f84caa96bc8e82adb72003132b32705f13a63032ea0bec93` | 7994 | `1543aa394e7aff9effe863089901ebe71e06382502a7dd0b00c701419509ef00` | V3 root path -> `<V3_REPO>` x3 |
| `protocols/exp0002_events.py` | committed | 5025 | `82078617ee62f163a385ecd99f8c321a85b4c16a4a320d4b44ec191865e3c7fa` | 4989 | `9a9e2367aa425037bdf1abb579c25eb382cbc7609139ee32b9da99d837cbef25` | V3 root path -> `<V3_REPO>` x3 |
| `protocols/exp0002_independent_check.py` | committed | 2185 | `066873dbf184a47f9a83a09dc53e7f0ceed5e36207663b19c87486d138934d4f` | 2161 | `9b0ae05e6a2134b533724f3c56b6b929d5b63e57582b024d72f9f7775b04e46e` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/exp0002_power_table.py` | committed | 2057 | `061af31a5f9137b28eec79c58ca66c69bcb8695db61a188fa2e104ee4c30978c` | 2033 | `11cfd93d49d3e69bf4514f6ff044dd48d1ecac2254fb562268ab6605f13eca47` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/exp0002_primary.py` | committed | 2166 | `444661e1e0a1435add9540a87f702c635ec514f6cb1c2a8d3d113d9cfc0e4f6b` | 2142 | `98ca91375ff06d3b25de3ea788d885c9644034b84b967724660735c6b0840fa5` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/ext1.py` | committed | 3465 | `e74cb7d39e04dfbe5c8873489e46f36384e3296fff3177dd2acc145c1d1484d1` | 3441 | `cba5ae8dadfe2dcb07aa784613c912f818ae4659157038b9c2dfc6ca30f316de` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/ext2.py` | committed | 7222 | `3b79e184fd53ff16241296c2e8290441ef91ae7333a1aa47487cec847ce471b6` | 7198 | `8447daf39d99053087191c039a6cb4982d84f38f398db74699f3f7dc90abe9d1` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/ext3.py` | committed | 6809 | `a171a8441455926d7261e5426e155b2c36d2b9c2af1dd8806e096bbb41f37f37` | 6785 | `db8e86d9079a07387bf53761a5cabcdf4c049fed27a22d4d18be5ac031b9cfd3` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/funding2_report.py` | committed | 5434 | `4c67bcd569ba26da82799651e259a65b5baf46998f4c34facb7f6353fef98d0a` | 5422 | `f8fb26ee2310edd2a0bf3a65c849baf89786aa4c2fe83857162a47973c222af5` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/funding2_run.py` | committed | 2853 | `8bd81b9941aa75858109b481c52ae91f3aac19ad81614ef22d18be56c0c05a8d` | 2829 | `d7e50ab3a2886beac87bd22c79afaf2cc579c1378314d3b9e0dc291b510d2a82` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/funding3_report.py` | committed | 5461 | `86093b734db05d93a154b695b99268b9983ac96957dd5ece5962383f725bbba6` | 5449 | `e01ae2441c33ad7c2451c343590aaf23d8005041d6703ee03b278b36f5089a85` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/funding3_run.py` | committed | 2905 | `c53cb28f82f9b6e60cd596aab125ad80114d16cdf5a9fbb522f353b179782440` | 2881 | `2052acb7c9d7ac577f0bf3367ee07355a4f7a5e2414c703e27540233dcdcd411` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/funding_contract.py` | committed | 3498 | `ee2a09a3a687c147138be5209a2fb56494717238f44eb8c333449878aa31ca2c` | 3467 | `90f9a5e26e0fee3ae1a69603fdcc373ce23e0c85fe2a6be6b4f42c8dcaf4f9a8` | data root path -> `<DATA_ROOT>` x1; V3 root path -> `<V3_REPO>` x2 |
| `protocols/funding_cs1.py` | committed | 4744 | `b038a75c5cdd2f269fbba908e3aae8d15644b126e914d01da13c94100464bff1` | 4720 | `1b657140bdf43d97bf43d2d493f1f856b22e0002d05c13373c8dd39463abf128` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/funding_cs2.py` | committed | 4971 | `9af549b784fc272989aa84f2832b222833dee94706117160f5f71b166da0a53c` | 4947 | `96cabc2be49dab4a43ba5231d140db1279fa1b407fb1e3b70d518dd0a7ee612c` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/funding_extra_checks.py` | committed | 2239 | `5a7aca14ec36db3e013a22e42386d3ed4797b39e3bbd8963870c4008cd35fca3` | 2220 | `25b9e6f49c9a97a25c8193c53f714ddefb86d230ab268a32d2e712bb8e2523d3` | data root path -> `<DATA_ROOT>` x1; V3 root path -> `<V3_REPO>` x1 |
| `protocols/funding_gap.py` | committed | 3019 | `248e04aae36752fd0639fe9206db739796b5721e05cbf66b38f5b2d9da77c56b` | 2983 | `647e0c79c2c73d7675fdb716cf3976475bdd03e1c9073acda3d5cd32dcb01f83` | V3 root path -> `<V3_REPO>` x3 |
| `protocols/funding_lines.py` | committed | 6761 | `f944048b6292b3aaecfc8e95f7670124f7a34cfe4f027fabcc59bd19952201ad` | 6730 | `d61b15090da7bb77f43848c045774d2e12d525351cc43a72605bd44548242513` | data root path -> `<DATA_ROOT>` x1; V3 root path -> `<V3_REPO>` x2 |
| `protocols/funding_signal.py` | committed | 3536 | `d50fc373b2a9f28158cf2c7eab1b3ccf686f1772413b03fd74e6da872490993c` | 3512 | `b14d4caa76348f2a71209dad55c771e96af7e85ba56372340d0720bbabc82ec5` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/funding_vision_completeness.py` | committed | 2370 | `5123b8edea5c0ded5b9f018aeba406dd53e8a2c11c750da37e6787a59ee188a1` | 2322 | `bd844086a6e4018140a3c8721c8a66861ed5aa8374e8a153f718085841625cfe` | V3 root path -> `<V3_REPO>` x4 |
| `protocols/funding_vision_inventory.py` | committed | 2275 | `d94c8696a385475202107eb037b5ab26906e302e81660c20d0c175789dfd0ebd` | 2251 | `0353e72a90a60c00c3ef3f44699236c7bd12d6f5522fbabe4a1c0c6e0a972961` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/mde_table.py` | committed | 1917 | `2c6c3fa4914f25674f3cea4019698279cef3273e635ce4252bc7e2ac8ef0dc2f` | 1893 | `1abd8c7ec9bc302c39b377b273c9b15c5e9e5184501821e3fb7bc7632be41bf9` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/prem_check.py` | committed | 5618 | `6e49fe0ce06481f51e9b2ddba9276cc102d04d1eb8da5a969c953c4a290864ad` | 5582 | `0a70fe8615f449edb4f9feb9ab418819c408a61cfdd2b71de4bef209cc6db45e` | V3 root path -> `<V3_REPO>` x3 |
| `protocols/prem_contract.py` | committed | 2452 | `8a34a9a4364351699c3922295d77ec9c4f249838e44511e9eca96c0335c4a998` | 2421 | `664a418adc34577907713c6ef53865afc38e269dfa13820a35c1b26ff7871a12` | data root path -> `<DATA_ROOT>` x1; V3 root path -> `<V3_REPO>` x2 |
| `protocols/volpkg2_report.py` | committed | 3089 | `cd18a9f0c9d3699f83a1851ca1e59ec828d1c8a209a4b551cda1a466c2b05e23` | 3077 | `315bc423ba7a3f9bb0f71d9d795bd98819b444dd02bff5689b948d2cd59305bc` | V3 root path -> `<V3_REPO>` x1 |
| `protocols/volpkg2_run.py` | committed | 3976 | `d7ebefe0a98207c9a404754543f66f9c887769ce8179222d70f565fd759e8568` | 3952 | `750996d88d1d1ed8f2ade49796927a5bf5d07d6084c3e8b152ca0e4c4f005bc4` | V3 root path -> `<V3_REPO>` x2 |
| `protocols/volpkg_report.py` | committed | 7951 | `77656b529d215f4c7f456668b52f04c2474939c5a1f477fc216ff9842b00af73` | 7932 | `b680efa5dbbb435bc636c1d8995ec212bd52747e5f1516810618043cb9104dbf` | data root path -> `<DATA_ROOT>` x1; V3 root path -> `<V3_REPO>` x1 |
| `protocols/volpkg_run.py` | committed | 5283 | `738115ace93fe5f7a6c830f638b4de5be21d513e99327d710f0d514dfd4e10c2` | 5252 | `d4e6619bd7898da60a9188662919de6060deda90ca555dea9c151b21d3f2be68` | data root path -> `<DATA_ROOT>` x1; V3 root path -> `<V3_REPO>` x2 |
| `registry/register_hypothesis.py` | committed | 1280 | `0389418a7b0eb01908ea9e759fca8e8ddb7e13a0b563ff0cac7d18fbd1a5e9fa` | 1268 | `05a20272deac40957af04fe3ae15fddd9a33085650e9b53cb6686ca959052899` | V3 root path -> `<V3_REPO>` x1 |
| `registry/test_loader_guard.py` | committed | 3103 | `50689add7a0c3c638d4f41e5992b56978a4c9379859f176617730f6455737bfd` | 3079 | `eae981b9a9634bdd551e5212ab86e0b6885757d5f7d48504b8162d261a0995e9` | V3 root path -> `<V3_REPO>` x2 |

Totals: 88 files; 179 substitutions in 149 changed lines; 418,673 original bytes, 416,905 published bytes.

## Diff and security review

- All 88 files are new paths (status `A`). No existing GitHub file was modified or overwritten; no path collision except `PISHADOW_V3.md`, which was not written.
- The only differences from the Lab originals are the 149 changed lines listed by category above (179 substitutions); reverse substitution reproduces every original line.
- Residual scan of the published files and of the added lines of the staged diff: no home or data-root paths, bridge or account strings, IP addresses, credential words, key markers or tokens. The word `lab` remains only as a variable name in 4 scripts. Public Binance hostnames and an XML namespace URL remain; they are not private.
- The service unit contains the placeholder `<SERVICE_ACCOUNT>` and placeholder paths; no private value was introduced.
- Not reviewed by this task: whether the scripts' recorded SHA-256 values elsewhere in the repository should be mapped (see the table above) and whether the Owner's first name in 4 files is acceptable.
- This report itself was scanned for the same patterns before commit.

## Evidence

- Sanitization and verification scripts, the per-file JSON result and the archive of originals are in the cloud workspace, not in the repository; the table above contains all values needed to repeat the verification against Lab originals.
- Lab-side hashes are the values computed on Lab and re-verified from the retrieved copy.

## Discovered defects and observations

1. `protocols/a2_0_measure.py` reads an input CSV from another Lab work directory that is not part of the V3 repository (placeholder `<LAB_WORK_DIR>`); ownership and provenance of that input are UNKNOWN.
2. Absolute Lab paths are hard-coded in most scripts; only the registry and exchangeInfo paths have environment overrides (`PISHADOW_REGISTRY_DIR`, `EXCHANGE_INFO_DIR`). Making the rest configurable would change code and was out of scope.
3. `PISHADOW_V3.md` on Lab (98,176 bytes) and in GitHub (8,510 bytes) are different files at the same path; relationship NOT VERIFIED.
4. The Phase 1B ledger document is untracked on Lab and the incident record is modified there; the published copies are sanitized derivatives of those uncommitted worktree states, not of any Lab commit.

## Outstanding risks

- Published copies are sanitized derivatives; their hashes differ from the values recorded in transferred run records (`script_sha256`). Any hash-based reproducibility check must use the mapping in this report.
- The hypothesis registry file and the access log are not in GitHub; the two fixture-dependent ledger tests and the two path-dependent test files cannot run from GitHub alone.
- Market data (Parquet/NPZ) and caches are not in GitHub; the pipeline cannot be re-run from GitHub alone.
- The three temporary items from V3-FOUNDATION-002 still exist on Lab and the Owner's download folder holds the transfer archive; cleanup is an Owner decision.
- Owner's first name appears in some published files (see above).

## Inspectability of the paths named in the task

- **Loader path:** inspectable from GitHub (`data_contract/loader.py`, its builders and the access-policy test). Loader import was exercised on a copy with an overridden registry directory; behaviour tests NOT RUN.
- **Collector path:** inspectable (`collectors/exchange_info_snapshot.py`, service unit, timer, README, Vision downloaders). Not executed.
- **Ledger path:** inspectable (`docs/V3_PHASE_1B_LEDGER.md`, `registry/register_hypothesis.py`, `registry/test_loader_guard.py`) but the ledger's frozen fixture and access log are intentionally absent, so it cannot be verified end to end from GitHub.

## Recommended next step

Independent review by ChatGPT of the mapping table and diff. Owner or reviewer decisions needed: (1) how to treat `PISHADOW_V3.md` (relationship of the two files); (2) whether any public form of the hypothesis registry file or the logs is wanted; (3) whether to provide a configuration mechanism for the placeholders (a new task); (4) cleanup of the temporary items. No implementation is started.
