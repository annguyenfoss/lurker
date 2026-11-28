# Goal: finish the remaining Lurker work on FreeBSD

## 1. Context and goal

You are an independent Codex instance assigned only to **FreeBSD**, inventory
key **freebsd**. The user will give you this file and ask you to carry it out. Start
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
There are **9 retained pairs** and **1 FINISHED pairs** on this host.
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
| ext4 | 3/5 | 4/5 | Finish the retained tasks below |
| btrfs | 3/5 | 2/5 | Finish the retained tasks below |
| xfs | 3/5 | 2/5 | Finish the retained tasks below |
| apfs | FINISHED | 1/5 | Preserve closed scope |
| ufs1 | 3/5 | 4/5 | Finish the retained tasks below |
| ufs2 | 3/5 | 4/5 | Finish the retained tasks below |
| hammer2 | 3/5 | 4/5 | Finish the retained tasks below |
| ntfs | 3/5 | 4/5 | Finish the retained tasks below |
| exfat | 3/5 | 4/5 | Finish the retained tasks below |
| zfs | 3/5 | 4/5 | Finish the retained tasks below |

## 2. Prerequisites, tools and host access

- Canonical repository and historical evidence: `/home/adjutant/workspace/engineering/adjutant/lurker`.
- Your SSH target: `adjutant@freebsd-core-01`; expected FreeBSD/amd64.
  Resolve the actual inventory in scripts/remote-test/hosts.json. Use existing SSH
  configuration/agent/authorized keys. Buran permits scoped passwordless sudo;
  VM sudo credentials were supplied separately by the user, not in this tracked
  plan. Discover existing authorized root-key/sudo -n access before asking for
  credentials. If access actually fails for missing credentials, request secure
  user input in THIS instance; never put secrets in argv, commits or logs.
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
Only write `freebsd.json`; read peer files. Include session identity, host/worktree,
branch/full SHAs, current tags, actual jobs/run IDs, locks/retained fixtures,
absolute evidence paths, dependency requests, next action and terminal state.
Write via temporary sibling plus atomic rename; no passwords. Claim your host
with atomic mkdir `claims/freebsd` there, recording owner identity. An existing claim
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
helper capability fencing. Avoid collisions with macOS on native/lkl/*: request
shared-owner agreement for common interfaces and publish a versioned contract.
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


### Retained work packages

#### ext4 — Completion 3/5; fixed support 4/5

Installed native/file/device and PEFS/gocryptfs/CryFS ext4 lifecycles pass, but actual Cryptomator lifecycle/admission and affected delivery checks remain substantial; broader shutdown also retains a real GELI/ext4 writable-reopen failure. This is engineering work, not evidence-only consolidation.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ext4.md` (commit `cc44be7be0b942c65d1aa78bc61ab9912baf561f`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/freebsd/ext4/assessment.json`.

- **FREEBSD-CRYPTOMATOR-EXT4:** Complete the shared real native Cryptomator pilot and managed close/busy retry, ordinary core/build admission, then actual ext4 backing qualification; refresh disk/memory admission first.
  - Complexity: High. Real native Java/FUSE/provider lifecycle and authenticated close authority remain unexercised together; ordinary support and build factory still exclude FreeBSD.
- **EXT4-SHUTDOWN:** Complete retained broader shutdown qualification, including the actual GELI/ext4 writable-reopen failure and three blocked directory backings, using eligible application/configuration work while preserving failed fixtures.
  - Complexity: High. A broader cohort stalled and ext4 subsequently refused writable reopening; the separate ZFS/gocryptfs service reboot does not establish ext4 recovery or cause.
- **EXT4-DELIVERY:** Qualify affected methods, canonical package and CLI/helper/desktop after the retained changes; preserve prior passes under their original identities.
  - Complexity: Medium. Established package/frontend machinery can be reused, but changed lifecycle/backend behavior needs a frozen candidate and coordinated native replay.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/freebsd/ext4/ssh-observation.json`
- `target/goal-validation/pair-progress-20261128/freebsd/ext4/ssh-gates.json`
- `target/goal-validation/pair-progress-20261128/freebsd/ext4/ssh-methods-v2.json`
- `target/goal-validation/pair-progress-20261128/freebsd/ext4/local-review.json`

#### btrfs — Completion 3/5; fixed support 2/5

3/5: a native writable external driver and extensive custody/IPC primitives are demonstrated, but the service candidate is uncompiled source and standalone lifecycle, real worker/core-session admission and encrypted product/package qualification remain substantial engineering.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/btrfs.md` (commit `42f835160275b9583f473d284bbe2a9541418f1c`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/freebsd/btrfs/assessment.json`.

- **BTRFS-SERVICE-COMPOSITION:** Review and commit the preserved phase-A guardian source, compile it natively and execute its eleven dummy-worker cases plus affected primitive regressions. No native service compilation/result currently exists.
  - Complexity: Medium. The composition and focused test source already exist with frozen hashes, so the first step is a bounded native integration gate; failures may still expose state-machine or credential-stream defects.
- **BTRFS-CUSTODY-LIFECYCLE:** Implement standalone bootstrap/finalization and ACK policy, root-to-caller worker transition, character-provider custody, actual native ready/global-FSID-absence callbacks, and integration with the real LKL worker. Keep failed wait, flush, close and persistence results sticky and retain custody.
  - Complexity: High. The source currently accepts only login-user regular files and has no standalone exit/ACK contract. Real provider custody and privilege changes must preserve owned wait and storage ordering across failures.
- **BTRFS-CORE-ADMISSION:** Wire the guardian binding and authenticated live completion into the shared BSD Session/Registry and create/mount/normal-close/recovery lifecycle, with source/provider/process/status/boot identities and trusted external FUSE provider validation. Replace the existing guarded path only after this authority is demonstrated.
  - Complexity: High. The current Rust module supplies auxiliary status leases only. Journal recovery and authenticated guardian RPC must be integrated without releasing an encrypted mapping from clean-looking status bytes or vanished processes.
- **BTRFS-PRODUCT-QUALIFICATION:** Qualify actual encrypted Btrfs creation and read/write lifecycles through the applicable GELI/VeraCrypt container routes, followed by scoped device routes, ordinary reboot persistence, caller access and affected failure cases. Existing standalone/GELI driver controls do not qualify these product paths.
  - Complexity: High. A representative native driver route is proven, but actual product lifecycle, encryption/source-kind integration and reboot/failure behavior must be exercised against one candidate; this is substantial qualification, not a receipt edit.
- **BTRFS-RELEASE-FRONTENDS:** Stage and qualify the resulting exact candidate package, CLI and desktop/helper flows with documented administrator-installed prerequisites, and reconcile guarded/stale product wording with the admitted behavior.
  - Complexity: Medium. The architecture and packaging machinery exist; package/source provenance and helper/UI lifecycle checks follow the changed admission path and cannot be credited from the older installed binaries.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `crates/lurker-core/src/bsd/freebsd/filesystems.rs`
- `crates/lurker-core/src/bsd/freebsd/lkl.rs`
- `native/freebsd/lkl/guardian-service.h`
- `target/goal-validation/pair-progress-20261128/freebsd/btrfs/source-freeze-comparison.json`

#### xfs — Completion 3/5; fixed support 2/5

Native writable driver and guardian primitives are established, but uncompiled service composition, real worker/provider custody, core/session admission and product qualification remain substantial userspace engineering.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/xfs.md` (commit `79a9d4f039fbdd9cd530d59a509107abbb4a0f03`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/freebsd/xfs/assessment.json`.

- **XFS-GUARDIAN:** Finish and natively qualify service composition, standalone bootstrap/finalization/ACK, real worker progress, and native READY/global absence callbacks.
  - Complexity: High. Native primitives exist, but the uncompiled service still needs real worker and mount callbacks, owned exit, failure retention and terminal protocol composition.
- **XFS-CORE-CUSTODY:** Integrate trusted driver and live completion negotiation with persisted BSD session identities, root-to-caller transitions, GEOM provider custody, create/open/close/recovery and guarded admission.
  - Complexity: High. Cross-process persistent authority must preserve source/status/mount/process identities across privilege and GEOM lifetime boundaries and recovery.
- **XFS-ENCRYPTED-QUALIFICATION:** Qualify approved encrypted containers and applicable devices through the actual product, caller payload/namespace persistence, controls, normal closure, recovery and ordinary guest reboot.
  - Complexity: High. Multiple encryption and storage lifecycles remain unexecuted through the product; native diagnostics do not cover product shutdown and recovery.
- **XFS-PACKAGE-FRONTENDS:** Qualify installed CLI and desktop/helper, external host prerequisites, artifact provenance and affected packaging/install checks; reconcile documentation from results.
  - Complexity: Medium. Reuse existing package/frontend tooling while qualifying a newly integrated lifecycle and separately administrator-installed filesystem prerequisite.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/freebsd/xfs/source-review.json`
- `target/goal-validation/pair-progress-20261128/freebsd/xfs/ssh-inventory.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/xfs/ssh-raw-evidence.json`
- `target/goal-validation/pair-progress-20261128/freebsd/xfs/ssh-failure-controls.txt`

#### ufs1 — Completion 3/5; fixed support 4/5

Existing UFS1 native and directory routes have installed normal lifecycle passes; substantial shared FreeBSD real Cryptomator integration, affected product qualification and broader shutdown work remain. This is engineering work, not documentation-only consolidation.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ufs1.md` (commit `9906e5620094a8fa19c1ea9d7092ba645e00a29b`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/freebsd/ufs1/assessment.json`.

- **FREEBSD-CRYPTOMATOR-REAL:** Refresh the narrow disk/resource preflight and execute the retained real Cryptomator pilot; prove actual provider mount, payload persistence, native FSID normal close and busy retry. Prepared images, fake-resource interop and compile/list-only results do not cover this.
  - Complexity: High. First genuine mounted execution crosses Java FFM/FUSE, CryptoFS, authenticated Rust/Java close and native FSID ownership; existing tests use fake resources or only compile/list. Memory is sufficient but root/tmp have little margin.
- **UFS1-CRYPTOMATOR-PRODUCT:** After the real pilot establishes the route, finish retained Cryptomator integration and qualification on UFS1 directory backings, including the affected shipped package and CLI/helper/desktop behavior; ordinary FreeBSD Cryptomator admission is still disabled.
  - Complexity: High. Provider/control code exists, but admission, real UFS1 backing behavior, backend packaging and both frontend paths must agree on normal and failed lifecycle behavior; no current product pass covers Cryptomator.
- **FREEBSD-SHUTDOWN:** Finish retained broader ordinary shutdown qualification for the applicable native/directory cohort, including UFS1. Keep the failed 33-fixture stock shutdown and the successful explicitly configured single VeraCrypt/ZFS plus gocryptfs cohort separate.
  - Complexity: High. An actual broader shutdown stalled with a suspended VeraCrypt/ZFS pool. Correct ordering of nested folder, filesystem and encryption teardown must be established with ordinary documented configuration; one small configured reboot does not establish cohort coverage.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/freebsd/ufs1/ssh-observe.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ufs1/ssh-receipts.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ufs1/ssh-features.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ufs1/ssh-namespaces.txt`

#### ufs2 — Completion 3/5; fixed support 4/5

Installed native UFS2 methods pass, while real Cryptomator lifecycle, ordinary admission, affected product qualification and broader shutdown remain substantial technical work.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ufs2.md` (commit `27381ef084e51da729750aca5221947db246ebc1`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/freebsd/ufs2/assessment.json`.

- **UFS2-CRYPTOMATOR:** Refresh admission and run the actual native mounted Cryptomator pilot; resolve demonstrated lifecycle failures and admit ordinary UFS2 backing use.
  - Complexity: High. Actual Java/FUSE storage ownership, native FSID unmount and authenticated close remain unexercised together.
- **UFS2-PRODUCT:** Complete affected UFS2 method/source-kind, frontend/helper and installed package qualification after real Cryptomator integration; preserve existing qualified methods.
  - Complexity: Medium. Existing harnesses are reusable, but new backend admission must be qualified across sources, frontends and installed artifacts.
- **UFS2-SHUTDOWN:** Finish retained broader ordinary/configured shutdown and postboot persistence qualification across affected UFS2 chains; single ZFS service proof is insufficient.
  - Complexity: High. Nested directory/filesystem/encryption teardown must survive actual OS shutdown; the broad failure and narrow pass remain separate.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/freebsd/cases/container-final-expanded-d601bc5.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/device/final-direct-d601bc5.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/recovery-preserved-receipts/device-final-directories.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/recovery-preserved-receipts/reboot-final-state-v2.json`

#### hammer2 — Completion 3/5; fixed support 4/5

Existing HAMMER2 disk and directory methods are qualified within their recorded scope, but real FreeBSD Cryptomator integration/admission and affected candidate qualification remain substantial, together with retained broader ordinary shutdown qualification. This is technical work, not documentation-only closeout.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/hammer2.md` (commit `fb4aa480c5e7599c4df76f4c3478c4d41ea703d9`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/freebsd/hammer2/assessment.json`.

- **HAMMER2-CRYPTOMATOR:** Run the retained genuine FreeBSD Cryptomator mount/managed-normal-close/busy-retry pilot after fresh resource checks, resolve any actual runtime failures, then qualify HAMMER2 backing and complete ordinary core/builder admission. The native provider and client controls do not establish this product route.
  - Complexity: High. Actual native FileStore/FUSE creation, authenticated live completion, owned normal-unmount worker exit, JVM lifetime and busy retention must work together before enabling the presently excluded platform.
- **HAMMER2-CANDIDATE:** After native Cryptomator admission, finish its affected method, package and CLI/helper/desktop qualification using an identified candidate. Preserve the existing d601bc5 HAMMER2 passes and the separately tested PEFS placement guard; do not relabel them as results for new binaries.
  - Complexity: Medium. Existing package/frontends and mounted harnesses are reusable, but the new provider/runtime and core admission change shipped inputs and require focused native product validation.
- **HAMMER2-SHUTDOWN:** Finish the retained broader ordinary shutdown/reopen qualification covering the HAMMER2 native and directory methods with explicitly documented host setup. The one configured VeraCrypt/ZFS plus gocryptfs reboot does not cover that cohort; the failed stock shutdown and recovery remain separate.
  - Complexity: High. The original mixed-method shutdown stalled; orderly close sequencing and persisted HAMMER2 results need real multi-method qualification. Existing application/service integration is in scope; novel kernel repair is excluded.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/freebsd/hammer2/ssh-observation.json`
- `target/goal-validation/pair-progress-20261128/freebsd/hammer2/ssh-root-receipts.json`
- `target/goal-validation/pair-progress-20261128/freebsd/hammer2/ssh-final-receipts.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/cases/container-final-expanded-d601bc5.json`

#### ntfs — Completion 3/5; fixed support 4/5

Existing NTFS routes are usable and settled PEFS/CryFS limitations stay closed; real Cryptomator integration, affected product delivery and broader shutdown qualification remain substantial technical work.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ntfs.md` (commit `c093d2effaf14954063f55fdcd194b2d05e98033`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/freebsd/ntfs/assessment.json`.

- **NTFS-CRYPTOMATOR:** Refresh capacity; run the retained real managed-close pilot, resolve demonstrated application integration failures, and qualify actual Cryptomator on NTFS backing before product admission.
  - Complexity: High. Native ABI/provider and managed-close components exist but no real vault has proved startup ownership, payload persistence, busy retention and worker/engine disposal together.
- **NTFS-DELIVERY:** Qualify affected CLI/helper/desktop and packaged artifacts against a frozen integrated candidate; preserve existing installed-method passes.
  - Complexity: Medium. Established stager/install/frontend paths can be reused after integration; affected frozen-candidate validation remains.
- **NTFS-SHUTDOWN:** Finish retained broader ordinary shutdown/reopen qualification for applicable NTFS methods using the reviewed administrator setup; the small ZFS/gocryptfs reboot is scoped separately.
  - Complexity: High. The original 33-fixture shutdown stalled; the later configured two-layer reboot does not cover NTFS/all retained methods.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-preflight.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-inventory.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-receipts.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-ntfs-raw-evidence.json`

#### exfat — Completion 3/5; fixed support 4/5

Substantial Cryptomator native mounted integration and qualification remain; core admission is still disabled, no real pilot ran, and broader shutdown plus subsequent candidate qualification are retained. Existing exFAT GELI/VeraCrypt/gocryptfs lifecycles already pass. Settled PEFS/CryFS restrictions and cut kernel invention are excluded from new tasks.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/exfat.md` (commit `42536b2e40cbc24243c323a9e738720c7b2cea20`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/freebsd/exfat/assessment.json`.

- **EXFAT-CRYPTOMATOR:** Run the prepared real native pilot after refreshing resource admission; resolve mounted provider/normal-close/busy-retry findings, finish ordinary core/provider admission, and qualify retained exFAT backing workflows.
  - Complexity: High. Native ABI and fake controls exist, but real mounted lifecycle, direct native FSID close, authenticated worker completion, failure retention, and Rust/Java product admission still cross multiple components.
- **EXFAT-SHUTDOWN:** Complete retained broader ordinary shutdown and reopen qualification for eligible exFAT methods with supported administrator setup; preserve failed full-cohort and passing small configured-cohort results separately.
  - Complexity: Medium. Existing normal-close service and configured reboot provide a route, but broader backend/dependency order and persisted caller data require qualification; busy refusal cannot veto OS shutdown.
- **EXFAT-CANDIDATE:** Freeze the changed native candidate, complete affected method/CLI/helper/desktop/package qualification, and consolidate the report while retaining earlier passing artifact identities.
  - Complexity: Medium. Reuse existing native build, package and frontend procedures, but exercise the changed backend with consistent final artifacts rather than transferring old passes.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/freebsd/exfat/ssh-inventory.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/exfat/ssh-receipts.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/exfat/ssh-native-evidence.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/exfat/ssh-final-raw.txt`

#### zfs — Completion 3/5; fixed support 4/5

3/5: Existing GELI/VeraCrypt inner-ZFS and PEFS/gocryptfs/CryFS ZFS-backing product lifecycles are well advanced. Real Cryptomator/product admission and broader shutdown qualification remain substantial engineering; RAM maintenance removed the old memory hold but did not execute that work.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/zfs.md` (commit `9b4508f354f1af3bfd5dc713588a941c7b643e47`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/freebsd/zfs/assessment.json`.

- **ZFS-CRYPTOMATOR:** Run the retained real managed Cryptomator pilot on native ZFS backing, resolve any actual lifecycle findings, then finish ordinary product admission and affected ZFS method, installed-package, helper and desktop qualification.
  - Complexity: High. ABI/provider, authenticated managed-close and controller pieces exist, but no real mounted pilot has run and ordinary FreeBSD Cryptomator remains disabled. Actual JVM/FUSE drain, busy retention, successful worker exit, reopen and product/package/frontend admission form a substantial dependent integration batch.
- **ZFS-SHUTDOWN:** Finish the retained ZFS method/layer shutdown integration and qualification beyond the single configured VeraCrypt/ZFS plus gocryptfs cohort; preserve the stock-shutdown failure and use documented administrator prerequisites without inventing kernel repairs.
  - Complexity: Moderate to high. A normal explicit pool close and one configured reboot are proven. The earlier 33-fixture ordinary shutdown suspended the VeraCrypt/ZFS pool; the remaining method/layer cohort needs controlled native lifecycle qualification and any ordinary userspace/configuration correction it exposes, not merely report editing.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/freebsd/cases/container-final-expanded-d601bc5.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/device/final-direct-d601bc5.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/recovery-preserved-receipts/device-final-directories.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/recovery-preserved-receipts/reboot-final-state-v2.json`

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
  your worktree: `python scripts/remote-test.py start --hosts freebsd --suite workspace`.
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
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/freebsd/`
with clear preflight/build/cases/validation/logs/checkpoints/manifests and unique
run IDs. Use remote isolated source/staging and durable cache/build storage whose
location/capacity was measured. Large logs, binaries, PDFs and failed fixtures
stay uncommitted. Track concise human results in your worktree at
`DIRECTIVES/PLAN/HOST_FINISH_20261128/results/freebsd.md`, linking decisive raw receipts.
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
