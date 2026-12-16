# PHASE 1C-0 / E2-D04
# C1 Trusted Launch Intake — Read-Only OS Authorization Boundary Audit

**Document:** C1 OS Authorization Boundary Audit Draft 0.1  
**Date:** 2026-12-14  
**Target:** Lab `192.168.0.63` only  
**Status:** READ-ONLY INVESTIGATION — PROPOSED / NOT APPROVED  
**Implementation authorization:** NOT AUTHORIZED  
**Production authorization:** NOT AUTHORIZED  
**Author:** Claude (internal team review, not an external audit). Claude authored the earlier C1 documents this audit refines; independence is limited.

Labels: `VERIFIED ON LAB` (directly read or observed by a read-only command), `INFERENCE`, `NOT VERIFIED` (effective behavior not established without a state-changing or interactive operation; not tested), `OPEN`.

---

## 1. Executive verdict

| Area | Result |
|---|---|
| A. sudoers | `INSUFFICIENT EVIDENCE` — `/etc/sudoers` and `/etc/sudoers.d/README` are root-only (`0440`); a non-interactive `sudo` read was refused ("interactive authentication is required"); no bypass attempted |
| B. polkit | `GENERIC FACILITY ONLY` for the readable scope (distribution rules in `/usr/share/polkit-1/rules.d/`); `/etc/polkit-1/rules.d/` is not readable by `lab` (`root:polkitd 0750`), so local rules are `NOT VERIFIED` |
| C. User-level systemd | `NO RELEVANT BOUNDARY FOUND IN INSPECTED SCOPE` |
| D. D-Bus policy | `GENERIC FACILITY ONLY` |

Answers to the five task questions are in §5.

- The inspected configuration shows no identity separation between the interactive `lab` operator and a V3 launch requester. (`VERIFIED ON LAB` facts + `INFERENCE`; limited by the unreadable sudoers and local polkit rules.)
- No existing narrowly scoped principal or authorization rule for V3 was found in the readable scope. No V3-related sudoers/polkit/D-Bus/user-unit artifact exists in the readable scope.
- The earlier C1 position is **unchanged**: `MINIMAL V3 C1 CAPABILITY REQUIRED`. The previously uninspected user-level systemd and D-Bus areas were inspected and do not change it. sudoers and local polkit rules remain uninspected for lack of access.
- This is evidence collection. No requester principal, transport, process model or authorization policy is selected, and no technical finding is converted into an owner decision.

---

## 2. Host and inspection scope

- Host: Lab `192.168.0.63` as user `lab` (uid 1000) through the Lab bridge. Production `192.168.0.213` not accessed.
- Read-only means: file reads/listings, `pkaction` (action metadata only), `systemctl --user list-*` queries, `loginctl list-/show-` queries, `getent`, `grep`/`ls`/`sha256sum`. No method calls that change state, no rule or unit changes, no tests, no synthetic authorization attempts.
- One privileged-read attempt was made: `sudo -n` (non-interactive) to read sudoers. It was refused. No password was requested or supplied; interactive authentication was not bypassed.
- sudo implementation: `sudo-rs 0.2.13-0ubuntu1.3` (not classic sudo; `dpkg -S /etc/sudoers` → `sudo-common`).
- Not inspected: contents of `/etc/sudoers`, `/etc/sudoers.d/README`, `/etc/polkit-1/rules.d/*`, other users' home directories, system-level `.socket` units beyond what earlier drafts listed, root's possible user manager (none listed by `loginctl`), anything on Production, any effective-authorization behavior.

---

## 3. Evidence inventory by A–D

### A. sudoers

| Evidence | Command / path | Result | Category |
|---|---|---|---|
| File modes | `ls -la /etc/sudoers /etc/sudoers.d` | `/etc/sudoers` `-r--r----- root root 1800` (2026-01-21); `/etc/sudoers.d/` contains only `README` (`-r--r----- root root 863`, 2026-01-14) | `VERIFIED ON LAB` |
| Plain read | `cat /etc/sudoers` | `Permission denied` | `VERIFIED ON LAB` |
| Non-interactive privileged read | `sudo -n cat /etc/sudoers`, `sudo -n sh -c 'cat sudoers.d/*'`, `sudo -n -l` | each: "sudo: interactive authentication is required" | `VERIFIED ON LAB` |
| Group | `getent group sudo admin wheel` | `sudo:27:lab` only; no `admin` or `wheel` group | `VERIFIED ON LAB` |
| Other files | `/etc/sudo.conf` (4,354 B), `/etc/sudo_logsrvd.conf` (9,804 B) exist, world-readable | contents not read (not rule files) | `VERIFIED ON LAB` (existence) |

Effective meaning:
- Rule content, run-as restrictions and any V3-specific rule are `NOT VERIFIED` (unreadable).
- The refusal of `sudo -n` for these three commands shows `lab` could not obtain them without interactive authentication. It does not show what `lab` can run with authentication. (`INFERENCE`: not a proof that no NOPASSWD rule exists for other commands.)
- `lab` is a member of group `sudo` (`VERIFIED ON LAB`). Whether the shipped default (`%sudo` full-access rule) is active on this host is `NOT VERIFIED`; if it is, membership would give `lab` broad administrative authority after authentication, which would undermine requester separation (`INFERENCE`, conditional).
- Evidence concerns: authorization / privilege separation (not readable), not authentication.

### B. polkit

| Evidence | Path / command | Result | Category |
|---|---|---|---|
| Version | `pkaction --version` | 127 | `VERIFIED ON LAB` |
| `/etc/polkit-1/` | `ls -la` | `drwxr-xr-x`; `rules.d` is `drwxr-x--- root polkitd`; `ls` of `rules.d` → Permission denied | `VERIFIED ON LAB` |
| Legacy Local Authority | `/etc/polkit-1/localauthority`, `localauthority.conf.d`, `/var/lib/polkit-1` | do not exist | `VERIFIED ON LAB` |
| Distribution rules | `/usr/share/polkit-1/rules.d/` (read in full): `10-systemd-logind-root-ignore-inhibitors.rules` (`0dcb4cdb6a4b…`), `49-ubuntu-admin.rules` (`543995005caa…`), `50-default.rules` (`29f073ed9a8a…`), `empower.rules` (`d9a62ab1ec47…`), `org.freedesktop.bolt.rules` (`16da883b6ec3…`), `org.freedesktop.fwupd.rules` (`f78e67e4e002…`), `org.freedesktop.packagekit.rules` (`d22e59e890fd…`), `systemd-networkd.rules` (`f199e386a929…`) (12-hex prefixes recorded) | see below | `VERIFIED ON LAB` (content) |
| systemd actions | `pkaction \| grep systemd1` | `org.freedesktop.systemd1.manage-units`, `manage-unit-files`, `reload-daemon`, `set-environment`, `reply-password`, `bypass-dump-ratelimit` exist | `VERIFIED ON LAB` |
| `manage-units` defaults | `pkaction --action-id org.freedesktop.systemd1.manage-units --verbose` | implicit any: `auth_admin`; inactive: `auth_admin`; active: `auth_admin_keep` | `VERIFIED ON LAB` |
| `empower` group | `getent group empower` | no such group | `VERIFIED ON LAB` |

Effective meaning of the readable rules:
- `49-ubuntu-admin.rules` and `50-default.rules`: administrator authentication (`addAdminRule`) is performed by members of groups `sudo`/`admin`. `lab` is in `sudo`, so for actions requiring `auth_admin`, `lab` is an eligible administrator identity who would authenticate interactively. (`INFERENCE` from rule text; not exercised.)
- `empower.rules`: members of group `empower` are granted `YES` for any action. The group does not exist on Lab. If a group of that name were ever created, its members would be authorized for all polkit actions (`INFERENCE`; noted as a latent generic hazard, not an existing boundary).
- bolt, fwupd and packagekit rules concern unrelated actions for local active `sudo`/`wheel` members. `systemd-networkd.rules` concerns hostname/timezone actions for `systemd-network`. `10-systemd-logind…` concerns root and logind inhibitors.
- No readable rule matches `org.freedesktop.systemd1.*` or any V3 name; no rule matches a V3 user or group.
- Consequence: for `systemd1.manage-units`, the readable configuration provides the stock default (`auth_admin`/`auth_admin_keep`), i.e. generic admin-authentication behavior. Effective outcome for a given caller `NOT VERIFIED` (not tested).
- Local rules in `/etc/polkit-1/rules.d/` could add or override anything above; their content is unknown. Evidence concerns authorization, and for the readable scope only generic platform availability.

### C. User-level systemd (`lab`)

| Evidence | Command / path | Result | Category |
|---|---|---|---|
| Manager | `loginctl list-users` / `show-user lab` | one user: `1000 lab`, `State=active`, `Linger=yes`; sessions all uid 1000 | `VERIFIED ON LAB` |
| Other user managers | `loginctl list-users` | none listed | `VERIFIED ON LAB` |
| Units on disk (user dirs) | `ls` of `/etc/systemd/user`, `/usr/lib/systemd/user` (= `/lib/systemd/user`), `~/.config/systemd/user`, `~/.local/share/systemd/user`, `/run/user/1000/systemd/user`, `/run/systemd/user` | `/etc/systemd/user` holds only `*.wants` directories; `/usr/lib/systemd/user` holds distribution units (dbus, dirmngr, gpg-agent*, keyboxd, launchpadlib-cache-clean, pk-debconf-helper, snapd.session-agent, ssh-agent, systemd-*, targets/slices); `~/.config/systemd/user` exists and is **empty**; the other directories do not exist | `VERIFIED ON LAB` |
| Name search | `find` for `pishadow|v3|launch|coord|broker` under user dirs | only `launchpadlib-cache-clean.{service,timer}` (substring "launch" in a distribution unit name) and `~/.local/share/systemd/timers/stamp-pishadow-v3-exchangeinfo.timer` | `VERIFIED ON LAB` |
| Loaded by the manager | `systemctl --user list-units --all --type=service,socket,timer,path` | services: `dbus` (active/running), `dirmngr`, `gpg-agent`, `keyboxd`, `launchpadlib-cache-clean`, `pk-debconf-helper`, `snapd.session-agent`, `ssh-agent`, `xdg-user-dirs` (inactive/dead), `systemd-remount-fs` (not-found); sockets (active/listening): `dbus`, `dirmngr`, `gpg-agent{,-browser,-extra,-ssh}`, `keyboxd`, `pk-debconf-helper`, `snapd.session-agent`, `ssh-agent`, `systemd-ask-password`; timer `launchpadlib-cache-clean` active/waiting | `VERIFIED ON LAB` |
| Unit-file states | `list-unit-files` | 11 enabled, 2 disabled, 1 generated, 31 static | `VERIFIED ON LAB` |
| User sockets | `list-sockets --all` | all under `/run/user/1000/` (bus, gnupg/*, openssh_agent, pk-debconf-socket, snapd-session-agent.socket, systemd/io.systemd.AskPassword) | `VERIFIED ON LAB` |

Distinctions: on disk = the listed files; loaded = the units above; active = the "active" subset above. Individual `ExecStart`/`User`/hardening directives of the distribution units were not read in detail because none is V3-related or launcher-like (`NOT VERIFIED` for their internals; not needed for the conclusion).

Observations:
- No user unit is, or could be mistaken for, a V3 launcher or coordinator. `launchpadlib-cache-clean` is an Ubuntu cache-cleanup timer.
- `stamp-pishadow-v3-exchangeinfo.timer` (0 bytes, owner `lab`, created 2026-12-05 07:57) sits in the user timer-stamp directory. `INFERENCE`: a user-level timer with that name ran or was set up on 2026-12-05 shortly before the system-level `pishadow-v3-exchangeinfo.{service,timer}` (installed 2026-12-05 08:05). No corresponding user unit file exists now. `NOT VERIFIED` what ran.
- The `lab` user manager persists without a login (`Linger=yes`) and all its processes run as uid 1000, the same uid as the interactive operator and the inspected system-level `pishadow-*` entries. A user-level unit would therefore not create a different principal. (`INFERENCE`.)
- Evidence concerns privilege separation and platform availability.

### D. D-Bus policy

| Evidence | Path / command | Result | Category |
|---|---|---|---|
| Directories | `/etc/dbus-1/{system.d,session.d}`, `/usr/share/dbus-1/{system.d,system-services,services,session.d,interfaces}` | `/etc/dbus-1/system.d` has only `com.ubuntu.SoftwareProperties.conf`; `/etc/dbus-1/session.d` empty; `/usr/share/dbus-1/system.d` has 20 files (UnattendedUpgrade, Netplan, ModemManager1, PackageKit, PolicyKit1, UDisks2, UPower, bolt, fwupd, hostname1, locale1(+read-only), login1, network1, resolve1, systemd1, thermald, timedate1, snapd.system-services, wpa_supplicant); `/usr/share/dbus-1/session.d` has `snapd.session-services.conf` | `VERIFIED ON LAB` |
| V3 names | grep for `pishadow|v3` in policy files | none; the only files matching `org.freedesktop.systemd1|pishadow|v3` are `org.freedesktop.systemd1.conf` and `system.conf` (systemd name, not V3) | `VERIFIED ON LAB` |
| System bus | `/usr/share/dbus-1/system.conf` | `<auth>EXTERNAL</auth>` (socket-credential authentication); default policy `deny send_type="method_call"` with specific allows; socket `/run/dbus/system_bus_socket` is `srw-rw-rw- root root` (any local user can connect) | `VERIFIED ON LAB` |
| systemd1 policy | `/usr/share/dbus-1/system.d/org.freedesktop.systemd1.conf` (`42529cc9b571a23e…`) | `policy user="root"` may own the name and send to it; `policy context="default"` denies all, then allows listed members including read methods (`GetUnit*`, `ListUnits*`, `Properties.Get/GetAll`) and mutating methods (`StartUnit`, `StopUnit`, `RestartUnit`, `KillUnit`, `StartTransientUnit`, `EnableUnitFiles`, `SetEnvironment`, `Reload*`, `Reexecute`, etc.) for every user at the bus layer | `VERIFIED ON LAB` |
| Session bus | `/usr/share/dbus-1/session.conf`, `/run/user/1000/bus` | `<auth>EXTERNAL</auth>`; default policy allows `own="*"` and `send_destination="*"` (and eavesdrop); socket `/run/user/1000/bus` is `srw-rw-rw- lab lab`, reachable only through the `0700` directory `/run/user/1000` owned by `lab` | `VERIFIED ON LAB` |
| Session systemd service | `/usr/share/dbus-1/services/org.freedesktop.systemd1.service` | `Exec=/bin/false`, `User=root` (activation stub) | `VERIFIED ON LAB` |

Effective meaning:
- The bus layer authenticates peers by kernel socket credentials (`EXTERNAL`). This is a generic platform authentication primitive; it is not a V3 boundary.
- The systemd1 bus policy lets any user's call reach systemd. Whether a particular non-root call is authorized is decided by systemd (using polkit for system-manager methods) rather than by the bus policy. `INFERENCE` from the file design and the polkit `manage-units` defaults; effective behavior `NOT VERIFIED` (not tested because testing would require a state-changing call).
- The session bus policy is fully permissive among processes that can reach it, i.e. processes of `lab`. It provides no separation between the operator and any other process of `lab`.
- No bus name, interface or policy is V3-specific.
- Evidence concerns authentication (EXTERNAL) and platform availability; not V3 authorization.

---

## 4. Effective identity and authorization findings

1. One interactive human-style account, `lab` (uid 1000), exists. It owns the user manager (lingering), the session bus, the 31 inspected system-level `pishadow-*` entries (`User=lab`, earlier C1 Draft 0.2 §5) and the operator shell. (`VERIFIED ON LAB`; scope as in Draft 0.2.)
2. `lab` belongs to group `sudo`. Polkit distribution rules treat `sudo` members as administrators eligible for `auth_admin` actions. sudoers content is unreadable, so the extent of `lab`'s sudo authority is `NOT VERIFIED`.
3. No sudoers/polkit/D-Bus/user-unit artifact in the readable scope is V3-specific. No V3-related principal (user/group) exists by name pattern (earlier drafts) and none appears in the readable rules.
4. Generic OS authentication primitives exist and are in use for other services (kernel credentials via D-Bus `EXTERNAL`, polkit, sudo). They are platform availability, not an existing V3 boundary.
5. Where evidence was unreadable (sudoers content, `/etc/polkit-1/rules.d/*`), no conclusion is drawn either way.

---

## 5. C1 implications and answers

1. **Does the inspected configuration distinguish the interactive `lab` operator from a V3 launch requester?** No distinction was found. The operator, the user manager, the session bus and the inspected `pishadow-*` units share uid 1000. The sudoers and local-polkit evidence that could add a distinction was not readable. (`INFERENCE` bounded to readable scope.)
2. **Is there an existing narrowly scoped principal or authorization rule that could support C1 without introducing a new identity?** None found in the readable scope. Not established for sudoers or local polkit rules.
3. **Does any existing user-level systemd or D-Bus configuration change the earlier C1 conclusion?** No. Neither adds a V3 boundary; the session bus and user manager run under the same uid. The earlier conclusion `MINIMAL V3 C1 CAPABILITY REQUIRED` and the inference that peer UID alone cannot distinguish the intended requester from another process running as `lab` (within the inspected configuration) are unchanged and now rest on a wider inspected scope.
4. **Owner decisions still necessary before a requester principal and authorization policy can be selected** (`OPEN`, none made here): the trusted requester principal (and whether it may be the existing `lab` account); the authorization policy and mechanism family; whether administrator-capable membership (`sudo` group) is acceptable for the requester; the transport; Persistent vs On-Demand (D-02.A) and any delegated execution; relationship to D-01 (production Ledger path), D-03 (trusted writer OS principal), D-02.B and D-02.C. Evidence now better informs these in one respect: every readable layer is generic and nothing V3-specific exists to reuse.
5. **Evidence that would justify a further targeted inspection:** (a) owner-authorized read of `/etc/sudoers` and `/etc/sudoers.d/` (for example via the owner running a read-only command with administrator rights, or granting a read) to establish the effective rules for `lab`; (b) the same for `/etc/polkit-1/rules.d/` local rules; (c) if a candidate mechanism is later proposed, a targeted review of its specific unit/policy artifacts before any test. No further inspection is justified by the evidence already collected for V3-specific artifacts, because none were found.

---

## 6. Unresolved owner decisions

All remain `OPEN`; none is taken or implied: requester principal; authorization policy; transport; process model; Persistent vs On-Demand (D-02.A); delegated execution; D-01; D-03; D-02.B; D-02.C; whether to allow privileged reads of sudoers/polkit local rules for a follow-up. Accepted decisions and gates are preserved unchanged: HD-E2-09; ABORT-02 (responsibility boundary only); UNIT-IDENTITY-03 Option A; UNIT-SCOPE-05 Option B; ORDER-04 Option A (event order only); OS-level Access Ledger sole-writer requirement; `recover_uncertain()` same-writer responsibility; UID-pool authority scope; E2 read-only. Statuses: E2-D04 OPEN; G0-VAL-E2 OPEN; G0 OPEN; D6.6b NOT APPROVED; Implementation NOT AUTHORIZED; Production NOT APPROVED; Pre-start Ledger append NOT AUTHORIZED; Broker Draft 0.6 §3 NOT ADOPTED. The two documentary classification discrepancies (Access Ledger single launch-authorization source; wider E2 design vs ORDER-04 gate) remain preserved and unresolved.

---

## 7. Limitations and non-authorization

- Findings come from read-only commands on 2026-12-14 on Lab only. Absence statements apply to the listed paths and name patterns, not host-wide.
- Not read: sudoers, local polkit rules, internals of distribution user units, system-level units beyond earlier drafts. No effective authorization was tested; every "effective" statement is `INFERENCE` or `NOT VERIFIED`.
- `systemctl --user list-*`, `loginctl list-/show-` and `pkaction` are query commands; they were judged read-only. They talk to the user manager, login manager and polkit metadata respectively and change no configuration. The user manager is lingering and was already running.
- File hashes recorded as 12–16 hex prefixes where full hashes were not computed; full hashes were not needed for the conclusions.
- This audit does not select a requester principal, transport, process model or authorization policy, does not authorize implementation or production use, and does not update Master R10.13 or any authority document. No system or repository state was modified; no code, test, DB, Ledger or UID-pool access.

**Document status:** PROPOSED / NOT APPROVED — read-only evidence record. Not an owner decision.