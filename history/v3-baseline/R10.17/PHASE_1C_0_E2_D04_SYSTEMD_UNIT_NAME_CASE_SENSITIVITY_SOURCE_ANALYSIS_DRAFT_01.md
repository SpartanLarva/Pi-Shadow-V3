# PHASE 1C.0 / E2-D04 — SYSTEMD UNIT-NAME CASE-SENSITIVITY SOURCE ANALYSIS — DRAFT 0.1

**Status:** DRAFT 0.1 / DOCUMENTARY SOURCE ANALYSIS / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION
**Date:** 2026-12-15 (author timezone Europe/Sofia)
**Author:** Claude (technical executor); internal review by ChatGPT is not an external audit.
**Baseline (accepted by task):** Feasibility and Constraints Draft 0.2 (`cf78dc7012f01b3bdafcfa46d92dc73889edcd3bdb4caa8fdc3cc450a2d59165`); Local Documentation Evidence Supplement Draft 0.3 (`3ffbacc56820e1609479b93a60f3bf81bb2511e3eb3fda6292ae66814e604227`; present on Lab; not authored or read by the author of this draft).
**Installed systemd (per accepted evidence):** `259.5-0ubuntu3.4`.

## 1. Scope and method

Source-only documentary investigation. Question: does systemd preserve or normalize unit-name case, and are names differing only by ASCII letter case distinct identities in the relevant lookup paths (relevant to the launch_id charset `[A-Za-z0-9-]{8,64}`). Case sensitivity is NOT assumed from Linux filesystem behavior. No code or test was executed; no package was installed; no Lab unit/journal/runtime state was inspected for this task.

## 2. Source provenance

| Item | Value |
|---|---|
| Upstream repository | `https://github.com/systemd/systemd.git` (shallow clone, `--depth 1 --branch v259.5`), performed in the author's own sandbox, NOT on Lab |
| Tag | `v259.5` |
| Commit | `b3d8fc43e9cb531d958c17ef2cd93b374bc14e8a` (`git rev-parse HEAD` = `git rev-parse v259.5^{commit}`) |
| Commit message / date | `systemd-stable v259.5`, 2026-03-13 15:35:08 +0000 |
| Ubuntu source package `systemd 259.5-0ubuntu3.4` | **NOT OBTAINED.** `archive.ubuntu.com` returned HTTP 403, `changelogs.ubuntu.com` HTTP 403, `launchpad.net` was rejected by the sandbox proxy (HTTP 403). No Ubuntu patch set (`debian/patches`) was examined. |

SHA-256 of inspected upstream files (computed on the cloned tree):

| File | SHA-256 |
|---|---|
| `src/basic/unit-name.c` | `b855761764de2d41a07e236e37c6ee44b14d8b278526599f9d35ca8356b6fe2f` |
| `src/basic/unit-def.c` | `889b0f228ed404f83725e8403b8b0914b0c14592b16b8ba35fb004053cf9c9e7` |
| `src/basic/bus-label.c` | `3b5251dd4ded0853d76a002920cfee528c70e78f72801544df89a699284e11ad` |
| `src/basic/hash-funcs.c` | `4cf31d4d35f815e250b07509bb011ab890c4404f6a915b884ce5801937f125c9` |
| `src/basic/hash-funcs.h` | `c6c6368927f1849fb63c4c2675c93b1e6486c672f67e8beddb29f3d89beecdce` |
| `src/basic/hexdecoct.c` | `c772ec0d35cf4ebdc485d8b1eda9ad471f7f4356d5cedecd437bf7e159bb2f4a` |
| `src/basic/string-table.c` | `e198ead0d24772b8124a762e86144b50d7d4772d8faa7c7b03deb2b5bf4783c1` |
| `src/fundamental/string-util-fundamental.h` | `21fa656ab171abe3bd5bb1b275fb530b53dade8251393562d0f0675a9e359f81` |
| `src/core/manager.c` | `24fd8a1c6a056fafab3e818e20c6d9bac3b1c7879f19c9a7dc202c9917a7b398` |
| `src/core/unit.c` | `d4970d32aac859429911a41e7642ca90c1d31f46073b18c9a5f8860cc9f683ee` |
| `src/core/dbus-manager.c` | `7e21e61c637a0e76300dc3bd458db662db176029af181a42b3d053100d790f37` |
| `src/shared/unit-file.c` | `69d1724ee088330227a3ce0ac6d12b0477f9c162f08cb760565ec4f1c83ed68e` |
| `src/shared/install.c` | `f11abf22e1efb5870d9377fe31fec2614e4a0ea77945f130dc51df327382c52f` |
| `src/shared/bus-unit-util.c` | `0bf0b10cf5c2e704d4d281f6fe5ab8554b244c9d469259bc38267b4447ceb740` |
| `src/test/test-unit-name.c` | `8da66e8000e748d376cc05d5bc21df84b7f7d4ecbe794174edce78b58e1659a3` |
| `src/test/test-unit-file.c` | `c1d35b74dd15ed9f64268e20f3ed3afd3d0ee66c63daaab7071c7edf514b17bd` |

All findings below are UPSTREAM v259.5 findings unless stated otherwise. Line numbers refer to those files.

## 3. Source-path evidence table

Status values: CONFIRMED (upstream v259.5 only) / CONTRADICTED / NOT VERIFIED.

### Area 1 — Name validation

| # | File / symbol / lines | Excerpt | Behavior | Status |
|---|---|---|---|---|
| 1.1 | `src/basic/unit-name.c` 19–23 `VALID_CHARS`; `src/fundamental/string-util-fundamental.h` 20–23 | `DIGITS LETTERS ":-_.\\"`; `LETTERS` = `LOWERCASE_LETTERS UPPERCASE_LETTERS` | Both ASCII cases are in the valid set; the set contains no case-mapping. | CONFIRMED |
| 1.2 | `unit-name.c` 37–84 `unit_name_is_valid` | `if (!strchr(VALID_CHARS_WITH_AT, *i)) return false;` | Validation is membership only; the name is not modified, lowered or returned. Length check `strlen(n) >= UNIT_NAME_MAX` (256). | CONFIRMED |
| 1.3 | `unit-name.c` 200–211 `unit_name_to_type`; `src/basic/unit-def.c` 87 `DEFINE_STRING_TABLE_LOOKUP(unit_type…)`; `src/basic/string-table.c` 16–25 | `streq_ptr(table[i], key)` | The type suffix is compared with exact string equality; the suffix is therefore case-sensitive (`.Service` would not map to a type). Not part of the launch_id charset question, recorded for completeness. | CONFIRMED |

### Area 2 — Unit identity and manager lookup

| # | File / symbol / lines | Excerpt | Behavior | Status |
|---|---|---|---|---|
| 2.1 | `src/core/manager.h` 164; `manager.c` 944 | `Hashmap *units; /* name string => Unit object n:1 */`; `hashmap_ensure_allocated(&m->units, &string_hash_ops)` | The manager's unit table is keyed by the name string with `string_hash_ops`. | CONFIRMED |
| 2.2 | `src/basic/hash-funcs.c` 12–17; `hash-funcs.h` 75 | `siphash24_compress(p, strlen(p) + 1, state)`; `#define string_compare_func strcmp` | Hash is over the raw bytes (incl. NUL); equality is `strcmp`. No case folding in hash or comparison. | CONFIRMED |
| 2.3 | `manager.c` 2297–2302 `manager_get_unit` | `return hashmap_get(m->units, name);` | Lookup is a direct key lookup with the above ops; `Example.service` and `example.service` are different keys. | CONFIRMED (deduction from 2.1–2.3) |
| 2.4 | `src/core/unit.c` 147–153 `unit_has_name`; 228–300 `unit_add_name` (254 `hashmap_contains`, 294 `hashmap_put`) | `streq_ptr(name, u->id) \|\| set_contains(u->aliases, name)`; `hashmap_contains(u->manager->units, name)` → `EEXIST` | Duplicate detection when adding a name uses the same exact-match table; a name differing only by case is not a collision in this path. | CONFIRMED |
| 2.5 | `unit.c` 220 | `set_ensure_put(&u->aliases, &string_hash_ops_free, donated_name)` | Alias set uses `string_hash_ops_free` (same hash/compare functions, see 2.2 `hash-funcs.c` 18–20). | CONFIRMED |
| 2.6 | `src/fundamental/string-util-fundamental.h` 46, 72–74, 51–56 | `#define streq(a,b) (strcmp((a),(b)) == 0)`; `streq_ptr` → `strcmp_ptr` → `strcmp` | Equality helpers are `strcmp`-based. The libc implementation of `strcmp` is not source-inspected; that it is a byte comparison is a standard-library deduction, not a source finding here. | CONFIRMED for the systemd code; libc NOT INSPECTED |

### Area 3 — Unit-file lookup

| # | File / symbol / lines | Excerpt | Behavior | Status |
|---|---|---|---|---|
| 3.1 | `src/shared/unit-file.c` 366 `unit_file_build_name_map`; ~520–565 | `hashmap_contains(ids, de->d_name)`; `strdup(de->d_name)`; `hashmap_ensure_put(&ids, &string_hash_ops_free_free, key, dst)` | The unit-file name map is keyed by the directory-entry name as returned by the filesystem (`d_name`), with `string_hash_ops_*` (strcmp). Case is preserved; no canonicalization found in this function. | CONFIRMED |
| 3.2 | `unit-file.c` 144–190 `unit_ids_map_get` | `hashmap_get(unit_ids_map, id ?: unit_name)` | Lookup by exact key; template fallback only via `unit_name_template` (Area 4). | CONFIRMED |
| 3.3 | `unit-file.c` 745–820 `unit_file_find_fragment` | `unit_ids_map_get(unit_ids_map, unit_name, &fragment)`; `!streq(fragment_basename, unit_name)` | Fragment lookup is by exact name; basename comparison is `streq`. | CONFIRMED |
| 3.4 | Underlying filesystem behavior (whether a directory is case-insensitive/casefolded) | not systemd source | Determined by the filesystem/kernel, not by systemd source. systemd's map is keyed by names as returned by `readdir`. Whether the relevant Lab directories (e.g. transient/persistent unit directories) are case-sensitive was NOT inspected (excluded by task). | NOT VERIFIED |

### Area 4 — Aliases and templates

| # | File / symbol / lines | Excerpt | Behavior | Status |
|---|---|---|---|---|
| 4.1 | `unit-name.c` 497–520 `unit_name_template` | `a = p - f; … strcpy(mempcpy(s, f, a + 1), e);` | Template name is built by byte copy of prefix and suffix; no case change. | CONFIRMED |
| 4.2 | `unit-name.c` 452–495 `unit_name_replace_instance_full` | `unit_instance_is_valid(instance)` (`in_charset(i, "@" VALID_CHARS)`, lines 99–106); `strcpy(stpcpy(stpncpy(s, original, pl), instance), suffix)` | Instance is validated by charset only and copied unchanged. | CONFIRMED |
| 4.3 | `unit.c` 236–249 (`unit_add_name`) | template + `u->instance` → `unit_name_replace_instance` | Alias instance extraction/expansion does not alter case. | CONFIRMED |
| 4.4 | `src/shared/install.c` 573, 853, 868, 925, 934 | `streq(a_name, b_name)`, `streq(name, i->name)`, `streq(de->d_name, info->name)`, `streq(template, info->name)` | Install-time alias/name comparisons use exact string equality (only grep-located lines were read; the whole file was not read). | CONFIRMED for listed lines; remainder of `install.c` NOT VERIFIED |
| 4.5 | `unit.c` aliases `Set` ops (lines 346, 351) | `set_get(u->aliases, (char*) name)` | Same string ops as 2.5. | CONFIRMED |

### Area 5 — D-Bus / API boundaries

| # | File / symbol / lines | Excerpt | Behavior | Status |
|---|---|---|---|---|
| 5.1 | `src/core/dbus-manager.c` 487–515 `bus_get_unit_by_name`; 549–568 `method_get_unit` | `u = manager_get_unit(m, name);` | `GetUnit` resolves with the exact manager lookup (2.3); no name transformation. | CONFIRMED |
| 5.2 | `dbus-manager.c` 518–529 `bus_load_unit_by_name`; 726–745 `method_load_unit`; `manager.c` 2384–2470 `manager_load_unit_prepare` | `unit_name_is_valid(name, UNIT_NAME_PLAIN\|UNIT_NAME_INSTANCE)`; `manager_get_unit(m, name)`; `unit_add_name(unit, name)` | `LoadUnit` validates charset/shape (no normalization), looks up exactly, then adds the name as given. | CONFIRMED |
| 5.3 | `src/basic/unit-def.c` 11–37 `unit_dbus_path_from_name`/`unit_name_from_dbus_path`; `src/basic/bus-label.c` 10–42, 45+ | `!ascii_isalpha(*f) && !(f > s && ascii_isdigit(*f))` → `_xx` escape; else byte copied | D-Bus object path escaping preserves ASCII letters unchanged (both cases); other bytes become `_` + two lowercase hex digits. Whether the D-Bus object-path namespace itself is case-sensitive is a D-Bus specification matter and is NOT established here. | CONFIRMED (systemd code); D-Bus spec NOT VERIFIED |
| 5.4 | `src/shared/bus-unit-util.c` 3022–3038 `unit_info_compare` | `strcasecmp(a->id, b->id)` | Case-insensitive comparison exists, but in a sort comparator for client-side listing order (`UnitInfo`); not an identity lookup. It shows that systemd contains case-folding code elsewhere, which is why the identity paths were checked individually. | CONFIRMED |

### Area 6 — Escaping / unescaping

| # | File / symbol / lines | Excerpt | Behavior | Status |
|---|---|---|---|---|
| 6.1 | `unit-name.c` 301–342 `do_escape`, `do_escape_char`, `unit_name_escape` | `IN_SET(*f, '-', '\\') \|\| !strchr(VALID_CHARS, *f)` → `\xNN`; else byte copied; `/` → `-` | ASCII letters of both cases pass through unchanged; `-` becomes `\x2d` (consistent with the Draft 0.2 supplement); lower-case hex digits via `hexchar` (`hexdecoct.c` 35–39, table `0123456789abcdef`). | CONFIRMED |
| 6.2 | `unit-name.c` 344–378 `unit_name_unescape`; `hexdecoct.c` 41–53 `unhexchar` | `unhexchar` accepts `0-9a-fA-F` | Unescape accepts upper- and lower-case hex digits in `\xNN`, so distinct escaped spellings (`\x2D` vs `\x2d`) decode to the same byte. This concerns the escape syntax, not unit identity: the escaped string is the name that is looked up, and the manager compares it by `strcmp` (Area 2). | CONFIRMED |
| 6.3 | `systemd-escape` tool vs manager identity | — | The escape tool operates on `unit_name_escape`/`unescape`; it does not take part in manager identity comparison. The two are not equated in this analysis. | CONFIRMED (scope statement) |

### Area 7 — Existing source tests (documentary, NOT executed)

| # | File / test / lines | Observation | Status |
|---|---|---|---|
| 7.1 | `src/test/test-unit-name.c` 44 `TEST(unit_name_is_valid)` | Validity cases all use lower-case ASCII names (`foo.service`, `foo@bar.service`, …) plus `_strange::::.service`. | CONFIRMED (documentary) |
| 7.2 | `test-unit-name.c` 512–520 `TEST(unit_name_build)` | `unit_name_build("fo0-stUff_b", "bar", ".mount")` → `"fo0-stUff_b@bar.mount"`; mixed-case prefix preserved. | CONFIRMED (documentary) |
| 7.3 | `test-unit-name.c` 601–620 `TEST(unit_name_to_instance)` | `"fo0-stUff_b@b.service"` → instance `"b"`; mixed-case prefix accepted. | CONFIRMED (documentary) |
| 7.4 | `test-unit-name.c` 633–639 `TEST(unit_name_escape)` | `"ab+-c.a/bc@foo.service"` → `"ab\\x2b\\x2dc.a-bc\\x40foo.service"`. | CONFIRMED (documentary) |
| 7.5 | `src/test/test-unit-file.c` 19, 36, 159 (`unit_validate_alias_symlink_and_warn`, `unit_file_build_name_map`, `unit_file_remove_from_name_map`) | Name-map tests; the author found no test in the examined test files that asserts that two names differing only by ASCII case are distinct (or colliding) units. The search was limited to the files listed in §2 and to the author's pattern greps; the full upstream test suite was not searched. | NOT VERIFIED (absence of such a test is not established repository-wide) |

## 4. Upstream versus Ubuntu

- Upstream v259.5 findings: §3 above.
- Ubuntu `259.5-0ubuntu3.4`: the source package and its patch set could not be retrieved from the author's sandbox (see §2). Whether any Ubuntu/Debian patch touches `unit-name.c`, `hash-funcs`, `manager.c`, `unit.c`, `unit-file.c`, `dbus-manager.c` or `install.c` is NOT VERIFIED. The package revision `-0ubuntu3.4` indicates distribution-specific changes exist on top of upstream 259.5 but their content is unexamined. No claim about the installed binary is made from upstream alone.

## 5. Direct findings, deductions, unresolved

**Direct findings (upstream v259.5):** (a) valid-character set contains both ASCII cases and validation does not modify names (1.1, 1.2); (b) manager unit table uses `string_hash_ops` = siphash over raw bytes + `strcmp` (2.1, 2.2); (c) `manager_get_unit`, `unit_has_name`, `unit_add_name` use exact lookups (2.3, 2.4); (d) unit-file name map is keyed by `d_name` with the same ops (3.1–3.3); (e) template/instance functions copy bytes (4.1, 4.2); (f) D-Bus `GetUnit`/`LoadUnit` use exact lookup, D-Bus path escaping preserves ASCII letters (5.1–5.3); (g) `systemd-escape` functions preserve ASCII case (6.1); (h) the only case-insensitive comparison found in the inspected files is a display sort (5.4).

**Deductions:** within the inspected upstream v259.5 paths, `Example.service` and `example.service` are different manager keys and different name-map keys; no normalization or collision was found. A `CASE-SENSITIVE` conclusion requires evidence covering both manager identity comparison (Area 2) and unit-file lookup (Area 3): both are covered for upstream.

**Unresolved:** Ubuntu patches (§4); libc `strcmp` not source-inspected; filesystem case behavior of the relevant unit directories (3.4); D-Bus specification-level path case-sensitivity (5.3); remainder of `install.c`; repository-wide tests (7.5); behavior of transient-unit creation (`StartTransientUnit`) path was not separately inspected; runtime behavior is NOT VERIFIED (nothing was executed).

## 6. Exact answer

**Question:** Can two unit names differing only by ASCII letter case represent distinct systemd unit identities in the installed systemd 259.5 environment, without case normalization or collision?

**Answer:** In the upstream systemd v259.5 source (commit `b3d8fc43e9cb531d958c17ef2cd93b374bc14e8a`), yes for the inspected manager identity and unit-file name-map paths: both use byte-exact `strcmp` keys and no case normalization was found. For the installed environment (`259.5-0ubuntu3.4`) this CANNOT be established from accessible source: the Ubuntu source package and patch set were not accessible, so Ubuntu package behavior is NOT VERIFIED. Filesystem-level behavior of the actual unit directories is also NOT VERIFIED.

## 7. Non-authorization statement

This draft is documentary only. It does not select a prefix, suffix, encoding, delimiter or unit mechanism (static/template/transient); does not resolve Option B; does not change any accepted decision or gate (G0, G0-VAL-E2, E2-D04, D-02.A–C, D-01, D-03, D6.6b, HD-E2-01…08, G-D, G-E, G-F remain as recorded); does not authorize implementation, production, commit, push, or any Lab/Ledger/DB operation; does not approve Feasibility Draft 0.2 or the Supplement beyond their recorded status; and proposes no workaround.

## 8. Exclusions confirmation

No enumeration/inspection of loaded units, journals or runtime state; no unit activation/start/stop/reload/modification; no DB/Ledger/application data access; no modification of source/config/permissions; no package installation or systemd build; no tests or executable experiments run. The only network operation was a shallow `git clone` of the upstream repository into the author's own sandbox plus three refused HTTP requests for Ubuntu source metadata.