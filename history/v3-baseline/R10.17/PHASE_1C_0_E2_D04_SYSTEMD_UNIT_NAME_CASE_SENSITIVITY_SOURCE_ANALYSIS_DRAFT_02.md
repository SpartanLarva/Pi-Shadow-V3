# PHASE 1C.0 / E2-D04 — SYSTEMD UNIT-NAME CASE-SENSITIVITY SOURCE ANALYSIS — DRAFT 0.2 (UBUNTU SOURCE-PATCH VERIFICATION)

**Status:** DRAFT 0.2 / DOCUMENTARY SOURCE ANALYSIS / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION
**Date:** 2026-12-15 (author timezone Europe/Sofia)
**Author:** Claude (technical executor); internal review by ChatGPT is not an external audit.
**Supersedes (not replaces):** Draft 0.1 `PHASE_1C_0_E2_D04_SYSTEMD_UNIT_NAME_CASE_SENSITIVITY_SOURCE_ANALYSIS_DRAFT_01.md` (SHA-256 `fc45bc00ca4e85644be284d3537d2fa4c188f83a9341239a9b91fe847b06b31c`), preserved unchanged.
**Baseline documents:** Feasibility and Constraints Draft 0.2 (`cf78dc7012f01b3bdafcfa46d92dc73889edcd3bdb4caa8fdc3cc450a2d59165`); Local Documentation Evidence Supplement Draft 0.3 (`3ffbacc56820e1609479b93a60f3bf81bb2511e3eb3fda6292ae66814e604227`).

## 1. Correction of Draft 0.1 completion metadata

Draft 0.1 was reported as 17605 B / 139 lines. Measured on the file as stored on Lab (SHA-256 above): **17605 bytes; 140 logical lines; 139 CRLF separators; no final newline.** The earlier "139 lines" figure counted separators (as `wc -l` does), not logical lines. The file content was not changed.

## 2. Scope and method

Source-only documentary follow-up. Objective: establish whether the Ubuntu source package `systemd 259.5-0ubuntu3.4` and its downstream patches modify any upstream v259.5 code path relevant to case-sensitive unit identity (Draft 0.1 §3). All retrieval and analysis took place in the executor's own sandbox; nothing was run on or read from Lab for this task except re-measuring Draft 0.1's metadata (§1) and writing this document. No package was installed, nothing was built, no test or program from the sources was executed. Patches were applied only to a throw-away copy of the extracted source tree in the sandbox.

## 3. Ubuntu source provenance

Retrieved from the Ubuntu archive pool at `https://archive.ubuntu.com/ubuntu/pool/main/s/systemd/` (HTTP 200 for each file). Launchpad hosts (`launchpad.net`, `api.launchpad.net`, `git.launchpad.net`) and `mirrors.kernel.org` were refused by the sandbox network policy (HTTP 403), so no Launchpad publishing record and no packaging-Git history were obtained.

| Artifact | Bytes | SHA-256 (computed) | Matches `.dsc` Checksums-Sha256 |
|---|---|---|---|
| `systemd_259.5-0ubuntu3.4.dsc` | 8779 | `c4c764e0b98b7840619f16f42fb8229a344bc2946bd1a74612280d5e218f8177` | n/a (the control file itself) |
| `systemd_259.5.orig.tar.gz` | 17336729 | `80ed55a8a69c4bd1fb12a36659303372b37baf9ee224ef4f032db4b748be0f76` | yes |
| `systemd_259.5-0ubuntu3.4.debian.tar.xz` | 267032 | `34048bc4b67dce61835a5a959d903f912d68bb09a93ba654e6ae33410c74aaa9` | yes |

Identity facts read from the `.dsc`: `Format: 3.0 (quilt)`, `Source: systemd`, `Version: 259.5-0ubuntu3.4`, `Standards-Version: 4.7.2`, `Vcs-Git: https://git.launchpad.net/~ubuntu-core-dev/ubuntu/+source/systemd`. The top changelog entry is `systemd (259.5-0ubuntu3.4) resolute-security; urgency=medium` (`debian/changelog` SHA-256 `707c20b17bf1ab866d910819aadd2c8c569c4484af9cc3129430e073ecd5a7f0`). The exact requested version was retrieved; no other Ubuntu revision was substituted.

Limits of this provenance: the `.dsc` OpenPGP signature was NOT verified (no Ubuntu archive/uploader keyring was available in the sandbox); the artifact hashes were checked against the `.dsc` only, and the `.dsc` against nothing independent. Whether this exact pool file is the one the Lab host's binary package was built from is NOT VERIFIED (no Launchpad build record was obtained; the installed binary was not inspected).

## 4. Upstream base comparison

| Check | Result |
|---|---|
| `systemd_259.5.orig.tar.gz` extracted tree vs upstream git tag `v259.5` (commit `b3d8fc43e9cb531d958c17ef2cd93b374bc14e8a`, clone from Draft 0.1) | `diff -rq` excluding `.git` and `test/` reported no differing files; `test/` compared excluding the two symlink-loop directories `test/integration-tests/standalone/integration-tests` and `test/testdata` (not compared; `diff` reported them as recursive loops), no differences otherwise. The 19 files of §6 were additionally compared byte for byte with `cmp`: all identical. |

So the Ubuntu orig tarball is the upstream 259.5 source for the purposes of the inspected paths, and the downstream difference is exclusively the `debian/` directory.

## 5. Downstream patch inventory

`debian/patches/series` (SHA-256 `c9bd9d230d576e986e23b2c693c9dbc5cb7243d2af13d62f691bd69f01df64b6`) lists **40** patches, no comment lines. Every patch file under `debian/patches/` is listed in `series` and every `series` entry exists (set comparison empty). Combined hash of all patch files (`sha256sum` of the sorted per-file hash list): `5918d120cf65b9554356ed45f87c14d9f018ebdb72c9a05f10e125e628a06f2a`. File paths touched were taken from each patch's `+++` headers.

### 5.1 Patches that touch a path listed in the task (or its directly related header)

| Patch (in `series`) | SHA-256 | Touched file(s) of interest | Nature of the change (from hunks) |
|---|---|---|---|
| `lp2077538/login-Add-XDG_SESSION_EXTRA_DEVICE_ACCESS-variable-for-ad.patch` | `3883d1ad2122da2564fca669f5ed5499afd0d3dff33dcdb9f0d4558f1d63adc1` | `src/core/manager.c` (hunk at line 697) | adds the string `"XDG_SESSION_EXTRA_DEVICE_ACCESS"` to a list of environment-variable names in `manager_default_environment`; unrelated to unit names |
| `lp2150773-core-Open-netfilter-socket-only-when-needed.patch` | `f65a7931446c6d57b48c1675dceb26d2300d06a80b6d2ab6fb7bac8dce6aa292` | `src/core/unit.c` (hunk at line 5297) | moves the `sd_nfnl_socket_open` call into the NFT-set loop and logs a warning; unrelated to unit names |
| `GHSA-3jgj-3phh-hx5j/core-limit-the-number-of-units-that-can-be-requested-over.patch` | `0bfb8f8721584ccf1f3890223bb5261da2bc8de205bbea09f9a7ddcea9983a1d` | `src/core/dbus-manager.c` (`method_list_units_by_names`, line ~968) | adds a size check `strv_length(units) > MAX(hashmap_size(m->units), MANAGER_MAX_NAMES / 2)` returning `LIMITS_EXCEEDED`; does not alter name comparison or lookup |
| `GHSA-3jgj-3phh-hx5j/dbus-manager-limit-the-number-of-states-patterns-per-quer.patch` | `843ae7e6a019aa4205c516ca3bece5f6ab7e311aea0d1c9c1cdf244d4e6620ea` | `src/core/dbus-manager.c` (`list_units_filtered`, `dump_impl`, `list_unit_files_by_patterns`), `src/core/manager.h` | adds count limits (`MANAGER_MAX_PATTERNS_PER_CALL`, `MANAGER_MAX_STATES_PER_CALL`); in `list_units_filtered` replaces a manager-wide SELinux check with a per-unit `mac_selinux_unit_access_check` that skips units the caller may not see. Affects listing methods only, not `GetUnit`/`LoadUnit`/`manager_get_unit` |
| `GHSA-3jgj-3phh-hx5j/dbus-limit-the-number-of-env-variables-to-something-reaso.patch` | `d685187d2d01405077a1efb237c1fd4c5bb1ecf1f0be14fc3d18b345cd88f0cc` | `src/core/dbus-manager.c` (environment methods, lines ~1906–1980) | adds `ENVIRONMENT_ASSIGNMENTS_MAX` limits on environment-variable arrays; unrelated to unit names |

### 5.2 Task-listed files with no downstream patch

No patch in `series` touches (by `+++` header): `src/basic/unit-name.c`, `src/basic/hash-funcs.c`, `src/basic/hash-funcs.h`, `src/shared/unit-file.c`, `src/shared/install.c`, `src/basic/bus-label.c`. Extra files related to the identity paths also have no patch: `src/basic/unit-name.h`, `src/basic/hashmap.c`, `src/basic/unit-def.c`, `src/basic/hexdecoct.c`, `src/basic/string-table.c`, `src/fundamental/string-util-fundamental.h`, `src/shared/bus-unit-util.c`. A text search of all patch files for these names found only `#include "string-util.h"` context/added lines inside three patches (not a modification of those files). One patch (`lp2143010_tag_kfd_accel.patch`) uses non-`a/ b/` path prefixes (`systemd-ubuntu.orig/`, `systemd-ubuntu/`) and touches `rules.d/70-uaccess.rules.in` only. A search of added lines in all patches for `strcase`, `tolower`, `toupper`, `ascii_strlower`, `ascii_tolower`, `strcaseeq`, `strncase`, `casefold`, `normaliz` found only a `path_is_normalized()` call in `CVE-2026-15059.patch` (`src/oom/oomd-manager.c`, a cgroup-path check in systemd-oomd; unrelated to unit names).

### 5.3 Remaining patches

The other 35 patches touch only unrelated files (switch-root, tests, udev rules, logind, sd-login, network generator, homed, oomd, machined, resolved, sd-json, sd-bus, ssh-proxy, ether-addr, socket-util, units, mkosi, tmpfiles). They were inventoried by touched path and none touches the identity-path files of §6.

## 6. Upstream-to-Ubuntu source comparison and patch application evidence

Procedure: the extracted `orig` tree was copied; all 40 patches were applied in `series` order with `patch -p1 --no-backup-if-mismatch` (GNU `patch`, in the sandbox). Result: **applied 40, failed 0**, no `.rej`/`.orig` files. The patched tree was compared with the upstream tag by `cmp`.

| File | identical to upstream v259.5 after patching? | SHA-256 of Ubuntu-patched file |
|---|---|---|
| `src/basic/unit-name.c` | yes | `b855761764de2d41a07e236e37c6ee44b14d8b278526599f9d35ca8356b6fe2f` |
| `src/basic/unit-name.h` | yes | `fde17000a106c91c805d1e29bee6ec111b35754b026ebead4bba2691e1dbc02a` |
| `src/basic/hash-funcs.c` | yes | `4cf31d4d35f815e250b07509bb011ab890c4404f6a915b884ce5801937f125c9` |
| `src/basic/hash-funcs.h` | yes | `c6c6368927f1849fb63c4c2675c93b1e6486c672f67e8beddb29f3d89beecdce` |
| `src/basic/hashmap.c` | yes | `6011924b60e449d2b4c4848ef14b6c0a648b46edde2440cb35276a54840fde4a` |
| `src/basic/bus-label.c` | yes | `3b5251dd4ded0853d76a002920cfee528c70e78f72801544df89a699284e11ad` |
| `src/basic/unit-def.c` | yes | `889b0f228ed404f83725e8403b8b0914b0c14592b16b8ba35fb004053cf9c9e7` |
| `src/basic/hexdecoct.c` | yes | `c772ec0d35cf4ebdc485d8b1eda9ad471f7f4356d5cedecd437bf7e159bb2f4a` |
| `src/basic/string-table.c` | yes | `e198ead0d24772b8124a762e86144b50d7d4772d8faa7c7b03deb2b5bf4783c1` |
| `src/fundamental/string-util-fundamental.h` | yes | `21fa656ab171abe3bd5bb1b275fb530b53dade8251393562d0f0675a9e359f81` |
| `src/shared/unit-file.c` | yes | `69d1724ee088330227a3ce0ac6d12b0477f9c162f08cb760565ec4f1c83ed68e` |
| `src/shared/install.c` | yes | `f11abf22e1efb5870d9377fe31fec2614e4a0ea77945f130dc51df327382c52f` |
| `src/shared/bus-unit-util.c` | yes | `0bf0b10cf5c2e704d4d281f6fe5ab8554b244c9d469259bc38267b4447ceb740` |
| `src/test/test-unit-name.c` | yes | `8da66e8000e748d376cc05d5bc21df84b7f7d4ecbe794174edce78b58e1659a3` |
| `src/test/test-unit-file.c` | yes | `c1d35b74dd15ed9f64268e20f3ed3afd3d0ee66c63daaab7071c7edf514b17bd` |
| `src/core/manager.c` | **no** (one added string, §5.1) | `070269723bab00ebc5dae048ba884718cd09e7158f78930b1e384dc96b185bb7` |
| `src/core/manager.h` | **no** (limit macros/comment, §5.1) | `d9ef6f0d929e1d86ed6ec3b795d02d49c92325a2f8d81b6a612f7fc74e47ce06` |
| `src/core/unit.c` | **no** (nft socket, §5.1) | `cb179f73bc0f79b762a8174bdd6954fb3fe5d66c6b647d3567b128ade59dc350` |
| `src/core/dbus-manager.c` | **no** (limits/SELinux in list/env methods, §5.1) | `8f071904a385c5d97eadc57bbd36a13a6bac29f4207d564503cd874a84655eb2` |

For the four files that differ, the complete `diff -u` against upstream consists only of the hunks described in §5.1. The functions that carry the identity findings of Draft 0.1 — `manager_get_unit` (`manager.c` ~2297), `manager_load_unit_prepare` (~2384), `unit_has_name` and `unit_add_name` (`unit.c` ~147, ~228), `bus_get_unit_by_name`, `bus_load_unit_by_name`, `method_get_unit`, `method_load_unit` (`dbus-manager.c` ~487–745), and the hashmap creation line `hashmap_ensure_allocated(&m->units, &string_hash_ops)` — lie outside every changed hunk (the changed `dbus-manager.c` hunks begin at original lines 968, 1265, 1281, 1448, 1890, 1921, 1957, 2178 per the diff header, i.e. after line 745; hunk contents in §5.1).

## 7. Present versus applied

- **Present:** 40 patch files, all listed in `series` (§5).
- **Applied (sandbox evidence):** all 40 applied cleanly in `series` order by `patch -p1`. This is not the build record: `dpkg-source`/quilt was not used and no build log was available, so that these 40 patches were applied in the official build is inferred from the `3.0 (quilt)` format plus `series`, not observed.
- **Other downstream modification of sources:** `debian/rules` (SHA-256 `13594a283f058f8affc1cfa8a3a324bb519b762af27d167807ccbaba46257714`) contains no `sed`/`patch` step on `src/`; its only `sed` use generates `debian/shlibs.local`; `override_dh_*` targets operate on packaging output (`debian/tmp`, `debian/systemd`). `debian/clean` lists only `__pycache__` and `shlibs.local`. `debian/extra/units-ubuntu/*` is copied into the `systemd` package as unit files (it was not inspected for names). None of these touches the inspected sources.
- **Build configuration:** `debian/rules` passes meson options (e.g. `-Dselinux=enabled`, `-Dinstall-tests`, `-Dman`, `-Dtranslations`, path options). None named in the inspected part of `rules` relates to name validation, hashing or lookup. In the inspected identity files the only preprocessor conditionals are `#if HAS_FEATURE_MEMORY_SANITIZER` (`unit-name.c` 481–484, around a `memzero` in `unit_name_replace_instance_full`) and `#if SIZEOF_DEV_T != 8` (`hash-funcs.c` 120–124, dev_t hashing); neither is in a name-comparison path. A full audit of all compile-time conditionals reachable from these paths was not performed.

## 8. Confirmed changes and explicit absence

**Confirmed (present in the patched source tree):** five patches modify `manager.c`, `manager.h`, `unit.c`, `dbus-manager.c` (§5.1); none of those hunks introduces case folding, case-insensitive comparison, name normalization, or any change to unit-name lookup, validation, hashing or escaping.

**Confirmed absence (in the patched source tree, for the inspected files):** no downstream change to `unit-name.c`, `hash-funcs.c/.h`, `unit-file.c`, `install.c`, `bus-label.c` or the related files in §5.2; no added `strcase*`/`tolower`/`toupper`/`ascii_strlower`/normalization call in any patch's added lines, other than the unrelated `path_is_normalized()` in the oomd patch.

## 9. Revised exact answer

**Question:** Can two unit names differing only by ASCII letter case represent distinct systemd unit identities in the installed systemd 259.5 environment, without case normalization or collision?

**Answer:** In the Ubuntu source for `systemd 259.5-0ubuntu3.4` as retrieved from the Ubuntu archive pool and patched in the sandbox, the manager identity paths (hash/equality of `m->units`, `unit_has_name`, `unit_add_name`), the unit-file name-map lookup, the name validation, template/instance functions, escaping, and the D-Bus `GetUnit`/`LoadUnit` paths are identical to upstream v259.5, which (Draft 0.1 §3) compares names by byte-exact `strcmp` with no case folding, so two names differing only by ASCII letter case are distinct keys without normalization or collision **in that source**. This is a statement about the source, not about the installed binary: that the installed binary was built from this source with these patches is NOT VERIFIED, and runtime behavior was not tested.

## 10. Remaining limitations (NOT VERIFIED)

1. Installed-binary behavior: no binary was inspected or run; no Launchpad build record or build log was obtained; the exact published source/build for the Lab host is not tied to the retrieved files.
2. `.dsc` OpenPGP signature not verified; Launchpad publishing record and packaging-Git history not obtained (hosts refused).
3. Patch application was reproduced with `patch -p1` in `series` order, not with `dpkg-source`/quilt as in the real build.
4. libc `strcmp`/`strcasecmp` implementations and any build-time compiler behavior were not inspected.
5. Filesystem case behavior of the actual unit directories on Lab was not inspected (excluded by task).
6. D-Bus specification-level case-sensitivity of object paths; remainder of `install.c`; `StartTransientUnit` path; repository-wide tests for case-distinct names (all as in Draft 0.1 §5) remain open.
7. Contents of `debian/extra/units-ubuntu/*` and of non-source packaging files were not examined for name-related effects.
8. Compile-time conditionals in the full dependency set of the identity paths were not exhaustively audited (§7).

## 11. Non-authorization statement

This draft is documentary only. It does not select a prefix, suffix, encoding, delimiter or unit mechanism (static/template/transient); does not resolve Option B; does not change any accepted decision or gate (G0, G0-VAL-E2, E2-D04, D-02.A–C, D-01, D-03, D6.6b, HD-E2-01…08, G-D, G-E, G-F remain as recorded); does not authorize implementation, production, commit, push, or any Lab/Ledger/DB operation; and proposes no workaround.

## 12. Exclusions confirmation

No Lab access beyond re-measuring Draft 0.1's file metadata and writing this document; no package installation; no systemd build; no test or source-program execution; no runtime inspection, unit enumeration, journal inspection, filesystem probing of unit directories, DB/Ledger access, configuration/code/permission change, production action, commit or push. Network use: HTTPS retrieval of three Ubuntu archive files plus the earlier upstream shallow clone, in the executor's sandbox; Launchpad and mirror hosts were refused.