# Goal: complete the assigned FreeBSD filesystem tasks

## 1. Context, already completed work and exact scope

You are an independent Codex instance assigned to **FreeBSD** on inventory
key **freebsd**. Read this file and carry it out. No parent session, subagents,
shared chat or live coordinator is required. Do not spawn agents.

**Your filesystem scope is exactly: ext4, btrfs, xfs, ufs1, ufs2, hammer2, ntfs, exfat, zfs.** For each filesystem below,
**Already done** identifies established work to reuse; **Remaining tasks** is the
work you must execute. Do not restart completed work, implement an entire
filesystem again or add a new OS/filesystem/backend campaign. If genuinely new
scope becomes necessary, ask the user before doing that additional work.

Lurker is an encryption wrapper over native OS facilities. CLI and Slint desktop
share lurker-core; desktop invokes its internal helper, never the CLI. Wrap normal
OS format/mount/unmount and native crypto facilities. Package eligible independent
encryption engines privately; keep filesystem tools/drivers and FUSE external.
Use maintained/mature free/open-source, freeware, OS-provided or eligible
source-built solutions. Paid-only/trial products and VM/microVM/WSL/network-mount
compatibility routes do not qualify. Prefer minimal integration and documented
upstream/mainstream facilities. Do not invent encryption or kernel primitives.

Existing observations below come from the 2026-11-28 pair assessments, consolidated
in commit 56587611dfe5f10a61f552d515701d29e43131f1. They are historical input, not
proof of current host state. Validate current prerequisites and actual artifacts
before relying on prior receipts. This execution prompt uses facts and task lists,
not completion or capability scoring.

## 2. Prerequisites, tools and host access

- Canonical repository and historical evidence: `/home/adjutant/workspace/engineering/adjutant/lurker`.
- Your SSH target: `adjutant@freebsd-core-01`; expected FreeBSD/amd64.
  Connect with `ssh adjutant@freebsd-core-01` using the existing SSH configuration/keys.
  This is a test/build host for development. The user authorizes sudo freely to
  root whenever needed for the assigned work, without a password, on all ten VMs
  and Buran. Use `sudo -n` (or `sudo -n -i` for a root shell); no sudo password or
  separate credential handoff is needed. This current instruction supersedes older
  notes that say the VMs need a sudo password. Resolve host details through
  scripts/remote-test/hosts.json. Report an actual access/configuration failure
  if observed; do not ask for a password based on historical notes.
- Your dedicated local editing worktree:
  `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-freebsd`;
  branch `host-finish-20261128-freebsd`. Inspect canonical HEAD/status/index first.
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
  CROSS_PLATFORMS.md. Existing findings are in the pair reports and evidence pointers below.
  Do not import historical roadmap tasks into this assignment.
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
  existing local flock/runner resource locks to limit heavy-job concurrency.
  Do not build a scheduler or lower safety floors to bypass resource preflight.
  Reuse/provision owned build storage rather than filling the system disk.
- Inspect prior maintenance receipts; complete genuinely pending authorized
  OS/driver/tool updates and missing dependencies in a recorded maintenance
  window before freezing a candidate. Preserve required qualified module/kernel
  cohorts. Dedicated VM orderly reboot is allowed with owned job/storage state
  saved. **NEVER reboot or shut down Buran**, including updates; report any
  reboot-dependent macOS maintenance pending.

### Independent implementation authority and branch isolation

**You are authorized to diagnose, implement eligible repairs, build and validate
ALL listed tasks for this host in your own branch.** This includes necessary
shared-core, helper, userspace driver, native integration, builder and package
changes directly required by those tasks. You do not need another OS instance's
fix, agreement, approval or an ownership transfer. Do not wait for Fedora,
openSUSE, FreeBSD or any other instance to start or finish. This rule supersedes
older handoffs/assessment wording that assigns a shared repair to another host,
forbids independent patches or calls the listed investigation separately authorized.

Keep all edits/commits in your dedicated worktree/branch. Never modify another
instance's checkout, source overlays, host, cache job or fixtures. Use existing
runner/host locks to avoid concurrent use of THIS host, verify stale owners before
resuming, and preserve unrelated canonical WIP. These are resource protections,
not a requirement to ask another instance for permission to implement your tasks.
Do not edit the canonical shared checkout or merge to main independently.

Reusing another branch's ready committed repair is OPTIONAL. If useful and already
available, inspect its exact diff/prerequisite SHAs and cherry-pick the needed
commits into your own branch, then validate your own host/artifacts. If absent,
incomplete or unsuitable, perform your own bounded diagnosis and eligible fix.
Prefer the existing shared implementation and minimal adapters over copying whole
workflows. Independent branches may contain overlapping candidate fixes; record
exact commits and affected paths for later integration rather than blocking work
or resolving another branch's code prematurely. Do not claim another host's pass
as your own or test/mutate a different host under this assignment.

Keep a small checkpoint with your branch, source/candidate hashes, actual jobs,
retained fixtures, task results and evidence paths in your own host evidence
folder. No cross-instance approval board, request/reply exchange or status polling
is required. Final cross-host merge/conflict resolution and integrated release
validation are later work, not a prerequisite to completing this host branch.
Ask the user only for genuinely new scope, a real ambiguous requirement, missing
access or a resource conflict you cannot safely resolve—not for permission to do
the repair already assigned here. The existing kernel/provenance, no-overengineering
and final-stage debugging limits still apply.

FreeBSD only: you may copy the preserved phase-A guardian-service.h,
guardian-platform.h and tests/guardian-service-control.c from canonical
native/freebsd/lkl/ into your worktree AFTER capturing original hashes, comparing
the retained manifest and reviewing the actual diff. Keep canonical originals
unchanged. Reconcile mismatches before adoption; other dirty/untracked source is
not automatically yours. Cut BSD kernel WIP stays historical.

## 3. Execute the assigned tasks

First record actual source/package/driver/kernel/toolchain identities, resources,
owned jobs/fixtures and evidence paths. Before developing any route, check whether
it can use documented native/upstream facilities with minimal integration. Do
not turn a hard task into a new subsystem project. Build a task-to-case ledger,
batch compatible fixes and builds, and resolve this host's technical dependencies
yourself within scope. Commit source before dispatching remote jobs.

### Execution order: only deep-memory inspection or kernel injection/debugging last

The user's exact rule is: **put only deep-memory inspection or kernel
injection/debugging last** on this host. Classify the ACTUAL operation, not the
name of the test. Power-loss, forced-dismount and crash tests stay in their normal
assigned sequence UNLESS their execution genuinely needs those techniques. Their
names alone are not a reason to defer them. This scheduling rule takes precedence
over broader deferral wording in older controllers or notes.

Keep ordinary logs/exit codes, existing crash reports and offline backtraces,
source review, compilation, supported diagnostic/trace capture, documented sysctl/
module configuration, mlock checks, native mount/unmount, busy-close refusal,
cooperative signals, dummy-worker/IPC fault tests, orderly VM shutdown and already
assigned ordinary power-loss/forced-dismount/crash tests in the normal sequence.
A daemon crash, a userspace debugging task, or a kernel-related filename does not
by itself meet the deep-memory/kernel-injection/debugging criterion.

If a task actually reaches that boundary, preserve its fixture and queue only the
deep-memory or kernel-injection/debugging operation for the final stage below.
Complete other unblocked normal work first; carry only tests that truly depend on
that queued operation into the late stage. Do not postpone the whole filesystem,
backend or all fault tests. An assigned forced-dismount test is distinct from
forcing away a failed fixture merely to hide a normal-close failure.

This changes scheduling only: it adds no power-loss, forced-dismount, crash or
debugger campaign and revives no cut kernel work. Existing disposable-fixture,
normal-close acceptance and no-Buran-reboot/shutdown rules remain binding. New
scope still requires the user's answer before expansion.

### Execution sequence and dependency graph

Nine retained pairs share three engineering tracks. Do not build Cryptomator or a
guardian nine times. Complete shared prerequisites, prove one representative
native route, then qualify actual backing/inner-filesystem rows individually.

#### A. Resource/fixture gate and real Cryptomator pilot

Last state: FreeBSD 15.1-RELEASE-p7, 8 GiB RAM (old memory blocker resolved), but
root/tmp only about 40 MiB above the 2 GiB floor. Installed candidate d601bc5;
Cryptomator compile/list-only candidate 79ceaf5d existed, real pilot did not run.
Do NOT increase RAM again by assumption. Recheck space, provision owned durable
build storage if needed and preserve existing artifacts. Native mounts/md and
registry were idle at audit time; recheck all users and providers.

Read FREEBSD_RESULTS.md and the real-pilot/resource/provider references from all
seven applicable pair reports. Inspect scripts/build-freebsd-cryptomator.py,
scripts/build-cryptomator.py and current admission gates. First run the exact
reviewed real pilot with actual native Java/FUSE/CryptoFS provider, FSID/process
ownership, payload hashes, normal close, busy retry and JVM/worker disposal.
Fake resources, ABI controls and list-only binaries are prerequisites, not a pass.
Resolve actual runtime findings with ordinary userspace integration, then update
FreeBSD core/model/build admission only for the proved contract. Use one pinned
runtime/provider build across ext4/UFS1/UFS2/HAMMER2/NTFS/exFAT/ZFS backings, with
individual caller/privacy/namespace/persistence and affected package/frontend
proof. Existing PEFS/CryFS NTFS/exFAT limitations stay closed, not workaround tasks.

#### B. Shared Btrfs/XFS external driver and guardian integration

Read native/freebsd/lkl/{README.md,guardian-platform.h,guardian-service.h}, the
service control, native/lkl/{guardian-runtime.h,guardian-protocol.h}, and
crates/lurker-core/src/bsd/freebsd/{lkl.rs,filesystems.rs}, shared bsd.rs.
Existing final12 external-driver controls passed regular-file and GELI-512 I/O,
flush/error/checked-halt. They did NOT qualify Lurker product admission.
The phase-A service/control are pre-existing untracked WIP and platform glue is
dirty: follow the reviewed WIP-copy procedure above and record baseline hashes
before editing your own copy.
Review preserved source as candidate input; do not commit it wholesale unread.

First compose/compile the service and run its eleven dummy-worker cases plus
changed endpoint/platform primitive regressions. Then implement standalone
bootstrap, finalization and terminal ACK, actual real-worker READY/native global
FSID-absence callbacks, provider/descriptor custody and root-to-caller transition.
Make wait/flush/status-sync/close errors sticky. A visible drained file, released
lock or vanished process cannot authorize outer crypto detach. Require live,
correlated completion from the owned worker, source/status/mount/process/boot
identities and trusted provider. Busy, broken IPC, stale identity and failed
completion retain custody/session. Native character-provider geometry/flush
requires its own evidence; regular-file success does not prove it.

Integrate persisted BSD Session/Registry/core create/open/close/recovery and
helper capability fencing. Make directly required native/lkl/* and core changes
in your own branch; document interface compatibility and affected paths for later
integration with Darwin. No macOS agreement or ownership transfer is required.
Keep product guards until real admission conditions pass. Qualify encrypted
Btrfs/XFS containers through approved GELI/VeraCrypt paths first, then applicable
owned devices, persistence, caller/foreign/namespace, failure/recovery and exact
installed package/helper/desktop. External driver/FUSE stays outside Lurker.
Use only admitted official Ports inputs and documented build adaptations; do not
extend an embedded kernel ABI or invent a kernel shutdown fix.

#### C. Broader orderly shutdown and ext4 failure

The original 33-fixture shutdown stalled; later configured VeraCrypt/ZFS plus
gocryptfs reboot passed only that cohort. GELI/ext4 subsequently refused writable
reopen; a read-only recovery hash check is NOT a writable/ordinary-close pass.
Preserve failed ext4 before any investigation; diagnose on a copy with exact
native-provider/source state and equivalent upstream/native controls. No silent
fsck/repair/force result may replace the failure. Resolve or precisely reconcile
the retained requirement; unresolved writable reopen stays technical work.

After shared close integration is stable, enumerate retained method/layer cases
for ext4/UFS1/UFS2/HAMMER2/NTFS/exFAT/ZFS (and newly admitted Btrfs/XFS affected
scope). Use documented administrator service setup and safe dependency order:
folder plaintext -> backing filesystem -> encryption -> file provider. Stage
compatible cohorts within real device/resource limits, one ordinary shutdown
per justified batch, retain preboot and postboot identities, nonforced reopen
and all payload hashes. Busy refusal cannot veto OS shutdown; record real OS
behavior. Keep stock failure, configured service pass and normal explicit close
as separate results. No forced pool import or repair masks failure.

Freeze final integrated product/package after tracks converge, then run affected
workspace/native/install/CLI/helper/desktop validation once per candidate and
reconcile each pair separately. If a shared component changes after a pair's
pass, assess input impact before carrying the receipt forward.



### Filesystem-specific facts and task list

#### ext4

**Already done:** The installed native encryption/container/device and previously admitted directory-method workflows passed within the pair report's recorded scopes. Cryptomator provider/client/ABI controls and a compile/list-only candidate exist, but no real mounted pilot or ordinary product admission has run. One configured VeraCrypt/ZFS plus gocryptfs reboot passed; it does not cover the earlier failed broader shutdown cohort. The preserved GELI/ext4 case refused writable reopening after the broader shutdown failure; read-only recovered hashes do not resolve that failure.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ext4.md`
(report commit `cc44be7be0b942c65d1aa78bc61ab9912baf561f`). Detailed private index:
`target/goal-validation/pair-progress-20261128/freebsd/ext4/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **FREEBSD-CRYPTOMATOR-EXT4:** Complete the shared real native Cryptomator pilot and managed close/busy retry, ordinary core/build admission, then actual ext4 backing qualification; refresh disk/memory admission first.
- **EXT4-SHUTDOWN:** Complete retained broader shutdown qualification, including the actual GELI/ext4 writable-reopen failure and three blocked directory backings, using eligible application/configuration work while preserving failed fixtures.
- **EXT4-DELIVERY:** Qualify affected methods, canonical package and CLI/helper/desktop after the retained changes; preserve prior passes under their original identities.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### btrfs

**Already done:** Native formatter and external writable-driver controls passed, including regular-file and GELI-512 payload/flush/checked-halt controls and guardian IPC/custody primitives. The later service composition remains uncompiled source, and real encrypted Lurker product admission is guarded. These component results are not a product workflow pass.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/btrfs.md`
(report commit `42f835160275b9583f473d284bbe2a9541418f1c`). Detailed private index:
`target/goal-validation/pair-progress-20261128/freebsd/btrfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **BTRFS-SERVICE-COMPOSITION:** Review and commit the preserved phase-A guardian source, compile it natively and execute its eleven dummy-worker cases plus affected primitive regressions. No native service compilation/result currently exists.
- **BTRFS-CUSTODY-LIFECYCLE:** Implement standalone bootstrap/finalization and ACK policy, root-to-caller worker transition, character-provider custody, actual native ready/global-FSID-absence callbacks, and integration with the real LKL worker. Keep failed wait, flush, close and persistence results sticky and retain custody.
- **BTRFS-CORE-ADMISSION:** Wire the guardian binding and authenticated live completion into the shared BSD Session/Registry and create/mount/normal-close/recovery lifecycle, with source/provider/process/status/boot identities and trusted external FUSE provider validation. Replace the existing guarded path only after this authority is demonstrated.
- **BTRFS-PRODUCT-QUALIFICATION:** Qualify actual encrypted Btrfs creation and read/write lifecycles through the applicable GELI/VeraCrypt container routes, followed by scoped device routes, ordinary reboot persistence, caller access and affected failure cases. Existing standalone/GELI driver controls do not qualify these product paths.
- **BTRFS-RELEASE-FRONTENDS:** Stage and qualify the resulting exact candidate package, CLI and desktop/helper flows with documented administrator-installed prerequisites, and reconcile guarded/stale product wording with the admitted behavior.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### xfs

**Already done:** Native formatter and external writable-driver controls passed, including regular-file and GELI-512 payload/flush/checked-halt controls and guardian IPC/custody primitives. The later service composition remains uncompiled source, and real encrypted Lurker product admission is guarded. These component results are not a product workflow pass.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/xfs.md`
(report commit `79a9d4f039fbdd9cd530d59a509107abbb4a0f03`). Detailed private index:
`target/goal-validation/pair-progress-20261128/freebsd/xfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **XFS-GUARDIAN:** Finish and natively qualify service composition, standalone bootstrap/finalization/ACK, real worker progress, and native READY/global absence callbacks.
- **XFS-CORE-CUSTODY:** Integrate trusted driver and live completion negotiation with persisted BSD session identities, root-to-caller transitions, GEOM provider custody, create/open/close/recovery and guarded admission.
- **XFS-ENCRYPTED-QUALIFICATION:** Qualify approved encrypted containers and applicable devices through the actual product, caller payload/namespace persistence, controls, normal closure, recovery and ordinary guest reboot.
- **XFS-PACKAGE-FRONTENDS:** Qualify installed CLI and desktop/helper, external host prerequisites, artifact provenance and affected packaging/install checks; reconcile documentation from results.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### ufs1

**Already done:** The installed native encryption/container/device and previously admitted directory-method workflows passed within the pair report's recorded scopes. Cryptomator provider/client/ABI controls and a compile/list-only candidate exist, but no real mounted pilot or ordinary product admission has run. One configured VeraCrypt/ZFS plus gocryptfs reboot passed; it does not cover the earlier failed broader shutdown cohort.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ufs1.md`
(report commit `9906e5620094a8fa19c1ea9d7092ba645e00a29b`). Detailed private index:
`target/goal-validation/pair-progress-20261128/freebsd/ufs1/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **FREEBSD-CRYPTOMATOR-REAL:** Refresh the narrow disk/resource preflight and execute the retained real Cryptomator pilot; prove actual provider mount, payload persistence, native FSID normal close and busy retry. Prepared images, fake-resource interop and compile/list-only results do not cover this.
- **UFS1-CRYPTOMATOR-PRODUCT:** After the real pilot establishes the route, finish retained Cryptomator integration and qualification on UFS1 directory backings, including the affected shipped package and CLI/helper/desktop behavior; ordinary FreeBSD Cryptomator admission is still disabled.
- **FREEBSD-SHUTDOWN:** Finish retained broader ordinary shutdown qualification for the applicable native/directory cohort, including UFS1. Keep the failed 33-fixture stock shutdown and the successful explicitly configured single VeraCrypt/ZFS plus gocryptfs cohort separate.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### ufs2

**Already done:** The installed native encryption/container/device and previously admitted directory-method workflows passed within the pair report's recorded scopes. Cryptomator provider/client/ABI controls and a compile/list-only candidate exist, but no real mounted pilot or ordinary product admission has run. One configured VeraCrypt/ZFS plus gocryptfs reboot passed; it does not cover the earlier failed broader shutdown cohort.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ufs2.md`
(report commit `27381ef084e51da729750aca5221947db246ebc1`). Detailed private index:
`target/goal-validation/pair-progress-20261128/freebsd/ufs2/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **UFS2-CRYPTOMATOR:** Refresh admission and run the actual native mounted Cryptomator pilot; resolve demonstrated lifecycle failures and admit ordinary UFS2 backing use.
- **UFS2-PRODUCT:** Complete affected UFS2 method/source-kind, frontend/helper and installed package qualification after real Cryptomator integration; preserve existing qualified methods.
- **UFS2-SHUTDOWN:** Finish retained broader ordinary/configured shutdown and postboot persistence qualification across affected UFS2 chains; single ZFS service proof is insufficient.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### hammer2

**Already done:** The installed native encryption/container/device and previously admitted directory-method workflows passed within the pair report's recorded scopes. Cryptomator provider/client/ABI controls and a compile/list-only candidate exist, but no real mounted pilot or ordinary product admission has run. One configured VeraCrypt/ZFS plus gocryptfs reboot passed; it does not cover the earlier failed broader shutdown cohort.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/hammer2.md`
(report commit `fb4aa480c5e7599c4df76f4c3478c4d41ea703d9`). Detailed private index:
`target/goal-validation/pair-progress-20261128/freebsd/hammer2/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **HAMMER2-CRYPTOMATOR:** Run the retained genuine FreeBSD Cryptomator mount/managed-normal-close/busy-retry pilot after fresh resource checks, resolve any actual runtime failures, then qualify HAMMER2 backing and complete ordinary core/builder admission. The native provider and client controls do not establish this product route.
- **HAMMER2-CANDIDATE:** After native Cryptomator admission, finish its affected method, package and CLI/helper/desktop qualification using an identified candidate. Preserve the existing d601bc5 HAMMER2 passes and the separately tested PEFS placement guard; do not relabel them as results for new binaries.
- **HAMMER2-SHUTDOWN:** Finish the retained broader ordinary shutdown/reopen qualification covering the HAMMER2 native and directory methods with explicitly documented host setup. The one configured VeraCrypt/ZFS plus gocryptfs reboot does not cover that cohort; the failed stock shutdown and recovery remain separate.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### ntfs

**Already done:** The installed native encryption/container/device and previously admitted directory-method workflows passed within the pair report's recorded scopes. Cryptomator provider/client/ABI controls and a compile/list-only candidate exist, but no real mounted pilot or ordinary product admission has run. One configured VeraCrypt/ZFS plus gocryptfs reboot passed; it does not cover the earlier failed broader shutdown cohort.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ntfs.md`
(report commit `c093d2effaf14954063f55fdcd194b2d05e98033`). Detailed private index:
`target/goal-validation/pair-progress-20261128/freebsd/ntfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **NTFS-CRYPTOMATOR:** Refresh capacity; run the retained real managed-close pilot, resolve demonstrated application integration failures, and qualify actual Cryptomator on NTFS backing before product admission.
- **NTFS-DELIVERY:** Qualify affected CLI/helper/desktop and packaged artifacts against a frozen integrated candidate; preserve existing installed-method passes.
- **NTFS-SHUTDOWN:** Finish retained broader ordinary shutdown/reopen qualification for applicable NTFS methods using the reviewed administrator setup; the small ZFS/gocryptfs reboot is scoped separately.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### exfat

**Already done:** The installed native encryption/container/device and previously admitted directory-method workflows passed within the pair report's recorded scopes. Cryptomator provider/client/ABI controls and a compile/list-only candidate exist, but no real mounted pilot or ordinary product admission has run. One configured VeraCrypt/ZFS plus gocryptfs reboot passed; it does not cover the earlier failed broader shutdown cohort.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/exfat.md`
(report commit `42536b2e40cbc24243c323a9e738720c7b2cea20`). Detailed private index:
`target/goal-validation/pair-progress-20261128/freebsd/exfat/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **EXFAT-CRYPTOMATOR:** Run the prepared real native pilot after refreshing resource admission; resolve mounted provider/normal-close/busy-retry findings, finish ordinary core/provider admission, and qualify retained exFAT backing workflows.
- **EXFAT-SHUTDOWN:** Complete retained broader ordinary shutdown and reopen qualification for eligible exFAT methods with supported administrator setup; preserve failed full-cohort and passing small configured-cohort results separately.
- **EXFAT-CANDIDATE:** Freeze the changed native candidate, complete affected method/CLI/helper/desktop/package qualification, and consolidate the report while retaining earlier passing artifact identities.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### zfs

**Already done:** The installed native encryption/container/device and previously admitted directory-method workflows passed within the pair report's recorded scopes. Cryptomator provider/client/ABI controls and a compile/list-only candidate exist, but no real mounted pilot or ordinary product admission has run. One configured VeraCrypt/ZFS plus gocryptfs reboot passed; it does not cover the earlier failed broader shutdown cohort.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/zfs.md`
(report commit `9b4508f354f1af3bfd5dc713588a941c7b643e47`). Detailed private index:
`target/goal-validation/pair-progress-20261128/freebsd/zfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **ZFS-CRYPTOMATOR:** Run the retained real managed Cryptomator pilot on native ZFS backing, resolve any actual lifecycle findings, then finish ordinary product admission and affected ZFS method, installed-package, helper and desktop qualification.
- **ZFS-SHUTDOWN:** Finish the retained ZFS method/layer shutdown integration and qualification beyond the single configured VeraCrypt/ZFS plus gocryptfs cohort; preserve the stock-shutdown failure and use documented administrator prerequisites without inventing kernel repairs.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

## 4. Validation benchmark and definition of done

Validate only the assigned tasks and directly affected behavior, using
DIRECTIVES/LLM/FILESYSTEM_QUALIFICATION.md and the approved ENCRYPTION.md profiles.
Do not repeat completed work merely because this prompt references its evidence.
Before tests, map each task tag to backend, inner-vs-directory-backing role,
container/device, frontend, caller and prerequisite/cohort. Carry forward earlier
results only under their actual unchanged input/source/artifact identities.

- For affected product workflows, prove the actual native read/write provider and
  mount identity, then write/sync -> normal close -> reopen/verify -> append/new
  file -> close/reopen -> verify all five payload hashes. Reuse pinned bitcoin.pdf,
  ethereum.pdf, transformer.pdf (or documented lamport.pdf) and page.txt.
- For the assigned namespace tests, verify actual caller operations, including
  file/directory/cross-parent rename, unlink/rmdir, sync, absence after normal
  reopen, protected hashes and real worker exit codes. Use the reviewed existing
  mounted payload/namespace harness and host controller.
- For assigned permissions tests prove caller success and unrelated-user denial
  with actual UID/EUID/GID, traversable ancestors and no extra capabilities.
  Metadata alone is not an access test. Do not chmod a root in a test harness to
  manufacture a product pass. Ordinary open preserves existing metadata. Mount
  admission denial is distinct from selective filesystem permissions.
- Containers precede affected disposable device cases. Verify VM disk domain,
  serial, geometry and consumers; never assume a device name is disposable. Use
  Buran's limited Toshiba USB only if an assigned changed device route requires
  it. Never touch internal/system disks or unrelated fixtures.
- VM ordinary shutdown cases require owned fixtures, pre/post boot identity,
  recovery metadata, appropriate pre-import evidence and normal nonforced reopen.
  Force import, repair, forced unmount and power cuts are not normal passes.
  NEVER reboot/shut down Buran; use extra normal reopen and state reboot was not
  exercised. A small configured cohort does not qualify a broader failed cohort.
- Brief journal/CoW/ACL/ownership observations are enough where relevant; reuse
  valid existing evidence. Do not expand into deep filesystem certification or
  unrelated stress/fault testing. Wrong credentials, aliases, overwrite, busy/
  failed close and recovery checks apply only where the task/change affects them.
- Compare unmodified pinned upstream on equivalent native transport, workload,
  privilege and filesystem before attributing an external failure or accepting a
  bounded upstream limit. Preserve original failures and diagnose disposable
  copies. Separate source hypotheses from demonstrated causes and the worker's
  exit from the backing daemon's exit.
- Build/test remotely on this host. For changed shared Rust/product code run
  cargo check --workspace and cargo test --workspace, plus meaningful affected
  native/backend/build/package checks. Desktop-only changes require at least
  cargo test -p lurker-desktop. Record actual pass/fail/ignored counts. Docs-only
  changes need diff/reference review, not unnecessary builds. The remote runner's
  workspace suite is build/unit coverage, not installed encryption qualification;
  use existing reviewed --spec recipes for the actual affected product cases.
- Freeze source and reuse one candidate per compatible batch. Record full product
  and harness SHAs, toolchain/features/profile, external source/patch pins,
  host/boot/prerequisites, package and CLI/helper/desktop/engine hashes, commands,
  decisive logs and payload digests. A native tool, dummy worker, ABI control,
  staged binary or donor-host pass is not an installed product pass here.

**A task is done** when its assigned implementation/test/delivery/report work is
actually complete and linked to decisive evidence. An unresolved required test,
unknown cause or pending dependency remains a named task; do not substitute a
numerical progress ranking. A limitation disposition must satisfy the already
agreed scope; if it would remove or change a requirement, ask the user first.
**The host assignment is done** when every listed task is accounted for, the
required affected CLI/helper/desktop/package validation passed, results are
committed, and jobs/mounts/devices/hooks/authorization/scratch match the accounted
final inventory. Preserve intentional failed fixtures with owner and next action.
Do not change established capability findings or documentation ratings as a side
effect of this execution report; this prompt does not request any scoring.

New private evidence: `/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/freebsd/`
Use unique run IDs with preflight/build/cases/validation/logs/checkpoints/manifests.
Keep large logs, PDFs and binaries out of git. Read historical ignored evidence
from the canonical repository, not a fresh worktree's empty target/ directory.
Track human results in `DIRECTIVES/PLAN/HOST_FINISH_20261128/results/freebsd.md` in
your own worktree. Include each task's done/not-done facts, exact commits, run and
artifact identities, limitations, evidence paths and any user decisions. Preserve
failed/partial attempts. Lost SSH means unknown until reconciled, not a pass or
permission to restart an existing controller blindly.

Commit each ready atomic change immediately after its appropriate checks and diff
review, staging only your own paths/hunks. Preserve unrelated WIP; no reset/clean/
stash, amend/squash or blind whole-tree staging. Give concise milestone updates
and persist your status/checkpoint before ending. Return each assigned filesystem
with **Already done**, **Work completed in this run**, **Still remaining**, evidence,
limits, branch/commits and final report path. No progress scores. No main merge,
external push or public release without a separate user instruction.

## Special notes and scope control

- Do not overengineer. Prefer existing OS facilities, documented host tools and
  the smallest necessary wrapper/adapter change. No new generic scheduler,
  coordination service, filesystem stack or replacement FUSE/FSKit framework.
- Do not invent kernel behavior or embark on a complex replacement-system
  development attempt. Only established mainstream/upstream patches and existing
  documented configuration/guidelines qualify. Record project, source/version,
  published patch/procedure, hashes/config diff and reproducible steps first.
  This includes modules and embedded kernels such as LKL. A small or conventional
  locally invented kernel patch is still outside scope.
- Previously cut experimental kernel/ABI/shutdown-hook routes stay cut. Preserve
  historical code; do not execute/revive it. New eligible custom kernel builds
  remain deferred until ordinary-route assessment/reporting is complete; reuse
  the already-qualified existing cohort when this assignment explicitly needs it.
- Existing retained userspace lifecycle work permits minimal integration with
  established facilities, not an open-ended infrastructure project. If a route
  needs new kernel functionality or a large bespoke replacement system, stop that
  branch and ask the user about the concrete constraint; continue other tasks.
- **This file is the scope.** Do not add another filesystem, OS, backend, feature,
  test campaign or redesign. Ordinary implementation details and directly required
  checks for a listed task are already authorized. If genuinely new scope is
  necessary, ask a follow-up question explaining the finding, proposed addition,
  why it is needed, alternatives and impact. Wait for the user's answer before
  that expansion; continue independent listed work. New findings alone do not
  silently authorize a broader project.

## Final stage — only deep-memory inspection or kernel injection/debugging

Start this stage after this host's independent normal work and its validation/
report checkpoint. No extra stage is needed if no assigned operation meets the
criterion. Power-loss, forced-dismount or crash tests are not placed here merely
because of their name or because they might theoretically need debugging.

EXT4-SHUTDOWN and Btrfs/XFS guardian/provider cases keep normal logs, source/
upstream controls, offline crash evidence, cooperative lifecycle/IPC tests and
ordinary shutdown/reopen in their assigned sequence. Any already-assigned forced-
dismount, power-loss or crash test ALSO stays normal unless it actually uses
deep-memory inspection or kernel injection/debugging. Only those qualifying
operations and their dependent cases go here after independent Cryptomator,
service/core, package and filesystem work. Force/repair is never a substitute
for the required successful normal writable-reopen or checked-close evidence.

For each queued operation record the exact assigned tag, what deep-memory or
kernel-injection/debugging technique is actually required, why ordinary evidence
is insufficient, owned disposable fixture and recovery/cleanup plan. Verify it
remains in the agreed scope. Run that operation and only its dependent validation;
retain failures and distinguish them from successful normal-close evidence. New
scope requires the user's answer; cut kernel inventions remain excluded. Pending
late work stays explicitly pending in the handback. A normal-stage milestone is
not full task completion while a required late operation remains outstanding.
