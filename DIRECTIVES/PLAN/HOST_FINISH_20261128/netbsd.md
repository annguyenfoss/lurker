# Goal: finish the remaining Lurker work on NetBSD

## 1. Context and goal

You are an independent Codex instance assigned only to **NetBSD**, inventory
key **netbsd**. The user will give you this file and ask you to carry it out. Start
from this prompt; no parent Codex, subagent, other chat or live coordinator is
required. Do not spawn agents. Complete the retained tasks below, validate the
actual product behavior and commit the results/report. Continue independent work
when a shared dependency is blocked; do not stop at proposing another plan.

Lurker provides a CLI and Slint desktop on the same lurker-core; the desktop uses
lurker-helper, never shells out to the CLI. It wraps OS-native encryption,
formatting and mount/unmount facilities. Independent eligible encryption engines
are packaged privately; filesystem tools/drivers and FUSE are installed on the
host, not bundled. Prefer minimal native integration and existing OS mechanisms.
Use only free/open-source, freeware, OS-provided or eligible source-built solutions
that are maintained or mature/stable. No paid-only/trial products, VM/microVM/WSL
or network-mount compatibility workaround. A native userspace external driver is
not a VM, but its actual source/provenance and transport must qualify.

This goal finishes the latest assessed backlog, not a new full-matrix restart.
There are **7 retained pairs** and **3 FINISHED pairs** on this host.
The full round contains 45 retained pairs and 65 FINISHED pairs. Last consolidated
assessment: commit 56587611dfe5f10a61f552d515701d29e43131f1, dated 2026-11-28.
Old observations are starting evidence, not proof of current host state.

**Filesystem support scores are FINAL capability ceilings. Never raise or lower
them. Only Completion changes.** A final support 2/5, 3/5 or 4/5 can reach FINISHED;
there is no requirement to chase support 5/5. Previously FINISHED scope stays
closed; an unlocated old receipt or a different interpretation does not reopen it.
Completion 5/5 means only documentation/reporting remains, with NO code, engineering
or live cases left, queued or running. FINISHED also requires that closeout done.
Use 4/5 minor, 3/5 substantial, 2/5 major work, with a concrete judgement.

| Filesystem | Starting Completion | Final filesystem support | Your scope |
| --- | --- | --- | --- |
| ext4 | 4/5 | 4/5 | Finish the retained tasks below |
| btrfs | FINISHED | 0/5 | Preserve closed scope |
| xfs | FINISHED | 0/5 | Preserve closed scope |
| apfs | FINISHED | 0/5 | Preserve closed scope |
| ufs1 | 4/5 | 4/5 | Finish the retained tasks below |
| ufs2 | 4/5 | 4/5 | Finish the retained tasks below |
| hammer2 | 4/5 | 4/5 | Finish the retained tasks below |
| ntfs | 4/5 | 4/5 | Finish the retained tasks below |
| exfat | 4/5 | 4/5 | Finish the retained tasks below |
| zfs | 4/5 | 3/5 | Finish the retained tasks below |

## 2. Prerequisites, tools and host access

- Canonical repository and historical evidence: `/home/adjutant/workspace/engineering/adjutant/lurker`.
- Your SSH target: `adjutant@netbsd-core-01`; expected NetBSD/amd64.
  Resolve the actual inventory in scripts/remote-test/hosts.json. Use existing SSH
  configuration/agent/authorized keys. Buran permits scoped passwordless sudo;
  VM sudo credentials were supplied separately by the user, not in this tracked
  plan. Discover existing authorized root-key/sudo -n access before asking for
  credentials. If access actually fails for missing credentials, request secure
  user input in THIS instance; never put secrets in argv, commits or logs.
- Your dedicated local editing worktree:
  `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-netbsd`;
  branch `host-finish-20261128-netbsd`. Inspect canonical HEAD/status/index first.
  Select the last committed handoff revision using
  `git -C /home/adjutant/workspace/engineering/adjutant/lurker log -1 --format=%H -- DIRECTIVES/PLAN/HOST_FINISH_20261128`;
  record its full SHA and confirm it contains this goal prompt and all host plans.
  Create that worktree/branch with git worktree add -b at that revision. If already
  present, inspect its owner/checkpoint/status and RESUME safely. Never delete,
  reset or reuse another instance's worktree. Make all edits/commits and runner
  dispatch from your own worktree; do not edit the canonical shared checkout.
- Ignored historical target/ evidence does not appear in a new worktree. Read
  historical target/goal-validation/ and target/remote-test/ paths relative to the
  CANONICAL repository above; read tracked code from your own worktree. Missing
  target/ files in your new worktree are not missing historical evidence.
- Read before changes: AGENTS.md; DIRECTIVES/LLM/CODEBASE.md, DEVELOPMENT.md,
  FILESYSTEM_QUALIFICATION.md and relevant ENCRYPTION.md; then
  DIRECTIVES/PLAN/KERNEL_SCOPE_RECONCILIATION_20261128.md and relevant portions of
  CROSS_PLATFORMS.md. Support baseline: LAST_STATUS_BEFORE_GOL_CRASH.md under
  DIRECTIVES/PLAN/. Latest pair reports and exact evidence pointers follow below.
  Read docs/remote-testing.md and relevant native/build/package docs before using
  their scripts. Current user/native-round rules override old roadmap text;
  specifically old FUSE-T SMB recommendations do not qualify a network route.
- Build and run ALL engineering tests remotely on your assigned host, not the
  local workstation. Reuse existing uv/rustup/nvm toolchains and valid caches;
  honor approved BSD package exceptions. Use argv-safe subprocesses, bounded
  timeouts and explicit /bin/sh for BSD scripts. Never elevate user-writable
  executable paths or ancestors. CLI and helper must come from an identified
  administrator-controlled package/prefix for privileged installed tests.
- Before host mutation, reconcile actual job/runner locks, PID birth/boot, mounts,
  sessions, mapped/loop/vnd/md devices, physical-disk serials, hooks and retained
  failed fixtures. Obtain exclusive host ownership; never run two controllers
  against this host. An old PID/running label or retained mount is not sufficient
  evidence of a running job or permission to clean it up.
- Measure RAM/swap and space on /, /tmp, fixtures, Cargo target/cache and native
  cache. Check peak link/archive/storage use. Use at most two Cargo workers at
  first and at most two heavy host jobs concurrently across instances, using
  existing local flock/runner locks and durable peer status to schedule slots.
  Do not build a scheduler or lower safety floors to bypass resource preflight.
  Reuse/provision owned build storage rather than filling the system disk.
- Inspect prior maintenance receipts; complete genuinely pending authorized
  OS/driver/tool updates and missing dependencies in a recorded maintenance
  window before freezing a candidate. Preserve required qualified module/kernel
  cohorts. Dedicated VM orderly reboot is allowed with owned job/storage state
  saved. **NEVER reboot or shut down Buran**, including updates; report any
  reboot-dependent macOS maintenance pending.

### Working independently without conflicting with other instances

Use existing runner host locks plus a small owner/checkpoint record before custom
SSH jobs. Keep one JSON status file per host at the shared absolute directory
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/coordination/`.
Only write `netbsd.json`; read peer files. Include session identity, host/worktree,
branch/full SHAs, current tags, actual jobs/run IDs, locks/retained fixtures,
absolute evidence paths, dependency requests, next action and terminal state.
Write via temporary sibling plus atomic rename; no passwords. Claim your host
with atomic mkdir `claims/netbsd` there, recording owner identity. An existing claim
requires safe resume or verified terminal handover, never removal by age alone.
Release only your own claim after jobs/resources are accounted for. Do not replace
native runner locks with this record or build a coordination service/framework.

Shared behavior has one owner: openSUSE for NEW Linux NTFS code if needed; Fedora
for shared Linux UFS2 diagnosis/remedy; FreeBSD for common native/lkl contracts and
shared BSD/Cryptomator lifecycle changes; macOS for Darwin integration; DragonFly
for its userspace directory port; NetBSD for its retained fixture/configuration.
Each host owns its local report/recipes. For overlapping folder.rs, bsd.rs,
model/helper/API, shared builders/stagers or docs, record the precise path/hunk
request in your status and obtain agreement from the relevant behavior owner.
Other instances read/respond through their own status files; no messaging API or
shared chat is assumed. Continue unblocked tasks if a peer has not launched.
The existing committed NTFS fix needs no new ownership grant just to consume it.

Publish ready fixes as full commit SHA, prerequisites, branch, affected paths and
check/evidence IDs. Consumers review and cherry-pick only needed named commits
into their own worktree, record resulting SHA and validate their own target.
Never consume an uncommitted overlay, merge another branch wholesale or infer a
local installed pass from another host's result. Resolve conflicts without
resetting/discarding either input. Final cross-host merge/release is a later user
or designated integration step; your job is a qualified committed host branch.

FreeBSD only: you may copy the preserved phase-A guardian-service.h,
guardian-platform.h and tests/guardian-service-control.c from canonical
native/freebsd/lkl/ into your worktree AFTER capturing original hashes, comparing
the retained manifest and reviewing the actual diff. Keep canonical originals
unchanged. Reconcile mismatches before adoption; other dirty/untracked source is
not automatically yours. Cut BSD kernel WIP stays historical.

## 3. Carry out this host's remaining work

1. First check that each route can use available documented/upstream facilities
   with minimal integration. If it needs invented kernel behavior or a large
   bespoke replacement system, apply the special notes below before developing
   it. Record current source/package/component/driver/kernel/toolchain identities,
   actual resources, preflight inventory and pending maintenance. Assemble a
   case ledger from the exact tags below: filesystem, backend, inner-vs-backing,
   container/device, frontend, caller, prerequisite/cohort, expected result and
   prior receipt. Mark carry-forward, to-run, blocked, settled limitation or N/A
   explicitly. Do not invent a whole backend Cartesian product.
2. Follow the ordered host sequence below. Reuse prior qualified components where
   exact inputs match. Group compatible findings/fixes so one native build can
   validate multiple cases. Preserve failed originals and diagnose on disposable
   copies. Compare unmodified pinned upstream under equivalent native transport,
   workload and privilege before assigning upstream cause or a shared limitation.
3. Commit each ready atomic change immediately. Freeze source before dispatch,
   build/stage the affected candidate once per target/input set, and record package,
   CLI/helper/desktop/engine/prerequisite hashes. Do not relabel older receipts as
   a pass for newer inputs. A development binary, compile or native-tool control
   does not qualify the installed product.
4. Complete affected native tests, package/install and actual CLI/helper/desktop
   paths, final validation, committed findings and report. Keep independent work
   moving while another tag waits on shared code or resources.

### Execution sequence: fixture ownership before idle-gated supplements

Last state: NetBSD 11.1, installed 8e09ac8. A real retained encrypted ZFS fixture
was ONLINE and error-free, not an active job and not disposable stale state:
pool lurker_1524-1795774893237520885-5, GUID 4204438331015295971,
mount /tmp/lurker-zfs-cgd-sd-20261127, cgd0 -> vnd0d, import alias /dev/cgd0a,
source inode 203920. These are historical expected identities: STOP the
continuation if live identity differs; investigate before adapting it. Seven
other CGD and three vnode units were unused. Both shutdown hooks were absent.
No independent agent may export/detach/overwrite this fixture to pass idle gates.

1. Read netbsd/zfs.md and its raw receipts first. The old controller rejected a
   literal-vdev spelling before payload/export; core deliberately canonicalizes
   a private alias. It is a harness guard mismatch, not proved pool I/O failure.
   Review exact v4 controller/worker under private evidence root
   target/goal-validation/native-fresh-20261127/hosts/netbsd/build/zfs-cgd-shutdown-config-proof/:
   phase-A-resume-v4.py hash 7daee841799eacee0127767990a6fdfc2cb520965a3d27ccbbd949a7dc8d4590;
   export-cgd-worker-v4-alias.py hash 8d96d3b36ff10cec63324b0050c27f64a6d7cfde9cf6c8419cc7f9d4094b9774.
   Review commit 69c38b8e93b14aebddc5452eb151a0d7b4db8215 records review only.
   Corrected files were absent remotely, so transfer only after local/remote
   hash and exact owned-fixture preflight. Do not rerun phase-A creation over it.
2. Run reviewed same-fixture continuation with actual core registry flock,
   source/mapped/alias identity, UID/EUID1300 payload/deletion/reopen/append,
   busy-export behavior and fourteen identity mismatch controls. The ten old
   no-storage guardian controls do not cover these real cases. Require owned
   authenticated export, normal CLI cleanup and inventory reconciliation.
3. Qualify the retained fresh encrypted-CGD configured shutdown batch AFTER
   phase-A continuation passes. Documented /etc/rc.shutdown.final native hook
   already worked on an unencrypted file vdev; bind it to exact pool and CGD/vnd
   ownership, preserve mandatory .cgdparams and recovery metadata, then ordinary
   shutdown/reboot. Inspect exported pool labels BEFORE import, normal nonforced
   CLI reopen, hash/append/reopen. Remove ONLY the exact owned temporary hook
   and restore its original absence/configuration. Direct reboot/halt/crash may
   bypass the hook; failure cannot veto stock shutdown. No host-ID kernel repair.
4. Once the owning continuation restores the all-maps-idle precondition, run the
   six small filesystem supplements in one serial host window: ext4/UFS1/UFS2/
   HAMMER2/NTFS each retained CGD/native plus CryFS backing deletion scopes;
   exFAT's usable CGD route only. Enumerate exact cases from per-pair reports.
   Require synced unlink/rmdir, actual absence after normal reopen, baseline
   protected hashes and caller identity. Use existing reviewed controller and
   installed candidate when unchanged; no new backend, kernel or driver build.
5. Correct finite stale ledger/source/package/engine/receipt pointers to actual
   8e09ac8 inputs and later continuation identities. Keep old failures visible.
   Final supplement aggregate may close all six without a fresh full matrix.

Native HAMMER2 HAMMER2_WRITE=1 and NTFS kern.sbmax=4194304 are already-qualified
existing settings. Preserve recorded prerequisites (ReFUSE/puffs/perfuse contracts)
and restore any scoped config after tests. ReFUSE writable mmap/SQLite WAL and
CryFS/exFAT atomic-publication limits remain settled, not new workaround work.
Native NetBSD UFS2 is not the Linux driver investigation. Cut LKL/syscall-bounds
and host-ID kernel experiments remain historical. No other NetBSD pair reopens.


### Retained work packages

#### ext4 — Completion 4/5; fixed support 4/5

Installed CGD and CryFS container/GPT payload, permissions, normal-close and representative reboot evidence pass. Two explicitly retained small mounted-deletion/absence scopes have never executed; finite stale ledger correction also remains. No ext4 implementation defect is indicated, but remaining storage work rules out5/5.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ext4.md` (commit `3ebb9f19999b47ed7c9ff4a2f92729104f9bbf13`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/netbsd/ext4/assessment.json`.

- **NETBSD-EXT4-DELETE:** Execute the two retained actual-UID1300 mounted unlink/rmdir/absence scopes on CGD ext4 and CryFS plaintext backed by ext4, with sync, normal close/reopen and protected hashes. Requires a replacement minimal ext4 container and coordinated normal resolution of the separately owned mounted ZFS review fixture before the all-maps-idle gate.
  - Complexity: Low. Bounded existing controller and identity checks; no ext4 code or kernel repair indicated. Storage execution remains unstarted and depends on the separate fixture owner restoring idle maps.
- **NETBSD-EXT4-LEDGER:** Correct stale ext4 CGD source/package/CLI/receipt pointers and CryFS engine identity in cases/applicability-final.json against installed8e receipts; consolidate eventual deletion results.
  - Complexity: Low. Known finite field/pointer replacement and receipt reconciliation, with historical identities preserved.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-device-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/namespace-supplement/frozen-plan.json`

#### ufs1 — Completion 4/5; fixed support 4/5

Installed CGD container/GPT and CryFS UFS1-backing lifecycles are proven; only the retained focused mounted deletion/absence supplement and finite stale-ledger repair remain. This includes engineering verification, so it is not 5/5.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ufs1.md` (commit `79e5a89355a96940cb95ad92f19e25ccb980ec11`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/netbsd/ufs1/assessment.json`.

- **UFS1-NAMESPACE:** Execute the UFS1 CGD and CryFS scopes of the frozen eleven-scope namespace supplement as actual UID/EUID1300: own-file unlink and own-directory rmdir, sync, absence after normal close/reopen, and unchanged protected hashes. Its all-CGD/vnd-idle preflight currently depends on separately resolving the retained ZFS fixture.
  - Complexity: Low. Finite verification on two already working native paths with a frozen controller and no demonstrated deletion failure; it needs a fresh small UFS1 fixture and scoped CryFS host prerequisites. Retained ZFS state is a sequencing dependency, not UFS1 implementation work.
- **UFS1-LEDGER:** Correct UFS1 CGD source/binary/package/receipt references and CryFS engine reference in applicability-final.json to the actual installed8e evidence, then consolidate the namespace outcome.
  - Complexity: Low. Deterministic evidence-reference correction: the reason names installed8e while CGD fields still identify dac5010; CryFS native_engine_sha256 names an earlier engine instead of the proven e1b3f3c identity.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-device-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-container-harness-inputs.json`

#### ufs2 — Completion 4/5; fixed support 4/5

Two small explicitly retained mounted deletion scopes remain unexecuted, plus finite ledger corrections; installed CGD and CryFS container/device payload/permission/normal-close qualification and representative UFS2 CGD reboot are complete. This is minor technical verification, not documentation-only 5/5.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ufs2.md` (commit `3e324f05b10202d673fc1dd67c334f4f0e2fae93`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/netbsd/ufs2/assessment.json`.

- **UFS2-DELETE:** Run the two retained UID/EUID 1300 mounted deletion/absence-after-reopen scopes on native CGD/UFS2 and CryFS plaintext over UFS2 after the separately owned ZFS fixture permits the all-maps-idle precondition; protect baseline hashes and restore scoped prerequisites.
  - Complexity: Low. Two bounded existing-operation scopes with a frozen sequential harness; no code/kernel/driver implementation is identified. Guest-idle coordination and a minimal fresh UFS2 fixture are needed.
- **UFS2-LEDGER:** Correct the UFS2 applicability/source/package/engine and receipt pointers to installed 8e09ac8 and record the supplement outcomes while preserving prior evidence identities.
  - Complexity: Low. Finite known artifact and receipt metadata corrections plus supplement indexing.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-device-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-container-harness-inputs.json`

#### hammer2 — Completion 4/5; fixed support 4/5

Minor retained live namespace qualification remains for CGD/HAMMER2 and CryFS-on-HAMMER2; concrete stale ledger provenance also needs correction. Existing payload/persistence/reboot qualification remains valid.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/hammer2.md` (commit `2ef16b32d5f03aa9e8607de25e2c16c70cd38bf4`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/netbsd/hammer2/assessment.json`.

- **HAMMER2-NAMESPACE:** Execute retained CGD/HAMMER2 and CryFS-on-HAMMER2 UID/EUID1300 unlink/rmdir/absence and normal-close/reopen proof with protected hashes/native identities. Use minimal fresh1.25GiB fixture after the separate retained ZFS fixture permits all-maps-idle preflight.
  - Complexity: Low. Two bounded scopes have prepared controller/helper and already qualified native route; careful host-state coordination remains, no new filesystem code indicated.
- **HAMMER2-LEDGER:** Correct stale HAMMER2 applicability source, CLI, engine and receipt pointers to installed8e and consolidate the eventual namespace result.
  - Complexity: Low. Finite correction of two cells and exact receipt association; documentation only.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/reboot-installed8e.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-device-matrix.py`

#### ntfs — Completion 4/5; fixed support 4/5

Installed ordinary workflows are established; explicit retained mounted deletion/reopen-absence supplement remains unexecuted, followed by finite ledger correction. Minor technical verification remains.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ntfs.md` (commit `88af783848bb59c482a47b0c80fc17c87486e4d3`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/netbsd/ntfs/assessment.json`.

- **NTFS-DELETE:** Run retained CGD NTFS and CryFS-on-NTFS actual UID/EUID1300 synced unlink/rmdir/absence plus normal reopen and protected-hash checks after coordinated all-maps-idle preflight; preserve original fixture.
  - Complexity: Low. Prepared bounded two-scope native verification using retained 256MiB NTFS fixture; current separate ZFS mapping blocks idle gate. No backend/driver implementation indicated.
- **NTFS-LEDGER:** Correct stale NTFS source/binary/engine/receipt references and link successful continuation plus eventual supplement while retaining original failures.
  - Complexity: Low. Finite manifest and evidence-pointer reconciliation.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/netbsd/ntfs/ssh-observation.txt`
- `target/goal-validation/pair-progress-20261128/netbsd/ntfs/ssh-root-observation2.txt`
- `target/goal-validation/pair-progress-20261128/netbsd/ntfs/ssh-receipts.txt`
- `target/goal-validation/pair-progress-20261128/netbsd/ntfs/ssh-raw-logs.txt`

#### exfat — Completion 4/5; fixed support 4/5

Installed CGD container/device actual-user payload and persistence passes stand; bounded live namespace deletion proof and stale ledger correction remain. More than documentation remains, so 5/5 is not justified.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/exfat.md` (commit `3a98625d195ad0683bc0c2ebface398817a5df32`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/netbsd/exfat/assessment.json`.

- **NETBSD-EXFAT-NAMESPACE:** Run retained CGD-only actual-user synced deletion/rmdir/absence and normal-reopen proof on a clone after the shared idle gate is available; preserve original payload hashes and fixtures.
  - Complexity: Low. Prepared bounded case on a working 256 MiB CGD image; no demonstrated implementation change. The separately retained ZFS fixture blocks host readiness.
- **NETBSD-EXFAT-LEDGER:** Correct stale dac5010/old engine artifact pointers in exFAT applicability entries to actual installed8e continuation/device/failure evidence; consolidate namespace result without changing support.
  - Complexity: Low. Finite evidence/artifact-reference correction; no code or host-prerequisite changes.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-cgd-container-continuation.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/exfat8e-inner-failure.tgz`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/device/final-installed8e/exfat-retained/case-evidence.tgz`

#### zfs — Completion 4/5; fixed support 3/5

Focused technical qualification remains: the reviewed alias continuation has never run, and the configured graceful reboot has only been proved on an unencrypted vdev. Existing installed CGD/ZFS creation, caller payload and normal close/reopen passes make this 4/5 rather than substantial new integration; live engineering cases prevent 5/5 or FINISHED.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/zfs.md` (commit `02c5713aca4f911604866f29ff7d40c368426504`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/netbsd/zfs/assessment.json`.

- **ZFS-ALIAS-CONTINUATION:** Execute the exact reviewed same-fixture alias continuation: actual core-flock coupling, UID/EUID 1300 payload and deletion persistence, normal CLI reopen/append, busy export, fourteen identity mismatch controls, authenticated export and ordinary CLI mapping cleanup. Preserve the current fixture until that controlled continuation is released.
  - Complexity: Medium. Bounded qualification of an existing adapter and frozen reviewed controller. The hard part is proving alias/session/native-chain agreement under the real registry lock without accidentally exporting or detaching unrelated storage; no new filesystem or kernel implementation is indicated.
- **ZFS-CGD-REBOOT:** After phase A closes successfully, complete the separately reviewed configured encrypted-CGD shutdown batch: exact identity-bound hook export, one ordinary shutdown reboot, exported-label verification before import, normal non-forced CLI reopen and payload/append verification, then matching-hook removal and terminal inventory/report reconciliation.
  - Complexity: Medium. The documented shutdown hook already passed on an unencrypted vdev. The remaining case must bind that mechanism to the real CGD/vnd chain across boot, retain credentials and recovery metadata correctly, and distinguish normal export from stale ACTIVE labels. It is a focused but privileged multi-stage persistence case.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/reboot-zfs-qualified-dac5010/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/reboot-zfs-qualified-dac5010/04-zfs-mount.log`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/zfs-shutdown-config-proof/reboot-collected/phase6-preimport.json`

## 4. Validate against this benchmark and completion bar

- Use DIRECTIVES/LLM/FILESYSTEM_QUALIFICATION.md, approved ENCRYPTION.md profiles
  and each retained case's agreed scope. Preserve closed scope and fixed support.
  Run containers before affected disposable VM-device cases. Reuse authorized
  qcow2 attachments only after verifying domain, serial, geometry and consumers;
  never assume /dev/vdb is disposable. Limited Toshiba USB samples on Buran are
  needed only if a changed retained device path requires them. No internal disks.
- Prove actual native RW mount/provider identity. Use pinned bitcoin.pdf,
  ethereum.pdf, transformer.pdf (or documented legacy lamport.pdf) and page.txt.
  Write/sync -> normal close -> reopen/verify -> append/new file -> normal
  close/reopen -> verify all five hashes. Reuse existing hashed payloads rather
  than redownloading. Run the existing mounted payload/namespace harnesses and
  reviewed host controllers, not a weaker replacement.
- For retained namespace scopes verify real caller mkdir/write/read, file and
  directory/cross-parent rename, unlink/rmdir, sync, absence after normal reopen,
  protected hashes and actual worker exits. For permissions prove caller success
  and foreign-user denial with real UID/EUID/GID, traversable ancestors and no
  extra capabilities. Metadata alone is not access evidence. Never chmod a root
  in the harness to manufacture a product pass; ordinary open preserves old
  metadata. Foreign denial at mount admission is distinct from selective DAC.
- Briefly report ownership/permissions/ACL, journal and CoW yes/no/unknown/N/A
  where relevant, reusing valid prior observations. No deep filesystem-feature
  certification. Wrong credentials, duplicate/alias, existing-destination, busy/
  failed close, recovery and persistence checks are scoped to the retained work
  and changed behavior, not a new blanket stress/fault campaign.
- VM ordinary shutdown/reboot cases require owned fixtures, pre/post boot IDs,
  recovery metadata, appropriate pre-import observations and normal nonforced
  reopen/hash checks. No forced import, repair, forced unmount or abrupt power
  cut counts as an ordinary pass. On Buran use extra normal close/reopen and mark
  OS reboot unexercised. Never claim a small configured cohort covers a broader
  failed cohort. Native/upstream, dummy-worker, staged and installed results stay
  separate; compilation alone is not storage qualification.
- For changed shared Rust/product code run cargo check --workspace and cargo
  test --workspace remotely, plus meaningful affected native/backend/build/package
  checks. For desktop-only work at least cargo test -p lurker-desktop. Record
  actual executed/pass/fail/ignored counts. Documentation-only edits need diff/
  reference review, not unnecessary rebuilds. Typical build/unit dispatch from
  your worktree: `python scripts/remote-test.py start --hosts netbsd --suite workspace`.
  Collect its RUN_ID and inspect named stages; this suite does NOT run runtime
  encryption/package qualification. Use existing reviewed --spec recipes for
  those, inspecting script flags rather than guessing commands.
- Use one exact candidate per compatible batch; record full source SHA, separate
  harness SHA, source pins/patch hashes, compiler/features/profile, host/boot,
  installed package/component hashes, command/log paths and payload digests.
  Re-run only affected changed inputs, carry valid unchanged receipts forward
  with their original identity. A donor receipt does not cover this host.

**Definition of done:** every retained tag maps to an actual completed result or
an explicitly accepted, demonstrated bounded limitation, all required affected
installed/product/frontend cases have passed, the final inventory accounts for
workers/mounts/devices/hooks/authorization/packages, and findings/evidence/report
are committed. Unknown cause, unresolved required code/test, unavailable peer or
resource exhaustion remains unfinished. Never call an agent stopping a success.
Only use Completion 5/5 when engineering is fully done and just docs remain;
FINISHED requires those docs/report finished too. Do not change filesystem support.

New private evidence:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/netbsd/`
with clear preflight/build/cases/validation/logs/checkpoints/manifests and unique
run IDs. Use remote isolated source/staging and durable cache/build storage whose
location/capacity was measured. Large logs, binaries, PDFs and failed fixtures
stay uncommitted. Track concise human results in your worktree at
`DIRECTIVES/PLAN/HOST_FINISH_20261128/results/netbsd.md`, linking decisive raw receipts.
Do not rewrite historical failures. A disconnected SSH job is unknown until its
controller/state/identity is reconciled, not a reason to restart it blindly.

At each milestone update your durable status and give this instance's user a
short factual update: host, filesystem/tags, commit/candidate/run IDs, result
counts, evidence, blocker and next step. Commit ready atomic changes promptly,
reviewing diff and index, staging only your work; never add/reset/clean/stash
others' files or amend/squash. Preserve intentionally retained failures with
owner/reason/next action. At completion return nested OS/filesystem rows with
Completion/judgement, unchanged support, closed tag->receipt mapping, limitations,
remaining work (or None), branch/commits and final report path. Do not merge to
main, push or publish without a separate instruction. Global integration is not
implied by one host's successful branch.

## Special notes for the agent

- **Do not overengineer.** Use the smallest necessary wrapper/adapter change and
  established host facilities. No generic coordinator/scheduler, new filesystem
  stack, replacement FUSE/FSKit framework or unrelated abstraction project.
- **Do not invent new kernel behavior or undertake a complex replacement-system
  development attempt.** Only existing documented guidelines, supported options
  and established mainstream/upstream patches qualify. Record exact project,
  source/version, published patch or procedure, hashes/configuration diff and
  reproducible steps before prerequisite changes. A small conventional local
  patch or a passing prototype does not make kernel invention eligible.
- This boundary includes kernel modules and embedded kernels such as LKL. Cut
  NetBSD/OpenBSD/DragonFly timer_quiesce/syscall-bounds/novel kernel repair work
  stays CUT. Preserve it as history; do not build or resume it. New eligible
  custom kernel builds remain deferred until ordinary-route assessment/reporting
  is done; reuse already-qualified cohorts where explicitly required.
- Existing retained userspace lifecycle/service work is not blanket permission
  for a new infrastructure project. First seek available documented/upstream
  facilities and minimal integration. If a route requires novel kernel behavior
  or a large bespoke replacement system, stop that branch, document the exact
  dependency/limitation and tell the user; continue other in-scope tasks. Do not
  secretly expand the goal, weaken lifecycle/privacy checks or mark it FINISHED.
- Do not invent extra features, read-only/no-mount/no-format modes, backends or
  tests to fill time. Users want create/encrypt/decrypt/format/mount/dismount RW;
  settled driver/OS limitations stay explicit. No security-flag avoidance work
  is part of this goal. No paid/trial or network/VM workaround.
- Preserve user WIP and completed results. Batch compatible builds, but commit
  small completed changes promptly. Missing receipts are not proof of regression;
  source hypotheses are not root causes; dummy/ABI controls are not product passes.
