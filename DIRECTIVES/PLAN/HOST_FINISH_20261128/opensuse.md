# Goal: complete the assigned openSUSE filesystem tasks

## 1. Context, already completed work and exact scope

You are an independent Codex instance assigned to **openSUSE** on inventory
key **opensuse**. Read this file and carry it out. No parent session, subagents,
shared chat or live coordinator is required. Do not spawn agents.

**Your filesystem scope is exactly: ext4, btrfs, xfs, apfs, ufs1, ufs2, hammer2, ntfs, exfat, zfs.** For each filesystem below,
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
- Your SSH target: `adjutant@opensuse-core-01`; expected Linux/x86_64.
  Connect with `ssh adjutant@opensuse-core-01` using the existing SSH configuration/keys.
  This is a test/build host for development. The user authorizes sudo freely to
  root whenever needed for the assigned work, without a password, on all ten VMs
  and Buran. Use `sudo -n` (or `sudo -n -i` for a root shell); no sudo password or
  separate credential handoff is needed. This current instruction supersedes older
  notes that say the VMs need a sudo password. Resolve host details through
  scripts/remote-test/hosts.json. Report an actual access/configuration failure
  if observed; do not ask for a password based on historical notes.
- Your dedicated local editing worktree:
  `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-opensuse`;
  branch `host-finish-20261128-opensuse`. Inspect canonical HEAD/status/index first.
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

### Execution sequence

1. Finish NTFS-RELEASE first. The candidate already passed first-four product
   fresh-root cases, all six component permission scopes and four eleven-action
   NTFS namespace scopes. Source file equals 4cdd3e6. Actual installed RPM was
   lurker-0.1.0.20261127.3.e927e40-1.x86_64; candidate is in the root-owned prefix
   /usr/local/lib/lurker-native-fresh-20261127-opensuse-ntfs-candidate-1-full6-v7.
   Build/release the native installed artifact and verify affected installed CLI/
   helper/frontend routes. Carry exact-input candidate gates forward with honest
   overlay identity; do not repeat everything merely to rename it installed.
2. Plan a single compatible supplement batch for ext4, Btrfs, XFS, APFS, UFS1,
   HAMMER2, exFAT and ZFS. Read the individual pair reports to enumerate the
   uncovered namespace/permission scopes; some caller/foreign scopes already
   passed. The general pattern is four scopes per filesystem (native plus three
   directory backings), but do not rerun already covered scopes blindly. Run
   caller workers, protected payload and normal closes; use the exact ledger.
3. UFS2 is applicability-held, NOT a locally reproduced daemon failure. Identify
   current driver hash/version/layout and compare retained failing-distro inputs.
   Independently run the bounded disposable native sample and assess whether the
   driver finding applies. If it does, establish and implement an eligible remedy
   in your branch before affected namespace/permissions; no peer release is needed.
   If not applicable, record concrete distinguishing inputs and finish only the
   retained checks. Never infer failure or success from distro identity.
4. Batch final installed/frontends/package checks with the same candidate, keeping
   UFS2 separate if a real technical issue remains. Implement any necessary
   eligible NTFS/UFS2 correction in your branch and record shared-code impact
   for later integration; other instances are not a prerequisite.

Read OPENSUSE_PERMISSION_RESULTS.md, OPENSUSE_RESULTS.md and the pair-specific
namespace evidence in NATIVE_FRESH_20261127. Actual last cohort was Leap 16.1,
7.3.6-lp160.4.gf857b30-default; utility-disk bind mounts were retained work, not
active product jobs. Verify current state before maintenance or deletion.
#### Linux NTFS delivery and validation sequence

1. Inspect commit 4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c in
   crates/lurker-core/src/linux_workflow.rs. It initializes newly formatted NTFS
   roots only; ordinary open must not rewrite pre-existing metadata. Compare the
   current source and actual package, not commit ancestry alone.
2. Read openSUSE's retained candidate and old-open receipts under
   target/goal-validation/native-fresh-20261127/hosts/opensuse/build/ntfs-root-candidate-1/.
   First-four fresh-root workflows and all four namespace scopes passed there.
   These establish a shared implementation reference, NOT an installed pass here.
3. Prepare this distro's native package using scripts/build-linux-package.py and
   the existing host recipe/cache. Freeze the source including the fix; verify
   CLI/helper/desktop and bundled backend provenance, trusted install paths and
   package-manager integrity. Do not substitute another distro's Rust package.
4. Run affected fresh-create native LUKS1/LUKS2/privileged-VeraCrypt CLI routes and
   the retained helper route with their approved profiles. Prove new-root caller
   ownership/mode and actual foreign denials before/after normal reopen, plus
   owner payload success. Match exact retained scope; enumerate any excluded
   source-kind/frontend case explicitly. Do not silently add cipher permutations
   unrelated to the fix or use root chmod in the harness.
5. Separately open a disposable pre-existing NTFS fixture with deliberate recorded
   metadata, close normally, reopen and prove unchanged ownership/modes/data.
   This preservation result is NOT a privacy pass for that old root.
6. Complete any still-held four namespace scopes: native inner NTFS plus actual
   gocryptfs, CryFS and Cryptomator plaintext over NTFS backings. Frozen shared
   namespace harness reference: 0071bd80c7e9d45e37a163630836b78f6a0d8cf9.
   Prove eleven actions per scope, worker exit 0, protected payloads and normal
   closes. Reuse existing completed candidate scopes only with input equivalence
   and an installed-path acceptance check; never claim a later full-tree pass
   from the old single-file overlay equivalence.
7. Validate the affected installed helper/frontend/package path and close NTFS's
   report. No new NTFS kernel driver is needed.

#### Shared Linux UFS2 failure investigation gate

The observed worker action groups unlink, parent fsync and absence verification;
it returned EIO and the backing filesystem daemon disappeared. Exact failing
syscall and daemon exit/backtrace are NOT established. A worker exit 1 is not the
daemon exit. An allocator/balloc theory is a hypothesis, not a diagnosis. Arch and
Gentoo successes remain separate; NetBSD's native FFS2 is not this driver.

Perform the diagnosis and eligible repair independently on THIS host. Existing
Debian/Fedora/Ubuntu/openSUSE evidence may help identify inputs, but no other
instance's agreed remedy or ownership transfer is required. Review and reuse a
ready committed fix if useful; otherwise establish and implement your own eligible
correction in your branch. Preserve failed originals and identify driver build/pins,
transport, filesystem layout, outer engine and operation ordering from each pair
report. Build a minimal disposable equivalent reproduction and capture syscall
ordering and ACTUAL daemon exit/signal/assertion information, using existing
logs or retained crash reports first. Reading an existing/offline backtrace is
ordinary work; obtaining one through deep-memory inspection or kernel injection/debugging
belongs ONLY in this host's final stage after independent ordinary work. Preserve
source-symbol/log identities. Prove root cause or delimit what remains unknown.
Compare an unmodified equivalent upstream driver/workload before assigning blame.

A confirmed userspace driver/application fix or an established upstream remedy
may be integrated with provenance; no invented kernel fix. Document shared-code impact for later cross-host integration; validate the
actual candidate on THIS assigned host. Keep further UFS2 product cases
held until the remedial gate is passed. Requalify the failed native namespace
scope and three directory-engine backings, then affected normal closes/reopens,
protected payload and installed route. If no eligible remedy exists, present a
precise limitation disposition for the user to reconcile with retained work;
do not manufacture a support downgrade or mark unknown cause fixed.



### Filesystem-specific facts and task list

#### ext4

**Already done:** The original native product/container/device qualification and recorded frontend/reboot coverage are complete for the identified configurations. Existing caller/foreign-user evidence applies only to its named scopes. The pair report identifies the still-uncovered namespace/permission supplement; no new filesystem implementation is required.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ext4.md`
(report commit `5e0213738e14078ad13fef2ce5a848ec71f8c51e`). Detailed private index:
`target/goal-validation/pair-progress-20261128/opensuse/ext4/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **EXT4-NAMESPACE:** Execute the existing identity-checked eleven-action namespace benchmark on native encrypted ext4 plus gocryptfs, CryFS and Cryptomator backed by ext4; preserve protected data, close normally, and reconcile existing passing permission receipts.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### btrfs

**Already done:** The original native product/container/device qualification and recorded frontend/reboot coverage are complete for the identified configurations. Existing caller/foreign-user evidence applies only to its named scopes. The pair report identifies the still-uncovered namespace/permission supplement; no new filesystem implementation is required.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/btrfs.md`
(report commit `9e8ee918ad2649b36d9e443931b3cf580c75fdd5`). Detailed private index:
`target/goal-validation/pair-progress-20261128/opensuse/btrfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **BTRFS-NAMESPACE:** Execute and consolidate four retained eleven-action namespace scopes as UID 1300: one native Btrfs mount plus gocryptfs, CryFS and Cryptomator plaintext on Btrfs; verify mount/source identity, protected bytes/metadata, worker exit zero and normal closes.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### xfs

**Already done:** The original native product/container/device qualification and recorded frontend/reboot coverage are complete for the identified configurations. Existing caller/foreign-user evidence applies only to its named scopes. The pair report identifies the still-uncovered namespace/permission supplement; no new filesystem implementation is required.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/xfs.md`
(report commit `45229c3cf5877fbc9be6c2d94c92e9a002b11072`). Detailed private index:
`target/goal-validation/pair-progress-20261128/opensuse/xfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **XFS-NAMESPACE:** Complete the retained eleven-action namespace supplement on one native XFS mount and each of gocryptfs, CryFS and Cryptomator backed by XFS, binding actual caller/mount identity, preserved payload, successful worker exit and normal product close.
- **XFS-PERMISSIONS:** Close uncovered XFS-specific owner access and unrelated-user denial with traversable ancestor controls and actual credentials; reconcile native and directory-backing scope without treating other-filesystem checks as XFS passes.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### apfs

**Already done:** The original native product/container/device qualification and recorded frontend/reboot coverage are complete for the identified configurations. Existing caller/foreign-user evidence applies only to its named scopes. The pair report identifies the still-uncovered namespace/permission supplement; no new filesystem implementation is required.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/apfs.md`
(report commit `ea91630422f24e0dd860e300be995aa2d2fae213`). Detailed private index:
`target/goal-validation/pair-progress-20261128/opensuse/apfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **APFS-NAMESPACE:** Execute the retained native APFS plus three directory-plaintext namespace scopes with protected-data checks, caller identity and normal closes.
- **APFS-PERMISSIONS:** Resolve the retained APFS caller/foreign-user coverage with actual owner I/O and denial attempts under traversable ancestors, preserving existing ACL limits.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### ufs1

**Already done:** The original native product/container/device qualification and recorded frontend/reboot coverage are complete for the identified configurations. Existing caller/foreign-user evidence applies only to its named scopes. The pair report identifies the still-uncovered namespace/permission supplement; no new filesystem implementation is required.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ufs1.md`
(report commit `12472bdd08f944f4308c6a3612acc8f9f32a8dce`). Detailed private index:
`target/goal-validation/pair-progress-20261128/opensuse/ufs1/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **UFS1-NAMESPACE:** Complete the existing eleven-action mounted namespace supplement on one native UFS1 mount and gocryptfs, CryFS and Cryptomator plaintext mounts backed by UFS1; bind actual caller, provider and mount identities, protect existing payload and record normal closes.
- **UFS1-PERMISSIONS:** Resolve uncovered UFS1 caller/foreign-user observations using real owner/foreign processes with independently traversable ancestors and recorded capabilities. Reconcile representative coverage without inventing an exhaustive backend matrix.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### ufs2

**Already done:** The original UFS2 lifecycle and driver-prerequisite qualification passed. The deletion/daemon failure seen on Debian/Fedora/Ubuntu has not been reproduced here; only its applicability and the retained focused namespace/permission checks remain.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ufs2.md`
(report commit `599f9a0c43ee176abc16958bdf838e52ff4bd116`). Detailed private index:
`target/goal-validation/pair-progress-20261128/opensuse/ufs2/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **UFS2-APPLICABILITY:** Resolve applicability of the shared ordinary-unlink/daemon-loss finding to the retained openSUSE driver and layouts before releasing the hold. No openSUSE failure or confirmed crash cause is currently established.
- **UFS2-NAMESPACE:** After the applicability hold is resolved, finish the retained native UFS2 and three UFS2-backed directory-engine namespace scopes, including real unlink/rmdir, worker exit and normal close evidence; reconcile their exact source/driver scope.
- **UFS2-PERMISSIONS:** Finish the already prepared, unstarted LUKS1/UFS2 representative caller/foreign-user permission sample and report its scope, without duplicating completed other-filesystem samples.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### hammer2

**Already done:** The original native product/container/device qualification and recorded frontend/reboot coverage are complete for the identified configurations. Existing caller/foreign-user evidence applies only to its named scopes. The pair report identifies the still-uncovered namespace/permission supplement; no new filesystem implementation is required.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/hammer2.md`
(report commit `866622423fde9983897ec8762712eb659c4f8714`). Detailed private index:
`target/goal-validation/pair-progress-20261128/opensuse/hammer2/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **HAMMER2-SUPPLEMENT:** Execute the retained representative native inner plus three directory-engine namespace scopes using the existing harness; bind caller/mount/artifact identities, settle the retained permission evidence, preserve protected data and prove normal closes.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### ntfs

**Already done:** The new-root permissions correction is committed. The separate candidate passed four fresh-create product workflows with 48 foreign-access denials, the six component permission scopes, preservation of old-root metadata, and all four eleven-action NTFS namespace scopes. The installed RPM still predates the fix; delivery and installed-path verification are the remaining gap.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ntfs.md`
(report commit `b60469db2ce94c4ecdc0840f665b87ea7f702af4`). Detailed private index:
`target/goal-validation/pair-progress-20261128/opensuse/ntfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **NTFS-RELEASE:** Integrate the qualified correction into the released/native installed artifact with explicit source/component identity, then finish affected installed-path verification; reuse matching completed candidate gates and preserve ordinary-open metadata.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### exfat

**Already done:** The original native product/container/device qualification and recorded frontend/reboot coverage are complete for the identified configurations. Existing caller/foreign-user evidence applies only to its named scopes. The pair report identifies the still-uncovered namespace/permission supplement; no new filesystem implementation is required.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/exfat.md`
(report commit `90ded28a3c80fe498f6b9657c209ab854efc347d`). Detailed private index:
`target/goal-validation/pair-progress-20261128/opensuse/exfat/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **EXFAT-NAMESPACE:** Run the existing eleven-action probe as the intended caller on one normally opened native exFAT encrypted filesystem and gocryptfs, CryFS, Cryptomator backed by exFAT; bind mount/backing identity, require normal zero worker exits, unchanged protected data and normal closes,then consolidate the four receipts. Preserve established representative permission scope; no broad matrix repetition is required.

**Required result:** Complete these named tasks using the execution sequence and
benchmark below. Link each tag to the actual change/delivery/test/report evidence,
or state exactly what remains and which user decision or dependency blocks it.
No additional filesystem or method is assigned by the historical evidence index.

#### zfs

**Already done:** The original native product/container/device qualification and recorded frontend/reboot coverage are complete for the identified configurations. Existing caller/foreign-user evidence applies only to its named scopes. The pair report identifies the still-uncovered namespace/permission supplement; no new filesystem implementation is required.

**Evidence for that completed work:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/zfs.md`
(report commit `2d3a4e37fc6a10810f58f0bd1c8d4d14c3cf1587`). Detailed private index:
`target/goal-validation/pair-progress-20261128/opensuse/zfs/assessment.json`. Historical target/ paths resolve against the
canonical repository in section 2.

**Remaining tasks — your scope:**

- **ZFS-NAMESPACE:** Complete the retained four-scope eleven-action namespace supplement on one encrypted native ZFS mount and gocryptfs/CryFS/Cryptomator on ZFS backing, preserving caller/mount identity, ownership/permission observations, protected data, normal worker exit and normal closes.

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

New private evidence: `/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/opensuse/`
Use unique run IDs with preflight/build/cases/validation/logs/checkpoints/manifests.
Keep large logs, PDFs and binaries out of git. Read historical ignored evidence
from the canonical repository, not a fresh worktree's empty target/ directory.
Track human results in `DIRECTIVES/PLAN/HOST_FINISH_20261128/results/opensuse.md` in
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

For UFS2-APPLICABILITY, ordinary driver/cohort comparison and native disposable
samples stay in the main sequence with NTFS delivery and filesystem supplements.
Only genuinely needed deep-memory inspection or kernel injection/debugging goes
here, along with UFS2 cases that depend on it. Do not defer an ordinary applicability
decision or validation of an already-available eligible remedy.

For each queued operation record the exact assigned tag, what deep-memory or
kernel-injection/debugging technique is actually required, why ordinary evidence
is insufficient, owned disposable fixture and recovery/cleanup plan. Verify it
remains in the agreed scope. Run that operation and only its dependent validation;
retain failures and distinguish them from successful normal-close evidence. New
scope requires the user's answer; cut kernel inventions remain excluded. Pending
late work stays explicitly pending in the handback. A normal-stage milestone is
not full task completion while a required late operation remains outstanding.
