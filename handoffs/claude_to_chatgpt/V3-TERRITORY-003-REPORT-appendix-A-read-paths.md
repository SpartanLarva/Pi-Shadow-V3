# V3-TERRITORY-003 — Appendix A: every Python file classified by symbol-selection / data-read path

Generated from branch head `2e376fdc9646da5179accd99bcb320c49420f2f1` by AST analysis (calls, not imports or comments) plus manual review of read targets. Blob SHA = `git rev-parse HEAD:<path>`. Scope: all 96 tracked `*.py` files outside `history/`.

Classes: **GUARDED-LOADER** (calls a `data_contract/loader.py` function; the loader checks months/holdout only, never symbols); **DIRECT-READ BYPASS** (reads market data or discovers symbols without the loader); **DERIVED-RESULT READER** (reads only `protocols/results` artefacts or reference tables); **NO MARKET-DATA READ**.

| Path | Blob SHA | Class | Evidence / note |
|---|---|---|---|
| `audits/a1_2_exec_historical_exploratory.py` | `298bfbf02ded23d2aad3f368110475c01a75c9b4` | DIRECT-READ BYPASS | feature-store feather via a1_2_measure constants; symbols from A1_0_universe.txt |
| `audits/a1_2_exec_reconcile_selection_exploratory.py` | `c82327a3fd246f9db166d4fb99d826829f8bcaad` | DIRECT-READ BYPASS | feature-store feather via a1_2_measure constants |
| `audits/atr_tick_by_month.py` | `686602e22a13083fdc15b03cbda90c685eb66ac3` | DIRECT-READ BYPASS | raw 5m parquet glob; exchangeInfo snapshot |
| `audits/quote_data_audit.py` | `b1e9f11c97a35934c0e25498c3208f81ef587b3e` | DIRECT-READ BYPASS | raw quotes glob; symbols from data-volume universe_manifest.txt (not in repo) |
| `audits/rs_bottom_robustness_exploratory.py` | `84f3e989e804d2ca4fc91b8a7680bef2bcdb9cf9` | DIRECT-READ BYPASS | feature-store + raw quotes; symbols from A1_0_universe.txt |
| `audits/rs_bottom_tier_net_exploratory.py` | `756a08cdb4f65e0ba470caa151e62086c4e31f73` | DIRECT-READ BYPASS | feature-store + raw quotes; symbols from A1_0_universe.txt |
| `audits/tick_heuristic_check.py` | `2f279f3a73c0fed7256a0508a0f6ea43573e6594` | DIRECT-READ BYPASS | raw 5m parquet glob; exchangeInfo snapshot |
| `audits/universe_checks_20261206.py` | `6e87de2764c581e6577c0f8ef4cad90d31648361` | DIRECT-READ BYPASS | Vision 5m archives direct; symbols from universe_by_symbol csv; exchangeInfo |
| `audits/universe_coverage_report.py` | `d8bbd65515da60daaf468273dc5ca3cd28d653f5` | DIRECT-READ BYPASS | raw 5m glob; data-volume universe manifests (not in repo); exchangeInfo |
| `audits/vision_rest_arbiter.py` | `59e4eef0b6f5382a59101b3e918a2578389a86a2` | DIRECT-READ BYPASS | Vision archive and REST/raw parquet comparison, direct |
| `audits/vision_vs_raw_compare.py` | `44174bcca7c2027b70d13c19b52c031ebe365689` | DIRECT-READ BYPASS | Vision archive vs raw parquet comparison, direct (directory listing) |
| `collectors/exchange_info_snapshot.py` | `8f76364c13037f82580b4b4a199d8c7071aa15cf` | DIRECT-READ BYPASS (network/metadata) | writes exchangeInfo snapshots (metadata, not market data) |
| `collectors/vision_1d_download.py` | `ca98bd95479f52f116265c2b9a13ce2a6aa89896` | DIRECT-READ BYPASS (network/metadata) | downloads every symbol in an inventory JSON on the data volume (not in repo) |
| `collectors/vision_5m_download.py` | `e749a8c94856ab5a18a5fa034fc4af082d49c738` | DIRECT-READ BYPASS (network/metadata) | downloads every symbol in an inventory JSON on the data volume (not in repo) |
| `collectors/vision_inventory.py` | `9079fe9b209453f3ef685f539204528ad5fde520` | DIRECT-READ BYPASS (network/metadata) | lists ALL symbols present in the remote archive (symbol discovery from remote listing) |
| `data_contract/access_policy.py` | `0f4b488cf1cd41af7fadbd96696ad3ebcdb30f9a` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `data_contract/build_classification.py` | `d44de3b4614eb18f4b29d623428e701633facc00` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `data_contract/build_symbol_month_contract.py` | `745e7624fd13b0211ef0ba4448ed7d0a2045f99e` | DIRECT-READ BYPASS | Vision 5m archive directory glob defines symbol set; reads archive CSVs |
| `data_contract/ledger_store.py` | `a7461819c0f7975494232ae293814324672949d5` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `data_contract/ledger_v3.py` | `598040aecbf7367dbad4fb947e38be7d259ca9db` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `data_contract/loader.py` | `7c1a40b4969b6e0cb67fd024f4b3b2a383bcc5b0` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `data_contract/measure_ledger_v3.py` | `6a8923fdea519f64a24f43cbdd76626088650c67` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `data_contract/registry_contract.py` | `984e16c14881e9236c8506e7064ffd768ab7de18` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `data_contract/strict_json.py` | `ec04abe5c0d03eaeddd050e05676b5e0ddbc542c` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `data_contract/test_access_policy.py` | `d94261418db0e6f0e1ed801362aaa7b3672261cf` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `data_contract/test_ledger_v3.py` | `68b2a34368eff1b3ef5d1641ac246fb6255de6d2` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/a1_0_boundaries.py` | `4d9c22d6c16fd0bf3f151c6b885d620cda445b8d` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/a1_0_freeze_universe.py` | `816dcdb031eecf0bfc7a275b5156442390082473` | DIRECT-READ BYPASS | feature-store glob (all *.feather) -> writes A1_0_universe.txt |
| `protocols/a1_0_measure.py` | `28e023c00445139cd9b0e959eb839acf259aa346` | DIRECT-READ BYPASS | feature-store feather; symbols from A1_0_universe.txt; BTC_USDT reference read outside the list |
| `protocols/a1_2_loader_equivalence.py` | `bc82de6e9fd81607b175451649cf9e02b8a37140` | DIRECT-READ BYPASS | raw quotes parquet, direct |
| `protocols/a1_2_measure.py` | `65f2dbe09de2c374ff7c72debfa8d265166fd3c8` | DIRECT-READ BYPASS | feature-store feather + raw quotes + raw funding; symbols from A1_0_universe.txt; BTC_USDT reference |
| `protocols/a2_0_data_sufficiency.py` | `4c96bc00697f1031dc8660354bb9f31b566e6137` | DIRECT-READ BYPASS | feature-store glob (all *.feather); dynamic dollar-volume universe |
| `protocols/a2_0_measure.py` | `da80c2646daa949a39e43eabe6e38b04fac397fc` | DIRECT-READ BYPASS | feature-store glob (all *.feather); dynamic dollar-volume universe |
| `protocols/abs_h2_checks.py` | `ec61a7280dacc2d3aab4e27ce82a768c46d04677` | GUARDED-LOADER | calls loadx1; also reads derived results/reference files directly |
| `protocols/abs_h2_decomp_report.py` | `9e6ea5145e8f40bba8a3ad7bee9f71b0edf3dcc1` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/abs_h2_decomp_run.py` | `1720c70897394ae0bf128eb2c6fb1b357bc89f70` | GUARDED-LOADER | calls loadx2; also reads derived results/reference files directly |
| `protocols/abs_h2_donor.py` | `07d68a6360804fa1082f19529ae1a9fccece1090` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/abs_h2_donor_pairs_count.py` | `807e6cef3965a8014455a98819e244f2a72a89d8` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/abs_h2_donor_test.py` | `d1f20285fd30461a553d88158a3655d82689ff9e` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/abs_h2_drift_check.py` | `6d97aab256f613df2413f62fbf0df7b5e41414e2` | GUARDED-LOADER | calls loadx1 |
| `protocols/abs_h2_indep_check.py` | `f9a8a193410789eda5e491c6cbbf0376d797ad22` | GUARDED-LOADER | calls loadx1; also reads derived results/reference files directly |
| `protocols/abs_h2_market.py` | `5b79063cbe142cfa0f45fc530db1061a1e5bf921` | GUARDED-LOADER | calls loadx1 |
| `protocols/abs_h2_overlap_count.py` | `092413afc0553860e734caca48b75c625b924993` | GUARDED-LOADER | calls loadx1; also reads derived results/reference files directly |
| `protocols/abs_h2_placebo_count.py` | `d3f26e4fe01e23b753a704bdffc706efbab26860` | GUARDED-LOADER | calls loadx1; also reads derived results/reference files directly |
| `protocols/abs_h2_placebo_prox_count.py` | `933e78636f65779539312771d9ce3cfe321f902e` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/abs_h2_report.py` | `03858b97053e762837c3533bfcdacdae895dc474` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/abs_h2_run.py` | `40f13bc399ffb4e0936e5e9f24db2e8424cadc55` | GUARDED-LOADER | calls loadx2; also reads derived results/reference files directly |
| `protocols/clustering1.py` | `89fcca03e3f15de642b477f2d317fbba274ad90f` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/clustering1_data.py` | `eb4681daefd305f59108d5da467e76d604c936e3` | GUARDED-LOADER | calls loadx1; also reads derived results/reference files directly |
| `protocols/clustering1_diag.py` | `2139a7a5a951758cdbc1284a33912a7ef493c69d` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/clustering1_diag2.py` | `fb149aba3a370e4e1153135d8837b2fbf8beb91d` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/clustering1_spearman_fix.py` | `5275819acaef004ef8a9135aed385dfd56edb71c` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/exec1.py` | `a0e3d6d6f554c68dee81a18ef9f00c7fbe5575c8` | DIRECT-READ BYPASS | raw quotes parquet, direct (all symbols in files) |
| `protocols/exec1_report.py` | `66197f492b62df417f01b6b5a7c1b61506b25b29` | DIRECT-READ BYPASS | raw quotes parquet, direct (all symbols in files) |
| `protocols/exec1_supp.py` | `d677b8b42e0c79877513854fc91697a7f16c500a` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/exec2.py` | `195d65bdace03964f894725cb9f5d63ad8f301de` | GUARDED-LOADER | calls load_quotesx1; symbol sources: EXEC2_D2_symbols |
| `protocols/exp0001_common.py` | `5ea01562ca7ee242afa7f599395c95596093d1ba` | DIRECT-READ BYPASS | Vision 5m zips direct; symbols() = directory glob of all archives; MONTHS 2026-01..11 |
| `protocols/exp0001_events.py` | `817762a6bbd9f38671e27565b21c4e8f70e0ad15` | DIRECT-READ BYPASS | via exp0001_common (C.load/C.symbols), not loader.py |
| `protocols/exp0001_g_selection.py` | `e4084141a2dd46d999ab1cef457d68d236421ade` | DIRECT-READ BYPASS | via exp0001_common (C.load/C.symbols), not loader.py |
| `protocols/exp0001_independent_check.py` | `7541aab3e3adaeab4499e8b099a2f7d0d18c4c9d` | DIRECT-READ BYPASS | via exp0001_common (C.load), not loader.py |
| `protocols/exp0001_power_table.py` | `6ac7636eec501dd702d7cf3ed98081c58e409a19` | DIRECT-READ BYPASS | via exp0001_common (C.load/C.symbols), not loader.py |
| `protocols/exp0001_primary.py` | `cce6badbebbf1da24be3588e204e95d0a35a1026` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/exp0002_a1_report.py` | `9ca23f6d1ec5a6935450c7978fb2286a9c9b82de` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/exp0002_a1_run.py` | `5b139e02f187727afa3115be0b1a38bbd16cc661` | GUARDED-LOADER | calls loadx2; also reads derived results/reference files directly |
| `protocols/exp0002_a3_report.py` | `72631c107149ebccd8f8f54cbbcb88962f41636d` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/exp0002_a3_run.py` | `4b21a023dc7490093c39bb5e47a79863a9501a9e` | GUARDED-LOADER | calls loadx2; also reads derived results/reference files directly |
| `protocols/exp0002_events.py` | `e57b6204b22112b1f5d4ef22d3b4d8339a043a0e` | GUARDED-LOADER | calls loadx2; also reads derived results/reference files directly |
| `protocols/exp0002_independent_check.py` | `e4d9f09212c1e2b87292c3edd8c48e35a0b4352a` | GUARDED-LOADER | calls loadx1; also reads derived results/reference files directly |
| `protocols/exp0002_power_table.py` | `3f4b3406aa13c1f86f5ddf63ed500b86c5c292a1` | DERIVED-RESULT READER | imports loader but makes no loader call; reads derived results |
| `protocols/exp0002_primary.py` | `65e53786ba9d66f581f1c18c7f8a0e80a10663e9` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/ext1.py` | `f2b87de45e7d8d2a45e09ab63f145b95ba4fb952` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/ext2.py` | `d893b19825a9dcc7b9a21f65caac2cfee63320bc` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/ext3.py` | `1ebb9806a46fb9c2e8c4079564a936cb2f5d8831` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/funding2_report.py` | `ee80f7966269491bc22a84e11e31805fd2b1bb84` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/funding2_run.py` | `1c707d952df9147061f1db93cb71ed39bc0b7a4b` | GUARDED-LOADER | calls loadx1 |
| `protocols/funding3_report.py` | `0f1035197ff6739eb99811cfacd021b22260725f` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/funding3_run.py` | `61f8c6b85669182ebdbff0dba8a6c163a4876b5f` | GUARDED-LOADER | calls loadx1 |
| `protocols/funding_contract.py` | `5b69487ef4f0e186bdafb68fccdd5be0412f7f91` | GUARDED-LOADER | calls check_funding_monthsx1; downloads funding archives for inventory symbols; calls loader.check_funding_months (month guard only) |
| `protocols/funding_cs1.py` | `6ce3aa6b3a145f3b5f446a78ec5f0a87b735ed51` | GUARDED-LOADER | calls loadx1; also reads derived results/reference files directly |
| `protocols/funding_cs2.py` | `a1245cd37762683e9f9d3c11008052bf618811f2` | GUARDED-LOADER | calls loadx1; also reads derived results/reference files directly |
| `protocols/funding_extra_checks.py` | `664f6482372e5dcc53c4a5212f9ed48e632d5e90` | DIRECT-READ BYPASS (network/metadata) | REST/metadata checks; reads exchangeInfo snapshot |
| `protocols/funding_gap.py` | `b084b58966cf928a5d614e64be374c73bf11843d` | GUARDED-LOADER | calls loadx1; also reads derived results/reference files directly |
| `protocols/funding_lines.py` | `9372d80cfb4224e28edb0d0cfd5cc4fc30ec602b` | GUARDED-LOADER | calls loadx1,load_fundingx1 |
| `protocols/funding_signal.py` | `84fd51712513a8e4e4a2c45106177ec6b6527115` | GUARDED-LOADER | calls load_fundingx1 |
| `protocols/funding_vision_completeness.py` | `1211084e899f5ca85474fa1bb5ce890118602858` | DIRECT-READ BYPASS (network/metadata) | downloads funding archives; NO loader guard call |
| `protocols/funding_vision_inventory.py` | `74be36243dbb785069d3334b9b1f698360aebb31` | DIRECT-READ BYPASS (network/metadata) | lists funding archives for family_v1 symbols; listing only |
| `protocols/mde_table.py` | `72ddc9dfbbd1192372f4dfea62a3837b0763ebc5` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/overlap1.py` | `085f1280113efc385241beae9c59ca79056f0c5b` | DERIVED-RESULT READER | reads protocols/results artefacts or reference CSVs only |
| `protocols/prem_check.py` | `8a4be5d02a13ff5a2c48b7de484a5369f592df5d` | GUARDED-LOADER | calls load_fundingx1,load_premiumx1; also reads derived results/reference files directly |
| `protocols/prem_contract.py` | `59885ab9ff15da30586450c5a3bba802b89172bf` | GUARDED-LOADER | calls check_premium_monthsx1; downloads premium archives for inventory symbols; calls loader.check_premium_months (month guard only) |
| `protocols/volpkg2_report.py` | `181fdb8ee2bfeaf3505f7a38112d961c50c1f4b2` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `protocols/volpkg2_run.py` | `1a9cf1f1967b1f6da57952ddfa9ed7b8252a2c1e` | GUARDED-LOADER | calls loadx1; also reads derived results/reference files directly |
| `protocols/volpkg_report.py` | `922644f1bb1b3961e8f3ecd053748923b255b846` | DIRECT-READ BYPASS | raw funding parquet read directly (one block); rest reads derived results |
| `protocols/volpkg_run.py` | `4877952c8c5099ea4345f3375c67927862356205` | GUARDED-LOADER | calls loadx2; symbol sources: exchange_info |
| `registry/register_hypothesis.py` | `8a72ed5654d51da78d7bdb5e69310ae29534993b` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
| `registry/test_loader_guard.py` | `94b4ddf602580bc48e67f2df0e8d25d7fb98575a` | NO MARKET-DATA READ | ledger/registry/stat code, tests or pure computation |
