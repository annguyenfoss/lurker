# Goal: complete the assigned NetBSD filesystem tasks

## 1. Context, already completed work and exact scope

You are an independent Codex instance assigned to **NetBSD** on inventory
key **netbsd**. Read this file and carry it out. No parent session, subagents,
shared chat or live coordinator is required. Do not spawn agents.

**Your filesystem scope is exactly: ext4, ufs1, ufs2, hammer2, ntfs, exfat, zfs.** For each filesystem below,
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
- Your SSH target: `adjutant@netbsd-core-01`; expected NetBSD/amd64.
  Connect with `ssh adjutant@netbsd-core-01` using the existing SSH configuration/keys.
  This is a test/build host for development. The user authorizes sudo freely to
  root whenever needed for the assigned work, without a password, on all ten VMs
  and Buran. Use `sudo -n` (or `sudo -n -i` for a root shell); no sudo password or
  separate credential handoff is needed. This current instruction supersedes older
  notes that say the VMs need a sudo password. Resolve host details through
  scripts/remote-test/hosts.json. Report an actual access/configuration failure
  if observed; do not ask for a password based on historical notes.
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
and host-ID kernel experiments remain historical.


### Filesystem-specific facts and task list

#### ext4

**Already done:** Installed CGD and CryFS workflows, caller permissions, payload persistence and normal closes passed within the recorded scopes; representative reboot/frontend checks were also recorded. The specifically retained mounted-deletion/absence proof has not run, and finite ledger/source/receipt references need correction.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ext4.md`
(report commit `3ebb9f19999b47ed7c9ff4a2f92729104f9bbf13`). Detailed private index:
`target/goal-validation/pair-progress-20261128/netbsd/ext4/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **NETBSD-EXT4-DELETE:** Execute the two retained actual-UID1300 mounted unlink/rmdir/absence scopes on CGD ext4 and CryFS plaintext backed by ext4, with sync, normal close/reopen and protected hashes. Requires a replacement minimal ext4 container and safe normal resolution of the retained ZFS fixture under this same host plan before the all-maps-idle gate; this instance performs both.
- **NETBSD-EXT4-LEDGER:** Correct stale ext4 CGD source/package/CLI/receipt pointers and CryFS engine identity in cases/applicability-final.json against installed8e receipts; consolidate eventual deletion results.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### ufs1

**Already done:** Installed CGD and CryFS workflows, caller permissions, payload persistence and normal closes passed within the recorded scopes; representative reboot/frontend checks were also recorded. The specifically retained mounted-deletion/absence proof has not run, and finite ledger/source/receipt references need correction.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ufs1.md`
(report commit `79e5a89355a96940cb95ad92f19e25ccb980ec11`). Detailed private index:
`target/goal-validation/pair-progress-20261128/netbsd/ufs1/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **UFS1-NAMESPACE:** Execute the UFS1 CGD and CryFS scopes of the frozen eleven-scope namespace supplement as actual UID/EUID1300: own-file unlink and own-directory rmdir, sync, absence after normal close/reopen, and unchanged protected hashes. Its all-CGD/vnd-idle preflight currently depends on separately resolving the retained ZFS fixture.
- **UFS1-LEDGER:** Correct UFS1 CGD source/binary/package/receipt references and CryFS engine reference in applicability-final.json to the actual installed8e evidence, then consolidate the namespace outcome.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### ufs2

**Already done:** Installed CGD and CryFS workflows, caller permissions, payload persistence and normal closes passed within the recorded scopes; representative reboot/frontend checks were also recorded. The specifically retained mounted-deletion/absence proof has not run, and finite ledger/source/receipt references need correction.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ufs2.md`
(report commit `3e324f05b10202d673fc1dd67c334f4f0e2fae93`). Detailed private index:
`target/goal-validation/pair-progress-20261128/netbsd/ufs2/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **UFS2-DELETE:** Run the two retained UID/EUID 1300 mounted deletion/absence-after-reopen scopes on native CGD/UFS2 and CryFS plaintext over UFS2 after this same instance safely resolves the retained ZFS fixture under this host plan and verifies the all-maps-idle precondition; protect baseline hashes and restore scoped prerequisites.
- **UFS2-LEDGER:** Correct the UFS2 applicability/source/package/engine and receipt pointers to installed 8e09ac8 and record the supplement outcomes while preserving prior evidence identities.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### hammer2

**Already done:** Installed CGD and CryFS workflows, caller permissions, payload persistence and normal closes passed within the recorded scopes; representative reboot/frontend checks were also recorded. The specifically retained mounted-deletion/absence proof has not run, and finite ledger/source/receipt references need correction.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/hammer2.md`
(report commit `2ef16b32d5f03aa9e8607de25e2c16c70cd38bf4`). Detailed private index:
`target/goal-validation/pair-progress-20261128/netbsd/hammer2/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **HAMMER2-NAMESPACE:** Execute retained CGD/HAMMER2 and CryFS-on-HAMMER2 UID/EUID1300 unlink/rmdir/absence and normal-close/reopen proof with protected hashes/native identities. Use minimal fresh1.25GiB fixture after the separate retained ZFS fixture permits all-maps-idle preflight.
- **HAMMER2-LEDGER:** Correct stale HAMMER2 applicability source, CLI, engine and receipt pointers to installed8e and consolidate the eventual namespace result.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### ntfs

**Already done:** Installed CGD and CryFS workflows, caller permissions, payload persistence and normal closes passed within the recorded scopes; representative reboot/frontend checks were also recorded. The specifically retained mounted-deletion/absence proof has not run, and finite ledger/source/receipt references need correction.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ntfs.md`
(report commit `88af783848bb59c482a47b0c80fc17c87486e4d3`). Detailed private index:
`target/goal-validation/pair-progress-20261128/netbsd/ntfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **NTFS-DELETE:** Run retained CGD NTFS and CryFS-on-NTFS actual UID/EUID1300 synced unlink/rmdir/absence plus normal reopen and protected-hash checks after this instance verifies its all-maps-idle preflight; preserve original fixture.
- **NTFS-LEDGER:** Correct stale NTFS source/binary/engine/receipt references and link successful continuation plus eventual supplement while retaining original failures.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### exfat

**Already done:** The usable CGD container/device route passed payload, permissions and normal lifecycle checks. The CryFS atomic-publication provider restriction was reproduced and documented; it is not a new workaround task. Only the retained CGD deletion/absence proof and finite ledger corrections remain.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/exfat.md`
(report commit `3a98625d195ad0683bc0c2ebface398817a5df32`). Detailed private index:
`target/goal-validation/pair-progress-20261128/netbsd/exfat/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **NETBSD-EXFAT-NAMESPACE:** Run retained CGD-only actual-user synced deletion/rmdir/absence and normal-reopen proof on a clone after this instance safely completes the retained ZFS continuation and verifies idle maps; preserve original payload hashes and fixtures.
- **NETBSD-EXFAT-LEDGER:** Correct stale dac5010/old engine artifact pointers in exFAT applicability entries to actual installed8e continuation/device/failure evidence; consolidate namespace result without changing support.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### zfs

**Already done:** Installed CGD/ZFS creation, read/write payload and normal close/reopen passed. The documented shutdown export hook passed on a standalone unencrypted file-vdev, and ten no-storage guardian controls passed. The real encrypted fixture stopped on a literal-alias harness guard before payload/export; the reviewed v4 continuation exists locally but has not executed, and encrypted configured reboot remains unqualified.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/zfs.md`
(report commit `02c5713aca4f911604866f29ff7d40c368426504`). Detailed private index:
`target/goal-validation/pair-progress-20261128/netbsd/zfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **ZFS-ALIAS-CONTINUATION:** Execute the exact reviewed same-fixture alias continuation: actual core-flock coupling, UID/EUID 1300 payload and deletion persistence, normal CLI reopen/append, busy export, fourteen identity mismatch controls, authenticated export and ordinary CLI mapping cleanup. Preserve the current fixture until that controlled continuation is released.
- **ZFS-CGD-REBOOT:** After phase A closes successfully, complete the separately reviewed configured encrypted-CGD shutdown batch: exact identity-bound hook export, one ordinary shutdown reboot, exported-label verification before import, normal non-forced CLI reopen and payload/append verification, then matching-hook removal and terminal inventory/report reconciliation.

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

New private evidence: `/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/netbsd/`
Use unique run IDs with preflight/build/cases/validation/logs/checkpoints/manifests.
Keep large logs, PDFs and binaries out of git. Read historical ignored evidence
from the canonical repository, not a fresh worktree's empty target/ directory.
Track human results in `DIRECTIVES/PLAN/HOST_FINISH_20261128/results/netbsd.md` in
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

Keep the reviewed ZFS alias continuation, registry-lock/identity checks,
busy-export refusal and configured shutdown/reboot in their existing normal
dependency order. Resolve the retained fixture through its reviewed lifecycle
before idle-gated supplements. Only a genuinely needed deep-memory inspection or
kernel injection/debugging continuation goes here. Ordinary assigned crash/force/
power tests are not deferred by name; none is newly assigned. Never force import/
export/detach merely to bypass the idle gate or hide a failure.

For each queued operation record the exact assigned tag, what deep-memory or
kernel-injection/debugging technique is actually required, why ordinary evidence
is insufficient, owned disposable fixture and recovery/cleanup plan. Verify it
remains in the agreed scope. Run that operation and only its dependent validation;
retain failures and distinguish them from successful normal-close evidence. New
scope requires the user's answer; cut kernel inventions remain excluded. Pending
late work stays explicitly pending in the handback. A normal-stage milestone is
not full task completion while a required late operation remains outstanding.
