# V3-FOUNDATION-002 — Completion report

**Task ID:** V3-FOUNDATION-002
**Execution status:** PARTIAL (the byte-exact transfer of every eligible file is complete and verified; the task's required items that carry private paths or account names were excluded under the public-repository rules, so the complete V3 transfer was not achieved; see Interpretation notes 3 and Discovered defects)
**Date:** 2026-12-19

## Interpretation notes

1. **Starting HEAD.** The task names expected starting HEAD `d63ac69d15edcd3c15ad1a581418bab35fe374f8`. That object does not exist in the repository. The actual branch tip when work started was `a5eff39fc04894d5dd75057ac9808782132e0cb7` ("assign complete V3 source transfer"), on top of `main` at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`. I worked from `a5eff39`. The branch tip was re-read from the remote immediately before committing and was still `a5eff39`.
2. **Wrong repository, first attempt.** The first attempt used a different repository and made no change there. All work was done in this repository on `development/v3-build`; no other branch was created and `main` was not touched.
3. **Conflict inside the task, conservative reading taken.** The task requires transferring the exchangeInfo collector code and its service/timer definitions, the Phase 1B documentation and the incident record, and also forbids committing account names, hostnames or "private absolute paths", and forbids rewriting source ("do not silently redact or rewrite"). Several of those required files contain a Lab home-directory path, the data-volume path, or the Lab account name. I applied the task's own exclusion rule literally: a file containing any such value is excluded whole, unmodified, and listed below; I did not sanitize any file. This is why the required collector script, its service unit, the Phase 1B ledger document and the incident record are not in the repository. This is a policy conflict (CLAUDE.md §7: real state contradicts the task's assumptions); the decision belongs to ChatGPT and the Owner.
4. **What counts as private.** (a) a home-directory path of the Lab account, (b) the absolute mount path of the research data volume, treated as a private absolute path because FOUNDATION-001 also kept it out of public text, (c) the Lab account name used as an account/user value. Automatic keyword hits on the host/user name were noisy because the account name is also a common word; the two clustering scripts matched only because they use `lab` as a variable name, were read, and are transferred. No IPv4 address, e-mail address, private-key marker, token prefix or credential assignment was found in any Lab file (searched by pattern over all text files).
5. **Raw/derived data.** All Parquet, NPZ and NPY result files were excluded as binary row-level or array data (two of the Parquet files exceed 100 MB, the largest being about 119 MB). CSV/TXT/LOG/RUNINFO result files and the small `.sha256` companion files were kept because I read the headers or content of every CSV class and found only per-symbol/per-month aggregates, contract/manifest rows, timestamps and counters, not price or volume rows; I did not read every row of every large CSV (NOT VERIFIED at row level).
6. **How the bytes reached GitHub.** The Lab bridge returns text only and cannot carry 15 MB; the cloud workspace cannot reach Lab. With the Owner's help, an archive and a SHA-256 list were produced on Lab (read-only `tar`/`sha256sum` over a list of paths) and moved through the Owner's device folder. The Owner ran the two commands inside a shell on Lab itself, so the two output files were created in the Lab account's home directory (outside the V3 worktree), then copied from there to the device. See "Changes to Lab".
7. **Identical-path conflict.** One path collides with an existing file: `.gitignore` (Lab: 19 bytes, `__pycache__/` and `*.pyc`; repository: a longer file that already contains both of those patterns plus secret and environment patterns). Bytes differ, the repository file is a semantic superset. I kept the existing file and did not transfer the Lab file; Lab SHA-256 `862263fa1f46c20f0d1e4dac5ffcc75abd55c08211b2c3864c5f8764b9d87793`. Lab `PISHADOW_V3.md` (a different, 98 KB file at the same path as the repository's governance document) was excluded for a path hit, so no second version was needed.

## Changes made

Added 170 files from the Lab V3 worktree, byte-exact, at the same relative paths: `audits/` (21), `collectors/` (2), `data_contract/` (11), `docs/` (4), `protocols/` (132). They include the V3 data-contract code (`access_policy.py`, `registry_contract.py`), the uncommitted Phase 1B ledger code and tests (`ledger_v3.py`, `ledger_store.py`, `strict_json.py`, `measure_ledger_v3.py`, `test_ledger_v3.py`), V3 protocol and spec documents, audit scripts without path references, and derived CSV/TXT/LOG result artifacts. This report was added in a second commit. No existing file was modified. Nothing under `history/` was touched (the tree object for `history/` is `e96557009ce06a28a102926cabd9e0405cfc38b8` before and after; 403 baseline files unchanged). No new persistence mechanism, manifest file, or state-document change was made (CURRENT_STATE.md, NEXT_ACTIONS.md and DECISION_LOG.md are not updated by this task; see Recommended next step).

## Changed file paths

170 files added in the work commit (all `A`); the full list with hashes is the manifest below. This report is a separate `A` in the following commit: `handoffs/claude_to_chatgpt/V3-FOUNDATION-002-REPORT.md`.

## Commit SHA

Work commit: `a06341868b1022319c19353d189c6592d62bba48`. This report is committed afterwards and does not contain its own commit's SHA (CLAUDE.md §4).

## Counts

| Item | Count |
|---|---:|
| Files inspected on Lab (all files in the V3 worktree, `.git` excluded) | 320 |
| Eligible under the applied rules | 171 |
| Transferred (new, byte-exact) | 170 |
| Already identical on GitHub | 0 |
| Eligible but not transferred (path exists with different bytes: `.gitignore`) | 1 |
| Excluded | 149 |

Excluded breakdown: 26 Python bytecode caches; 26 binary data files (13 Parquet, 7 NPZ, 6 NPY); 2 review archive packages; 95 text files with prohibited path or account content (56 home path only, 12 home path and data-volume path, 24 data-volume path only, 3 account name, with or without a data-volume path).

## Lab source status summary

Lab V3 repository: branch `main`, last commit `d0f4d15` (Phase 1A.1); no remote configured on the Lab repository; 274 tracked files. Status of the 320 files at inspection: 273 committed and unmodified, 1 modified (incident record, 17 added lines, excluded), 20 untracked, 26 ignored (all bytecode caches). Of the 20 untracked files: 9 were transferred (the 5 Phase 1B code and test files and 4 small result files) and 11 were excluded (8 Parquet or NPZ data files, 2 review archive packages, and the Phase 1B ledger document `docs/V3_PHASE_1B_LEDGER.md` for an account-name hit). The Lab Git status was identical (1 modified, 20 untracked, HEAD `d0f4d15`) when re-read after the transfer.

## Tests and their actual results

| Check | Method | Result |
|---|---|---|
| Archive safety | listed entries before extracting into a new empty directory | 171 regular files, 0 absolute or parent-relative paths, 0 links or special entries |
| Source hash check | `sha256sum -c` of the archive contents against the Lab-computed list | 171 of 171 OK |
| Hash check in the repository tree | `sha256sum -c` over the 170 copied files | 170 of 170 OK |
| Public-repository scan of transferred files | patterns: home and data-volume paths, IPv4, e-mail, private-key marker, token prefixes, tool/host names | 0 matches in all 170 files |
| Credential-word scan | `password`, `secret`, `api key`, `token` over the staged files | hits only for "period token" (a protocol term) in `registry_contract.py` and `V3_PHASE_1A_ACCESS_POLICY.md`; no credentials |
| Staged-diff scan | same patterns over added lines of `git diff --cached` | 15 matches, all the text `@pytest.mark.parametrize` in `test_ledger_v3.py` (false positives); 0 real hits |
| V2 import check | grep for V2 platform path, V2 database name, PostgreSQL driver, feature-store path | 1 file: `docs/V3_BACKBONE_SPEC_DRAFT.md` mentions V2 unit names in a table; no V2 code, data or imports transferred |
| Baseline unchanged | `git diff --name-only a5eff39 HEAD -- history`; tree hash of `history/` before and after | 0 files; identical tree hash `e96557009ce06a28a102926cabd9e0405cfc38b8`; 403 baseline files |
| Exclusion list verified on Lab | read-only `find`/`comm` on Lab | 320 files total, 149 excluded, path-list hash matches this report's table |
| Ledger tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider data_contract/test_ledger_v3.py` in a temporary copy of `data_contract/` in the cloud workspace (Python 3.13.18, pytest 9.1.1; not on Lab, no Lab data) | 158 passed, 2 failed. Both failures (`test_store_legacy_prefix_is_frozen_genesis`, `test_historical_files_untouched`) are `FileNotFoundError` for `registry/hypotheses.jsonl`, which is excluded (home path in content). The result is NOT a statement that those two tests would pass or fail with the fixture; Lab ran Python 3.14.4, so the result is for a different interpreter version |
| Other tests | `test_access_policy.py`, `registry/test_loader_guard.py`, `measure_ledger_v3.py` | NOT RUN (the first two are excluded; the third was not executed) |
| Raw-data check | read the header and first rows of each CSV class | aggregates, contract/manifest rows and timestamps; no price/volume rows seen; full-row review NOT VERIFIED |

## Evidence

- Branch tip before work: `a5eff39fc04894d5dd75057ac9808782132e0cb7`; `main` unchanged at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7` (read with `git ls-remote` at start and before commit).
- Work commit: `a06341868b1022319c19353d189c6592d62bba48`.
- Full manifest and exclusion table below.
- Large derived files excluded as binary keep their lineage through the small `.sha256` and `.runinfo` companions that were transferred; for example `protocols/results/EXEC1_placements_20261208.parquet.sha256` and `EXEC2_shortfall_20261208.parquet.sha256`.

## Changes to Lab

The task restricts any mutation of the Lab worktree and Lab state. The Lab V3 worktree was not changed (status identical before and after). Outside the worktree, the following were created and are NOT YET REMOVED at the time of writing:

1. a temporary path list in the Lab temporary directory, created by me to determine eligibility;
2. two output files (archive and hash list) in the Lab account's home directory, created by the Owner's commands.

Several other temporary files created during inspection were deleted in the same command that created them. Removal of the two remaining items was requested from the Owner; this report does not claim it as done. Lab `main`, Production, V2 and all services, schedules and databases were not changed or restarted; V2 content was not read (only top-level directory names of the home directory and the data volume were listed to locate the V3 worktree). No sudo was used. Read-only commands on Lab: `date`, `ls`, `find`, `stat`, `file`, `grep`, `sha256sum`, `tar -c` to stdout, `systemctl list-unit-files`, `cmp`, `git status/log/branch/ls-files`, `hostname`, `id`, `du`, `wc`, `sed`, `sort`, `comm`, `ls` of top-level directories.



## Transferred-file manifest (170 files)

Disposition of every row: TRANSFERRED (new path, byte-exact). SHA-256 values are the Lab-side values; they were re-verified against the working tree of this branch (`sha256sum -c`, 170 of 170 OK). Source status is the Lab Git status at inspection (committed = tracked and unmodified; untracked = not in the Lab repository).

| Path | Source status | Bytes | SHA-256 |
|---|---|---:|---|
| `audits/a1_2_exec_historical_exploratory_result_20261126.txt` | committed | 6162 | `90c8501124ca5a75530d61eb0efe329c96e2e9d7ebc635bd0a1c38f7f6ac4e17` |
| `audits/a1_2_exec_reconcile_selection_exploratory_result_20261126.txt` | committed | 4654 | `61f185bed747d37251f5e041b05f9aaf87ccbf41b1815221109a58e390394469` |
| `audits/atr_tick_by_month_summary_20261205.txt` | committed | 5717 | `8a83e2b507259693d1e021959817906ab6847c94398e12a3101ad1609432bf9e` |
| `audits/atr_tick_by_symbol_month_20261205.csv` | committed | 454134 | `49f6309c17a7bcaa14a47695f8bded80aa6d0676f001d0bb072cc73b65c8bc63` |
| `audits/quote_data_audit_result_20261125.txt` | committed | 1741 | `87d182cba450a602b045e49ba1fb8aec42d91a9480455191ccc433a3de1c0a4c` |
| `audits/rs_bottom_robustness_exploratory_result_20261125.txt` | committed | 4093 | `9ff7b1c054e454d62a34e36a95c49afa098cd3077244ed3e39aefdb04c7f96e4` |
| `audits/rs_bottom_tier_net_exploratory_result_20261125.txt` | committed | 1257 | `15cd18a4037d7ecd624110d2f6305c903996fb9fc78d77d8145fec342c91c4fa` |
| `audits/tick_heuristic_check_result_20261205.txt` | committed | 2503 | `4ab82a7301e40bd53cf37ae5c4bb58b973fa3865638de88d9a9b116321b18af6` |
| `audits/trade_count_profile_jan_jul_by_symbol_month_20261206.csv` | committed | 299645 | `c249f85cf21c3c298c4d738147e6d05e85558bb1e446123562bfd82e3c999565` |
| `audits/trading_end_classification_20261206.csv` | committed | 63381 | `ce96fd0fc9d8b5e7c1ffe58dfbc04e3f6c5281ade5f675c9f739f92c3d4ec249` |
| `audits/universe_by_symbol_20261206.csv` | committed | 63602 | `f3dee73d5967cf2c135c22394bebae69d521bbb15c1a4d390222578a438e9d33` |
| `audits/universe_checks_result_20261206.txt` | committed | 1311 | `1a8048f819fc840880c355a2a491ba4d378d8e5f1b2fc19d47084d5ee7e8a585` |
| `audits/universe_coverage_by_symbol_20261205.csv` | committed | 22655 | `e652e9a8a0d614f510b489411d3292024ae601f3f427486b32d3d4d94aac177f` |
| `audits/universe_coverage_report_result_20261205.txt` | committed | 1804 | `9d805e34152283baf15683eee0378dbda07f1ae7c1b5df10cd5d7a43a138bf52` |
| `audits/vision_rest_arbiter_20261205.csv` | committed | 24646 | `9b8a43020d67e435005b5a8699fe18d763d7f3b970709aa1227dfceedcf6a802` |
| `audits/vision_rest_arbiter_20261205_summary.txt` | committed | 581 | `e6d9f218c3de37bc796374bf2eca9cf1dad1c3f35bacf4e66f84771e09b7df1a` |
| `audits/vision_rest_err.txt` | committed | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `audits/vision_vs_raw_20261205_by_symbol_month_class.csv` | committed | 170980 | `cee76a4e09e114e2b48aca2d01a8977f8d8dafa6950ed59bfe62cda794f4c1c5` |
| `audits/vision_vs_raw_20261205_discrepant_sample.csv` | committed | 565574 | `257bf06140353c294dbaad50f4ad871ac541f7f7b60f4b57480d835d936ba3f5` |
| `audits/vision_vs_raw_20261205_summary.txt` | committed | 1316 | `0fba07d18e7b3f25a6a604c16839a4a6e76d8ef613c11a4cae76619f296138fe` |
| `audits/vision_vs_raw_err.txt` | committed | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `collectors/systemd/pishadow-v3-exchangeinfo.timer` | committed | 223 | `44b369c74642b6b0e2dd13267910d7ad9846141e1c8b42df716a36cab6982ec5` |
| `collectors/vision_inventory.py` | committed | 2443 | `1ff1db348c703b6f3b0165c0c8fa2694ab3f2b539134f1f1320621845955ec85` |
| `data_contract/access_policy.py` | committed | 7594 | `9172e0987af16ed6cfe0cc8ef5528e347393ffb97b615673fba6a69f9679ace4` |
| `data_contract/ledger_store.py` | untracked | 20551 | `07a8ee208f41a2fcca49d26017e64790d9ef8f6101bd0751b62d57b75a5c6f8c` |
| `data_contract/ledger_v3.py` | untracked | 21095 | `2de491f334747e2f6426a4ac406b1491767e351b7953709e7989e02b7abe2829` |
| `data_contract/measure_ledger_v3.py` | untracked | 5600 | `fda480a2aa433af14651f4d9202fc5545b627e1472d28a3eea4ec33d82dcc2ab` |
| `data_contract/registry_contract.py` | committed | 12141 | `cfab8c380ef113de2222e56d800b4d027910f95547def24b38a59b6a87c9991a` |
| `data_contract/strict_json.py` | untracked | 3284 | `7196e351db4c7a2ac17ba99263bf359ac58ceacd6f772b4ba6d114f8e3a2c76a` |
| `data_contract/symbol_classification_20261206.csv` | committed | 123218 | `40c6944c9b2147ac79eec34913e092d936979da1ba38c2f12f98988b2722b048` |
| `data_contract/test_ledger_v3.py` | untracked | 72420 | `4894481d5db936dd0ce46d8fd58c0d233eb8905d06df4080dad1028ef4437bda` |
| `data_contract/vision_symbol_month_contract_20261205.csv` | committed | 2094184 | `66874e2689a2cc627110126def03abd51a43d20fd8ecff94a0e41cdd22589893` |
| `data_contract/vision_symbol_month_contract_summary_20261205.txt` | committed | 1086 | `6581135029b88ce41bbf47eb38eac5f24920c0d757faa1a60c2720350d51cd7f` |
| `data_contract/vision_symbol_month_contract_v1_1_20261206.csv` | committed | 2440519 | `4b0f8c54be97b02ba4cae5f72c73e3220ad6139270813143da038ebed9c25667` |
| `docs/ARCHITECTURE_V3_DRAFT.md` | committed | 12937 | `d34987255d0664f9bb242a7403ba1e09158746de131a9781baa8b4ee8cd43097` |
| `docs/V3_BACKBONE_DRAFT.md` | committed | 13660 | `0109e547f8b1bb4508b1c82b7f10004a5aaeb8081ea7f687476287004cce5153` |
| `docs/V3_BACKBONE_SPEC_DRAFT.md` | committed | 16003 | `d0b9e443402c5064d5b583055a5f9e6d084acd1bbc8d01eaf382bb7b64fc4d6e` |
| `docs/V3_PHASE_1A_ACCESS_POLICY.md` | committed | 5183 | `e93497cf62273a0415dfadefc94423f4d7649f531fc5bb319c0573fd9fd476c9` |
| `protocols/A1_0_protocol.md` | committed | 13024 | `b2e5ec8ad045ae24783f0f991ec272d330ef28fa7f65be8c3bac58a9dd11fec6` |
| `protocols/A1_0_universe.txt` | committed | 3678 | `a0c10a8d5487a40f2d3e59918295ab348d163f0f9751c4b52263fe1501a829f3` |
| `protocols/A1_2_protocol.md` | committed | 11569 | `8007431ba8d130e5b22a507591569f2c64f55a4e5fe8740453665a9056c6e919` |
| `protocols/A1_2_thresholds.csv` | committed | 13175 | `a5c953a7e7d2b82ab46170400f436ee274d7ad1963f20e8e1ff39cb5834a572c` |
| `protocols/A2_0_protocol.md` | committed | 9766 | `b20c64c7ab40d92d0fed36735cb03267fcd332b511e8826a0748781dbcd82f8e` |
| `protocols/ABS_H2_amendment_a1.md` | committed | 2959 | `25d341ced2f0764a537b68d89fc6fa3fd066666de7956d9bb817a2b0fc9cdd8d` |
| `protocols/ABS_H2_protocol.md` | committed | 13184 | `45063f5cd6e8fd97aa8b72206592a3378429d5dd35f275b939b3451a7988e19d` |
| `protocols/CLUSTERING_1_spec.md` | committed | 7969 | `511d491e00f7a3be3dc0f325cb0e64aa42d94c47bc11eed113626b8f78a8abb6` |
| `protocols/EXEC_2_spec.md` | committed | 5984 | `5a04e49e55846199a6d1b1fa27a611a1ffc45c1ef84bed18d646c6d7ca155f58` |
| `protocols/EXP_0002_H1_amendment_a1.md` | committed | 5010 | `5a85246768d112f7ec906f1f75dd8d1c49070cd8b7c2a56c49cccb310977d6d8` |
| `protocols/EXP_0002_H1_amendment_a2.md` | committed | 2556 | `589f076444ba4b4d43ee39c07db155c7f958bed4780a911e6b911b0a67159e12` |
| `protocols/EXP_0002_H1_amendment_a3.md` | committed | 3550 | `c815900b04dd401dbbf94d7838e174840feadd4abb2ede93b06dbcbe485ba5fb` |
| `protocols/EXP_0002_H1_protocol.md` | committed | 9089 | `02a9fa65f3db45befe93a6068e7c0633edd17b0cef31f954bc3c2cbcaf3d1e2d` |
| `protocols/EXP_0002_H1_protocol_v1_1.md` | committed | 6065 | `57e93bcdf7a21110c76be359646d5b050da5c3837880e0109a32540a1f694fa3` |
| `protocols/EXT_1_spec.md` | committed | 3994 | `47ec8154ecd620c798d3bc288ff0b7ae25e1ff0736704c83449ce8edd0a4a719` |
| `protocols/EXT_2_spec.md` | committed | 7278 | `03c9b5979f5d60e237d097047441d1e304aa321c71a48b0322920f6bcf39b76f` |
| `protocols/EXT_3_spec.md` | committed | 4740 | `2105519285d08962cd6cfaef93e5bb1d980581de79bae34e7ce6cf7236f49c1a` |
| `protocols/FUNDING_2_spec.md` | committed | 4325 | `157da866a0f86a983bade9564f393869673437c99e589a0e9613bc007e95c04a` |
| `protocols/FUNDING_3_spec.md` | committed | 4532 | `8592bb95821cd49e0718831616c6547ad8a5bf9587da51cbe38befc67a4a36de` |
| `protocols/FUNDING_CS_1_spec.md` | committed | 4144 | `c1f12abd3f68fdb5d0a48defa0b94c35491c1b73ab0787162879771299385693` |
| `protocols/FUNDING_CS_2_spec.md` | committed | 2855 | `a6da81a99119384ed0098f10d6c9ff3b10981eda3ded242e42edcf2a386cb686` |
| `protocols/FUNDING_GAP_spec.md` | committed | 1432 | `0680a96bbd95560b4b3bc10c21f6d0f943460323e5e62daa92415b5f903807a6` |
| `protocols/FUNDING_SIGNAL_spec.md` | committed | 2037 | `69a64ecc737c696b5e7e2b32ae0c166255d04314459d18d2259b3838fcc39440` |
| `protocols/VOLPKG_2_spec.md` | committed | 3694 | `3a3c6741723138ee7b440dee6dd698599bcc148fa08dacdf2473c610d7ad57a4` |
| `protocols/a1_0_boundaries.py` | committed | 2411 | `aea2a0c47d38f5471594448cee55dff1fc04cdc91ca7a09f6bc02e6c399c0751` |
| `protocols/a1_0_boundaries_output.txt` | committed | 240 | `7c32a3b1c2d8ab336f2ee82ca9e5dc4e0e42e142f18e9f7f827e0e2fe3f015c9` |
| `protocols/a1_2_loader_equivalence.py` | committed | 1570 | `a40484b79c835f48b1168a22a1cad45e4486abd503bb056ce3aa1057b2a3ce5e` |
| `protocols/abs_h2_donor.py` | committed | 685 | `14882712ad99e08842bc4362c810e5d440e4d692605f3ad26ec6d5a38d974f27` |
| `protocols/clustering1.py` | committed | 5962 | `9f522d5b3b64b6cc99173361062a4316c7f4f0afa45fb99eca7e66a532271608` |
| `protocols/clustering1_diag.py` | committed | 1307 | `9c57a58eea6962c225c82cca284832fddbd9aacf98388f7671f6213a63da6e2b` |
| `protocols/clustering1_diag2.py` | committed | 801 | `7626e09ad3bb234369bbc3ea43af8dbde2652ca9edd8793bd064d39d53728665` |
| `protocols/clustering1_spearman_fix.py` | committed | 6100 | `666b93751f6dc92d608c790dcfcf748ed583c3e7f8e0aec449f76d2f3e04a8f1` |
| `protocols/exec1_supp.py` | committed | 2429 | `3cb0f635286daf46c06493a0e1a9e2851e0cba211adf74309414820dca086a90` |
| `protocols/overlap1.py` | committed | 1926 | `11f077da0b2b4d3a4f724b988cf96fb99e822336efe0a38e278d915f006b03f4` |
| `protocols/results/A1_0_screening_result_20261125.txt` | committed | 1636 | `14ff5708f35c22473a21e60aacc69799b521e0f1fc2835904766456649c61ff2` |
| `protocols/results/A1_2_demo_historical_20261125.txt` | committed | 2654 | `ab44004197557434e17a16d47d8832e943574556139ba5f39a15db97fa627add` |
| `protocols/results/A2_0_data_sufficiency_20261125.txt` | committed | 1225 | `49fde3633ff5cdcfaa40be8d192d178ca12b962d629cf5e75113e10ecb733fa5` |
| `protocols/results/A2_0_train_result_20261125.txt` | committed | 2340 | `bc15214d97102b9235bdbbd42725bf898cf109c33f810fd9085df3bb59b4ad2a` |
| `protocols/results/ABS_H2_checks_20261206.txt` | committed | 2509 | `2c9243fbc72f74251f2428ab82b1f96772a50590ad79c3cb5ab9c48bab0074c5` |
| `protocols/results/ABS_H2_checks_code_20261206.txt` | committed | 1155 | `f9fb4bc90d6dde3e528bc3970338e0673991b0a533a704e49d514db42087bb54` |
| `protocols/results/ABS_H2_checks_code_a1_20261206.txt` | committed | 2006 | `930bb01a12f22abd6d78afe701c75b2a7fe9aa8121b185c5af2de40a3d814914` |
| `protocols/results/ABS_H2_decomp_20261206.txt` | committed | 2438 | `d7e69d23729658f9f38bd759965f208a8a25da5ebd05d9496d4b692ed5e21e64` |
| `protocols/results/ABS_H2_donor_pairs_count_20261206.txt` | committed | 1452 | `1baccc070c7bcadcb26cef25d88a1a6e5ec08f0e4a259792cee59855d288993c` |
| `protocols/results/ABS_H2_drift_check_20261207.txt` | committed | 1716 | `f62d8250510b6a9e7af7afb138cef8ba47e82722cbf5d854d5b2159bbbb99e4c` |
| `protocols/results/ABS_H2_indep.log` | committed | 85 | `c46d44872cdead9792545bf3db66d73a0609a6e6b4abc68f40e6d83d16e35d46` |
| `protocols/results/ABS_H2_indep_check_20261206.txt` | committed | 44 | `50e581e627d2adbaedf13872c20b6e032f5bd4b5730f1f9e3a0142103e1d2ae5` |
| `protocols/results/ABS_H2_overlap_count_20261206.txt` | committed | 934 | `03f6a4c4a85e711a565e69b5c696474e424997e06e93859aa72a152a66f127cc` |
| `protocols/results/ABS_H2_placebo_count_20261206.txt` | committed | 1710 | `f16b3785d971859a4abc1a21050092b2f1b2b82e173ff6ca4ab436a7d425c8ae` |
| `protocols/results/ABS_H2_placebo_prox_count_20261206.txt` | committed | 2015 | `d10c0cad83e63165b7e77754cd7353446412f9c6cedd6194cc037ccb240fd240` |
| `protocols/results/ABS_H2_primary_20261206.txt` | committed | 2966 | `7f2851bbfd58d323535afcaac7e027fe3fc8b4564921446080db42970cdfe85b` |
| `protocols/results/ABS_H2_primary_variants.csv` | committed | 703 | `892e976fcf8ae691e7a2a8aeebbba42fc010addd33dc8d565fac00422a918ac4` |
| `protocols/results/ABS_H2_run.runinfo` | committed | 146 | `03441c77d6fb5048bc57d85b873db21747b93b5c8394ab47215bfc0e6bcecf42` |
| `protocols/results/ABS_H2_run_decomp.runinfo` | committed | 145 | `2c71458e36ed6b90fe12c0274e9a3b512d270a6fa9bb6720eb086989f9e3b370` |
| `protocols/results/CLUSTERING1_data_20261208.log` | committed | 239 | `e621ac214998b4f6eb3acce4485a225e7ec7297e7aec834d0d4214389b55928b` |
| `protocols/results/CLUSTERING1_diag_20261208.txt` | committed | 1662 | `f1dc04feb4c84b8246e9974f402090abf5c7207ad6093d12fffcac2cfe933d3b` |
| `protocols/results/CLUSTERING1_final_20261208.txt` | committed | 1372 | `eed5abd78af684a965db5345eec6cc5412420cb1fcea92642a82977f50100aab` |
| `protocols/results/CLUSTERING1_report_20261208.txt` | untracked | 1800 | `9d344068020840db4c5f10959b583cfa9fd2c96cf8fc06a87dd19d4ab2ec2b66` |
| `protocols/results/CLUSTERING1_report_run1_20261208.txt` | committed | 1800 | `9d344068020840db4c5f10959b583cfa9fd2c96cf8fc06a87dd19d4ab2ec2b66` |
| `protocols/results/CLUSTERING1_report_spearman_fix_20261208.txt` | committed | 1237 | `b1b9f414a27942d140cb857df0e6ddb1044fd34b59a860ca3d9f21d4c8916d3f` |
| `protocols/results/EXEC1_placements_20261208.parquet.sha256` | committed | 118 | `101b3236a5ca6f6ca4cba517f5890e0c32568beff62e2a96d2937f814eb4439f` |
| `protocols/results/EXEC1_report_20261208.txt` | committed | 10661 | `a45165c51c48d6c534ffd0a733ba3248453cb65c27e7d385b082da3b2fb2a200` |
| `protocols/results/EXEC1_supp_20261208.txt` | committed | 1599 | `c23c5a471ccb06b9dfc57616667e39d3ca7a163d35f2bb56d7198ef66378d9c1` |
| `protocols/results/EXEC2_D2_symbols_20261208.txt` | committed | 313 | `8daf64162ccf7cfa9aba4f9e0f089b9fa734cb6aad483e6b19ad1e96cd6e383a` |
| `protocols/results/EXEC2_report_20261208.txt` | committed | 13876 | `f13f536990bc4a083ca1314beea4de777e4b61ce8a63545a28b9e1c39b6860a0` |
| `protocols/results/EXEC2_shortfall_20261208.parquet.sha256` | committed | 117 | `b9c38a0582f35fccee565da29b60728fb824caadca29b1d1098ede722a5e6e68` |
| `protocols/results/EXP_0001_G_selection_result.txt` | committed | 545 | `2fa98fcdb1b086ac94d152a46871f4088e3cb3162b959623eebe6c278df5acdc` |
| `protocols/results/EXP_0001_events_discovery.parquet.runinfo` | committed | 87 | `c1091ee481ae925f748ef31a1be3ed156f58087175680132af08b23214e8339a` |
| `protocols/results/EXP_0001_gate_by_symbol_day.csv` | committed | 5813281 | `cb065cdbcb6b7a86fba52aece03030850b4b0e1b87610c42ca0d8296e90f7e28` |
| `protocols/results/EXP_0001_power_table_20261205.csv` | committed | 654446 | `36c8fb03c67bb0cff67187acf94c658a5f6a0cebe52caaef2de9339c88590cc2` |
| `protocols/results/EXP_0001_power_table_summary_20261205.txt` | committed | 1534 | `3681a2953d5ce92b7d983e36e83bee1d20e362cf147722ea6ef37c77800713e0` |
| `protocols/results/EXP_0001_real_by_symbol.csv` | committed | 358752 | `a63b726a8fbab8d8b40190a6b2fc4dcb0208024f7ef6b5384875fb4141456659` |
| `protocols/results/EXP_0001_real_profiles.csv` | committed | 4428 | `ffd0387450052018de1538e34c3a439e4b36c3a5a792510bd177e0458b89fdc5` |
| `protocols/results/EXP_0001_real_variants.csv` | committed | 901 | `6fc688a244e6d8a5e5827856dbadcf5b36c6b3040600dd0c6f64a6f226457a2e` |
| `protocols/results/EXP_0001_result_20261205.md` | committed | 3048 | `fa428ca15e3225077f6ac826b53e112e433f1cd6f948e2c45b11a27254281e9f` |
| `protocols/results/EXP_0001_sensitivity_coin_only_20261206.csv` | committed | 1250 | `9f413f07e0abf08f1f74c964e48a3c90478c66768ed914ef7504fee59a0999af` |
| `protocols/results/EXP_0001_smoke_tests_20261205.txt` | committed | 262 | `3d648a58e1ef992556c26d0476a2fb9cfb9713de2ae169be602439cc76e0a9ef` |
| `protocols/results/EXP_0002_H1_a1_calibration.csv` | committed | 499 | `9b3a522c4343dc27db8c3321c008c7642b26deab81eb614cc8d47a9a750d8f7a` |
| `protocols/results/EXP_0002_H1_a1_calibration.txt` | committed | 700 | `f7ed33624a6004ab5d21b8f4647f264ff552d0dae5b91bee4578485d07e0cb70` |
| `protocols/results/EXP_0002_H1_a1_calibration_FAILED_spec.txt` | committed | 700 | `f7ed33624a6004ab5d21b8f4647f264ff552d0dae5b91bee4578485d07e0cb70` |
| `protocols/results/EXP_0002_H1_a1_run.runinfo` | committed | 161 | `c344566e12260da20984f3245c1925ce507c6d7c3fb3f5e9fb1c7cb587778ab3` |
| `protocols/results/EXP_0002_H1_a2_calibration.txt` | committed | 866 | `c51980fc03a4045a86a0b0992013984804bb804a5d4642e6f652aa61e2b74190` |
| `protocols/results/EXP_0002_H1_a2_calibration_FAILED_spec.txt` | committed | 866 | `c51980fc03a4045a86a0b0992013984804bb804a5d4642e6f652aa61e2b74190` |
| `protocols/results/EXP_0002_H1_a3_calibration.csv` | committed | 508 | `d70345fa3951d7826e74c5c01a96de25caf16cbcbd664d93ffb06130c62cadd4` |
| `protocols/results/EXP_0002_H1_a3_calibration.txt` | committed | 862 | `5b49bc0cbb0918d12476352d94e2deb8894cfdd9692f4d7d4689860709970bf2` |
| `protocols/results/EXP_0002_H1_a3_primary.txt` | committed | 1289 | `402d140ef980a2663afb6126fd5a504103ed949e24a982038e55e5348077af9c` |
| `protocols/results/EXP_0002_H1_a3_primary_variants.csv` | committed | 748 | `52a75a9da8abf260bf77480b0da074c944d15f43174869c3e4cc4d91b98262df` |
| `protocols/results/EXP_0002_H1_a3_run.log` | committed | 27 | `c9289dd2fddc7a9d0d0991055d8b2d717e6a2e6feee955b73ab539699f5c2ef2` |
| `protocols/results/EXP_0002_H1_a3_run.runinfo` | committed | 161 | `fd6347089f88c3b4f7678fad94b98e227af9aa71c1652bcbf356ceab73a33f84` |
| `protocols/results/EXP_0002_H1_a3_secondary_unstratified.csv` | committed | 728 | `053cfc7b1dbf7a1a3f37d7f9aa59e96bff5fe6d018ea1ff9236b387db8a952fb` |
| `protocols/results/EXP_0002_H1_code_checks_20261206.txt` | committed | 344 | `1faa5b12433a122c4efbc838542629616b7b43fabbc6e5ec46944cfb3c0268f8` |
| `protocols/results/EXP_0002_H1_events_discovery.runinfo` | committed | 99 | `004b7aeda519dbda6c0972ef3e13beb244d80cef960010850a4a0d3187450bf3` |
| `protocols/results/EXP_0002_H1_power_table_summary_v1_1.txt` | committed | 1327 | `aa23b610a482581f6dc96d4dc84f0fb53ac50c8ba420ff734ee9aabe5f034395` |
| `protocols/results/EXP_0002_H1_power_table_v1_1.csv` | committed | 477 | `4f71b8b6dd50c72713cb669164d358ff787878c8d1e33315573d136630c3f16d` |
| `protocols/results/EXT1_report_20261207.txt` | committed | 2427 | `04bfc2ae0a17a818d2aca307d49a1409b51a0a03273544a318a6b21ba39a1a9f` |
| `protocols/results/EXT2_report_20261207.txt` | committed | 3693 | `aae7f3d97fafcbc3d78fde4bfd31e15dcea304ae27ecdabc9c377175274a3726` |
| `protocols/results/EXT3_report_20261207.txt` | committed | 2219 | `3bb9489609928130303921cbf362cc497238300f0a7b192fe589077f431aeeb4` |
| `protocols/results/FUNDING1_lines_20261207.txt` | committed | 3747 | `dae44059ba29b2acb9d8121cf79e0fcd841f2582ae557703acc772c8ef461cce` |
| `protocols/results/FUNDING1_lines_run.log` | untracked | 3764 | `23913f19ac2d3f1ddfa02d455e2cb5d643a05aa9785c5148c42d6a20c43d9ab1` |
| `protocols/results/FUNDING1_settlements_20261207.sha256` | committed | 65 | `319a72bab6949d7116e8c330bc27442cb78e6947df2d647dce96cb28011d4225` |
| `protocols/results/FUNDING2_report_20261207.txt` | committed | 8045 | `fec76e39f3bb29b7833dff56d573fadc749510b8b591ab631704af35c0669853` |
| `protocols/results/FUNDING2_rows_20261207.sha256` | committed | 65 | `560b9cec578e346b4bff91778a56c67b682029736e0f7f1e1c5b967e5dc3fb02` |
| `protocols/results/FUNDING2_run_20261207.log` | untracked | 46 | `0c521c717656fe5df3c893c3beb8efd6ae7e85aab5762a23e36a89054e0c37b6` |
| `protocols/results/FUNDING3_report_20261207.txt` | committed | 5542 | `0b61ecfbce72bf3c3b2e403aad39234d80c3df915f3752a038d9cdef7ca7cec0` |
| `protocols/results/FUNDING3_rows_20261207.sha256` | committed | 115 | `f9fc67c3653a19b13fb032156281a16ec9724066441d568a5480c82c70e90f53` |
| `protocols/results/FUNDING3_run_20261207.log` | committed | 45 | `126e2a596dee094d8b5e69765d55a3b1edf1414589cd2fc9293a618e1e12d9fa` |
| `protocols/results/FUNDING_CS1_report_20261207.txt` | committed | 860 | `069a0b17f2c0f0025ea77e42cd4dd609b40ed40b7d85310ae8cf6758e7e4175b` |
| `protocols/results/FUNDING_CS2_report_20261207.txt` | committed | 715 | `4e006425bb94fea47cc1adffb30d891ecb3d74cfaee65ce74e7d050e99582640` |
| `protocols/results/FUNDING_GAP_report_20261207.txt` | committed | 1397 | `c1e16b823e270c361971114dbe7a5bb19f0482cdb7e175b0a66eabdd1ef85495` |
| `protocols/results/FUNDING_SIGNAL_report_20261207.txt` | committed | 1000 | `d13dcef8ff99e82a3f46b5e112dcd8615460c080101ff30299016186c37b67dd` |
| `protocols/results/FUNDING_contract_JanJun_20261207.csv` | committed | 756015 | `a8d9874627a0b0429ecb9fecd8330333426299e2c1270e0eedf04175a7a2ba1f` |
| `protocols/results/FUNDING_contract_run_20261207.log` | untracked | 344 | `81f26d3c9b41160f2859538b131dc2f8e0213b60b3d74588372dab908423c508` |
| `protocols/results/FUNDING_extra_checks_20261207.log` | committed | 214 | `077736978e6d84272cd4e9983eb9b97907862645cab329c240c731941987a469` |
| `protocols/results/FUNDING_vision_completeness_JanJun_20261207.csv` | committed | 150640 | `30ea26c63e3a37adbced161beaf5185fde62f02160d293507002a46f1d5c4e3c` |
| `protocols/results/FUNDING_vision_inventory_20261207.csv` | committed | 226838 | `36f6b92120a91d91363a21728dd977f535dc1835413c6366ea8ed7a281c51995` |
| `protocols/results/MDE80_table_20261207.txt` | committed | 3221 | `24bc93af9008ffd95613af1f200b0118d4784863ef10946a6eb311424e44ef8a` |
| `protocols/results/OVERLAP1_report_20261208.txt` | committed | 981 | `6f384588c68948c307d1351bc541e0b00294ff7b388c527721d9af034f7682e7` |
| `protocols/results/PREM1_report_20261207.txt` | committed | 4709 | `01d24bac8044fa8680986d26f1db7696645b5daeeace9dfd912cbe2cf36060d4` |
| `protocols/results/PREM1_report_run1_20261207.txt` | committed | 4709 | `01d24bac8044fa8680986d26f1db7696645b5daeeace9dfd912cbe2cf36060d4` |
| `protocols/results/PREM1_report_v2_20261207.txt` | committed | 5653 | `8fa9f9e860a17390de18cf778a5c4849cdbdb77f86ada36a30cdc91d14967b1b` |
| `protocols/results/PREM1_report_v2_family_20261207.txt` | committed | 5653 | `90111559ead2d6c0225813b4c792c3f3359c82a851c4bf1e07c89fc1770b040a` |
| `protocols/results/PREM1_run2_20261207.log` | committed | 5654 | `0d4146f51aa81650d0ebd10a402674878041fb278ec52b2ef1187cafe13afc6e` |
| `protocols/results/PREM1_run3_family_20261207.log` | committed | 5654 | `a85dffac96dacbf70b062f46a52b971af5a2a15761f0931a4c6595a14958ab25` |
| `protocols/results/PREM1_run_20261207.log` | committed | 4710 | `fab84a8c471a4bae0cb0fd36f5f26686b25a5314c8162b83cd5fb16f387735c5` |
| `protocols/results/PREM_contract_JanJun_20261207.csv` | committed | 425566 | `9431dd602a119b29439163c516e0e2f886514c17a0afd66ad482c6c3a6d90139` |
| `protocols/results/PREM_contract_run_20261207.log` | committed | 146 | `beac08c202007f74dbb7631de1cc4975bc551c217da3cc9cc3add947c0eb64b6` |
| `protocols/results/PREM_coverage_20261207.txt` | committed | 429 | `7eb2ae3759d4407e7d04da0f8aa79fe686c8a22ce68625cd73789fc55cf87173` |
| `protocols/results/VOLPKG1_episodes_20261207.sha256` | committed | 65 | `70cb69f489f928e5a05eb3318f79414ccf9f24c2abdaae964b4367532430a881` |
| `protocols/results/VOLPKG1_report_20261207.txt` | committed | 29095 | `59bdee45d84d5a629250aa4384ed211e5a839706e99e68de0bb520ba2984ad7d` |
| `protocols/results/VOLPKG1_run_20261207.log` | committed | 112 | `d0c27372d24997ccea14dc9bbe738ef0a8ebde28d4bf7124aff458abb1e5607f` |
| `protocols/results/VOLPKG2_report_20261207.txt` | committed | 8072 | `d263b57f8e3ab1720984832d26ee3b968070c58e1912f626000c69857459f98b` |
| `protocols/results/VOLPKG2_run_20261207.log` | committed | 68 | `935490dc74cb3c03ac879b523b9c0d4bf78dff095a88478529419c8a5f63098c` |
| `protocols/results/trial_ledger.csv` | committed | 8912 | `0e18bcdeeec2ecd23909bd26638b2bb4a60abdc8d3abc31562846df43e335b53` |

Total transferred bytes: 15310711.

## Excluded-file dispositions (149 files)

Category codes are defined in the section "Exclusion categories". No excluded file was read into the repository, edited or redacted. The list below was verified against Lab: the sorted set of all Lab files minus the transferred set minus the `.gitignore` entry has 149 entries and the same SHA-256 (first 16 hex digits `ec466220f7dfa4b7`) as this table's sorted path column.

| Path | Category |
|---|---|
| `PISHADOW_V3.md` | PATH_DATAROOT |
| `audits/a1_2_exec_historical_exploratory.py` | PATH_HOME |
| `audits/a1_2_exec_reconcile_selection_exploratory.py` | PATH_HOME |
| `audits/atr_tick_by_month.py` | PATH_DATAROOT |
| `audits/quote_data_audit.py` | PATH_DATAROOT |
| `audits/rs_bottom_robustness_exploratory.py` | PATH_DATAROOT |
| `audits/rs_bottom_tier_net_exploratory.py` | PATH_DATAROOT |
| `audits/tick_heuristic_check.py` | PATH_DATAROOT |
| `audits/universe_checks_20261206.py` | PATH_HOME_DATAROOT |
| `audits/universe_coverage_report.py` | PATH_DATAROOT |
| `audits/vision_rest_arbiter.py` | PATH_DATAROOT |
| `audits/vision_vs_raw_compare.py` | PATH_DATAROOT |
| `collectors/README.md` | PATH_DATAROOT |
| `collectors/__pycache__/exchange_info_snapshot.cpython-314.pyc` | CACHE |
| `collectors/__pycache__/vision_5m_download.cpython-314.pyc` | CACHE |
| `collectors/exchange_info_snapshot.py` | PATH_DATAROOT |
| `collectors/systemd/pishadow-v3-exchangeinfo.service` | PATH_HOME |
| `collectors/vision_1d_download.py` | PATH_DATAROOT |
| `collectors/vision_5m_download.py` | PATH_DATAROOT |
| `data_contract/__pycache__/ledger_store.cpython-314.pyc` | CACHE |
| `data_contract/__pycache__/ledger_v3.cpython-314.pyc` | CACHE |
| `data_contract/__pycache__/loader.cpython-314.pyc` | CACHE |
| `data_contract/__pycache__/registry_contract.cpython-314.pyc` | CACHE |
| `data_contract/__pycache__/strict_json.cpython-314.pyc` | CACHE |
| `data_contract/__pycache__/test_ledger_v3.cpython-314.pyc` | CACHE |
| `data_contract/build_classification.py` | PATH_HOME_DATAROOT |
| `data_contract/build_symbol_month_contract.py` | PATH_HOME_DATAROOT |
| `data_contract/loader.py` | PATH_HOME_DATAROOT |
| `data_contract/test_access_policy.py` | PATH_HOME |
| `docs/V3_PHASE_1B_LEDGER.md` | ACCOUNT_NAME |
| `docs/incidents/2026-12-08-holdout-metadata-read.md` | DATAROOT_ACCOUNT |
| `protocols/EXEC_1_spec.md` | PATH_DATAROOT |
| `protocols/EXP_0001_protocol.md` | PATH_DATAROOT |
| `protocols/FUNDING_1_spec.md` | PATH_DATAROOT |
| `protocols/PREM_1_spec.md` | PATH_DATAROOT |
| `protocols/VOLPKG_1_spec.md` | PATH_DATAROOT |
| `protocols/__pycache__/a1_2_measure.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/abs_h2_donor.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/abs_h2_market.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/abs_h2_placebo_count.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/abs_h2_run.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/clustering1.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/clustering1_spearman_fix.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/exp0001_common.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/exp0001_g_selection.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/exp0001_primary.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/exp0002_a1_run.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/exp0002_a3_run.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/exp0002_events.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/exp0002_primary.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/ext2.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/funding_cs2.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/funding_lines.cpython-314.pyc` | CACHE |
| `protocols/__pycache__/volpkg_run.cpython-314.pyc` | CACHE |
| `protocols/a1_0_freeze_universe.py` | PATH_DATAROOT |
| `protocols/a1_0_measure.py` | PATH_HOME_DATAROOT |
| `protocols/a1_2_measure.py` | PATH_DATAROOT |
| `protocols/a2_0_data_sufficiency.py` | PATH_DATAROOT |
| `protocols/a2_0_measure.py` | PATH_HOME_DATAROOT |
| `protocols/abs_h2_checks.py` | PATH_HOME |
| `protocols/abs_h2_decomp_report.py` | PATH_HOME |
| `protocols/abs_h2_decomp_run.py` | PATH_HOME |
| `protocols/abs_h2_donor_pairs_count.py` | PATH_HOME |
| `protocols/abs_h2_donor_test.py` | PATH_HOME |
| `protocols/abs_h2_drift_check.py` | PATH_HOME |
| `protocols/abs_h2_indep_check.py` | PATH_HOME |
| `protocols/abs_h2_market.py` | PATH_HOME |
| `protocols/abs_h2_overlap_count.py` | PATH_HOME |
| `protocols/abs_h2_placebo_count.py` | PATH_HOME |
| `protocols/abs_h2_placebo_prox_count.py` | PATH_HOME |
| `protocols/abs_h2_report.py` | PATH_HOME |
| `protocols/abs_h2_run.py` | PATH_HOME |
| `protocols/clustering1_data.py` | PATH_HOME |
| `protocols/exec1.py` | PATH_DATAROOT |
| `protocols/exec1_report.py` | PATH_DATAROOT |
| `protocols/exec2.py` | PATH_HOME |
| `protocols/exp0001_common.py` | PATH_DATAROOT |
| `protocols/exp0001_events.py` | PATH_HOME |
| `protocols/exp0001_g_selection.py` | PATH_HOME |
| `protocols/exp0001_independent_check.py` | PATH_HOME |
| `protocols/exp0001_power_table.py` | PATH_HOME |
| `protocols/exp0001_primary.py` | PATH_HOME |
| `protocols/exp0002_a1_report.py` | PATH_HOME |
| `protocols/exp0002_a1_run.py` | PATH_HOME |
| `protocols/exp0002_a3_report.py` | PATH_HOME |
| `protocols/exp0002_a3_run.py` | PATH_HOME |
| `protocols/exp0002_events.py` | PATH_HOME |
| `protocols/exp0002_independent_check.py` | PATH_HOME |
| `protocols/exp0002_power_table.py` | PATH_HOME |
| `protocols/exp0002_primary.py` | PATH_HOME |
| `protocols/ext1.py` | PATH_HOME |
| `protocols/ext2.py` | PATH_HOME |
| `protocols/ext3.py` | PATH_HOME |
| `protocols/funding2_report.py` | PATH_HOME |
| `protocols/funding2_run.py` | PATH_HOME |
| `protocols/funding3_report.py` | PATH_HOME |
| `protocols/funding3_run.py` | PATH_HOME |
| `protocols/funding_contract.py` | PATH_HOME_DATAROOT |
| `protocols/funding_cs1.py` | PATH_HOME |
| `protocols/funding_cs2.py` | PATH_HOME |
| `protocols/funding_extra_checks.py` | PATH_HOME_DATAROOT |
| `protocols/funding_gap.py` | PATH_HOME |
| `protocols/funding_lines.py` | PATH_HOME_DATAROOT |
| `protocols/funding_signal.py` | PATH_HOME |
| `protocols/funding_vision_completeness.py` | PATH_HOME |
| `protocols/funding_vision_inventory.py` | PATH_HOME |
| `protocols/mde_table.py` | PATH_HOME |
| `protocols/prem_check.py` | PATH_HOME |
| `protocols/prem_contract.py` | PATH_HOME_DATAROOT |
| `protocols/results/ABS_H2_RES_20261206.npy` | BINARY_DATA |
| `protocols/results/ABS_H2_RES_a1_20261206.npy` | BINARY_DATA |
| `protocols/results/ABS_H2_RES_decomp_20261206.npy` | BINARY_DATA |
| `protocols/results/ABS_H2_SIGMA_20261206.npy` | BINARY_DATA |
| `protocols/results/ABS_H2_SIGMA_a1_20261206.npy` | BINARY_DATA |
| `protocols/results/ABS_H2_SIGMA_decomp_20261206.npy` | BINARY_DATA |
| `protocols/results/ABS_H2_checks_events_20261206.parquet` | BINARY_DATA |
| `protocols/results/ABS_H2_decomp_run.log` | PATH_HOME |
| `protocols/results/ABS_H2_events_decomp_20261206.parquet` | BINARY_DATA |
| `protocols/results/ABS_H2_events_real_20261206.parquet` | BINARY_DATA |
| `protocols/results/ABS_H2_market_20261206.npz` | BINARY_DATA |
| `protocols/results/ABS_H2_run.log` | PATH_HOME |
| `protocols/results/ABS_H2_run_a1.log` | PATH_HOME |
| `protocols/results/CLUSTERING1_hourly_returns_20261208.npz` | BINARY_DATA |
| `protocols/results/EXEC1_placements_20261208.parquet` | BINARY_DATA |
| `protocols/results/EXEC2_shortfall_20261208.parquet` | BINARY_DATA |
| `protocols/results/EXP_0001_events_discovery.parquet` | BINARY_DATA |
| `protocols/results/EXP_0002_H1_a1_accum.npz` | BINARY_DATA |
| `protocols/results/EXP_0002_H1_a1_accum_FAILED_spec.npz` | BINARY_DATA |
| `protocols/results/EXP_0002_H1_a1_run.log` | PATH_HOME |
| `protocols/results/EXP_0002_H1_a3_accum.npz` | BINARY_DATA |
| `protocols/results/EXP_0002_H1_eligibility_discovery.parquet` | BINARY_DATA |
| `protocols/results/EXP_0002_H1_events_discovery.parquet` | BINARY_DATA |
| `protocols/results/FUNDING1_settlements_20261207.parquet` | BINARY_DATA |
| `protocols/results/FUNDING2_rows_20261207.parquet` | BINARY_DATA |
| `protocols/results/FUNDING3_rows_20261207.parquet` | BINARY_DATA |
| `protocols/results/FUNDING_SIGNAL_rows_20261207.parquet` | BINARY_DATA |
| `protocols/results/VOLPKG1_candle_agg_20261207.npz` | BINARY_DATA |
| `protocols/results/VOLPKG1_episodes_20261207.parquet` | BINARY_DATA |
| `protocols/results/VOLPKG2_cells_20261207.npz` | BINARY_DATA |
| `protocols/volpkg2_report.py` | PATH_HOME |
| `protocols/volpkg2_run.py` | PATH_HOME |
| `protocols/volpkg_report.py` | PATH_HOME_DATAROOT |
| `protocols/volpkg_run.py` | PATH_HOME_DATAROOT |
| `registry/access_log.jsonl` | ACCOUNT_NAME |
| `registry/hypotheses.jsonl` | PATH_HOME |
| `registry/register_hypothesis.py` | PATH_HOME |
| `registry/test_loader_guard.py` | PATH_HOME |
| `review_archives/phase1b/phase1b_round6_review.tgz` | REVIEW_PACKAGE |
| `review_archives/phase1b/phase1b_round6b_review.tgz` | REVIEW_PACKAGE |

## Exclusion categories

| Code | Count | Reason | Minimum safe follow-up |
|---|---:|---|---|
| CACHE | 26 | Python bytecode caches (`__pycache__`), generated, ignored by Lab Git | none; regenerated by running the code |
| BINARY_DATA | 26 | Parquet, NPZ and NPY result arrays/tables: row-level derived data from market data, large (up to about 119 MB; two over 100 MB), binary | decision on where large derived artifacts live (for example an artifact store with recorded hashes); the `.sha256` companions already transferred preserve the checksums of 6 of them |
| REVIEW_PACKAGE | 2 | Review bundles (`.tgz`) of the Phase 1B files that are transferred as source; packaging, not source | none; the source is in the repository |
| PATH_HOME | 56 | file content contains a home-directory path of the Lab account | decision on a sanitization method (see Recommended next step) |
| PATH_HOME_DATAROOT | 12 | home-directory path and data-volume path | same |
| PATH_DATAROOT | 24 | data-volume path only (no home path, no account name) | smaller decision: a single generic data-root path might be accepted as public; this is the likely easiest class to release |
| ACCOUNT_NAME | 2 | Lab account name used as an account or user value (`registry/access_log.jsonl`: the account is recorded on every row of about 33 thousand rows; `docs/V3_PHASE_1B_LEDGER.md`: the account and its privilege membership are named in one sentence) | the ledger document needs one reviewed sentence-level sanitization; the access log is an evidence file whose rows cannot be edited without breaking its meaning |
| DATAROOT_ACCOUNT | 1 | data-volume path and the account/bridge name in the incident record `docs/incidents/2026-12-08-holdout-metadata-read.md` (also the single modified tracked file on Lab) | reviewed sanitization by the Owner or ChatGPT; evidence and lineage must be preserved |

## Discovered defects

1. **Task defect (conflict).** The task requires files (exchangeInfo collector, its service unit, Phase 1B ledger document, incident record) that contain material it also forbids publishing, while forbidding edits. The task cannot be satisfied as written. See Interpretation note 3.
2. **Task defect (starting HEAD).** `d63ac69d15edcd3c15ad1a581418bab35fe374f8` does not exist in the repository.
3. **Core pipeline files missing from GitHub.** Not transferred: `data_contract/loader.py` (the data loader), `data_contract/build_classification.py`, `build_symbol_month_contract.py`, `data_contract/test_access_policy.py` (the policy tests), all of `registry/` (hypothesis register, register script, guard tests, access log), the collectors (exchangeInfo snapshot, Vision downloaders, README, service unit; only the timer unit is in the repository), the governance file `PISHADOW_V3.md` of the Lab repository, and 59 of the protocol run scripts. The transferred `access_policy.py` and `registry_contract.py` are imported by the missing loader.
4. **Dangling references.** Transferred result and spec files refer to scripts, logs and result files that are not in the repository (excluded ones), so lineage in the repository is incomplete.
5. **Phase 1B lineage.** The Phase 1B code and tests are now under version control for the first time (they were untracked on Lab with no remote). Their companion document is not transferred.
6. **Test dependency on an excluded fixture.** `test_ledger_v3.py` reads `registry/hypotheses.jsonl` as a fixed-hash genesis prefix; two tests fail without it.
7. **Byte-identical duplicates.** On Lab, four pairs of result files are byte-identical under two names: `CLUSTERING1_report_20261208.txt` / `CLUSTERING1_report_run1_20261208.txt`; `PREM1_report_20261207.txt` / `PREM1_report_run1_20261207.txt`; `EXP_0002_H1_a1_calibration.txt` / `EXP_0002_H1_a1_calibration_FAILED_spec.txt`; `EXP_0002_H1_a2_calibration.txt` / `EXP_0002_H1_a2_calibration_FAILED_spec.txt`. All were transferred under both names; no deduplication was done (lineage preserved).

## Outstanding risks

- A clean session cannot rebuild or rerun the analyses from GitHub alone; see the closing statement.
- The two remaining Lab-side temporary items (path list in the temporary directory, archive and hash list in the account home) are not yet removed.
- Row-level contents of the large CSV files were not read; they were classified from headers and sampled rows.
- Excluded binary result data exists only on Lab (no off-host backup was established by this task).
- The Lab V3 repository has no remote; its history is not mirrored on GitHub, only the file contents listed above.

## Recommended next step

ChatGPT and the Owner decide, as an Owner-reserved publication question, how to release the 149 excluded files, then issue one follow-up task. Options (not decided here): (a) accept a recorded exception for a generic data-volume path, as DL-015 did for the baseline, which releases the 24 PATH_DATAROOT files at once; (b) authorize sanitized copies with a published mapping from the original Lab SHA-256 to the published SHA-256 for each file, which gives up byte equality and must be logged as a lineage change; (c) keep them off GitHub and accept the Lab dependency. In either (a) or (b) the first files to release are the loader and the data-contract builders, the collector and its service unit, and the Phase 1B ledger document, because the transferred code depends on them. After that the state documents (CURRENT_STATE.md, NEXT_ACTIONS.md) should record the transfer; that update is left to the next documentation task.

## Can a clean session recover V3 from GitHub alone?

Partially. A clean session can read all V3 protocol and specification documents, the V3 backbone and architecture drafts, the Phase 1A access-policy and registry-contract code, the Phase 1B ledger code and its tests (158 of 160 tests pass without the missing fixture), the audit scripts that carry no path references, and 119 derived audit and protocol result files (CSV, TXT, LOG, run-info and checksum files). It cannot run the data loader, the collectors or most protocol scripts, cannot see the hypothesis register or access log, and has none of the Parquet/NPZ results. Remaining dependencies: Lab for the excluded files, the Lab data volume for the market data and the daily exchangeInfo snapshots, and an Owner or ChatGPT decision on the release policy above.
