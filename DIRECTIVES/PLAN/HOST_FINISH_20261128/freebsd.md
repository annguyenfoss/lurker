# FreeBSD: standalone host completion plan

Prepared: 2026-11-28. Planning baseline: `56587611dfe5f10a61f552d515701d29e43131f1`.
Execution: **NOT STARTED by this handoff**. Launch exactly one independent Codex instance for inventory
key `freebsd`, SSH `adjutant@freebsd-core-01`, expected FreeBSD/amd64.
Assigned remaining pairs: **9**; already FINISHED: **1**.
This file contains the full operating contract; no separate coordinator brief is
needed to understand its scope, order, dependencies or definition of done. Referenced
source and evidence must still be inspected before execution.

## Independent instance startup

The user starts a separate Codex instance and asks it to read this file and carry
it out. That is sufficient to begin this host's retained work under the constraints
below. No parent session, subagent API or live central coordinator is required.
Do not spawn children. Resolve cross-host dependencies through durable files;
report actual scope decisions to the user in THIS instance and continue other
unblocked tasks. Do not wait for messages from an absent parent agent.

Canonical repository (preserved source and historical evidence):
`/home/adjutant/workspace/engineering/adjutant/lurker`.
Your inventory key: **freebsd**. Your mandatory editable worktree:
`/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-freebsd`.
Your branch: `host-finish-20261128-freebsd`.
Shared private coordination root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/coordination`.

1. Inspect canonical HEAD/branch/status/index and read this plan first. Determine
   the common launch revision using:
   `git -C /home/adjutant/workspace/engineering/adjutant/lurker log -1 --format=%H -- DIRECTIVES/PLAN/freebsd_FINISH_20261128`.
   Save its full SHA as PLAN_BASE; confirm it contains this independent-startup
   section and all eleven plans. The old planning baseline at this file's top is
   historical, not a command to reset to it. Later product fixes arrive as named
   dependency commits. Record any launch-revision difference between peers before
   sharing artifacts; do not assume branches have identical inputs.
2. Create parent directories under the shared coordination root, then atomically
   mkdir `hosts/freebsd.claim` to claim this host. Write owner.json with unique
   session UUID, instance/local process identity and start time where available,
   timestamp, plan path, branch/worktree and remote host. Existing claim means
   inspect/resume/conflict: verify checkpoint and local/remote jobs/locks. Resume
   only your confirmed prior ownership or a proved terminal handover. Never steal
   a claim solely because it is old. Runner locks remain independent safeguards;
   this cooperative claim also covers custom SSH controllers.
3. Use git worktree add -b with the exact branch/path above and PLAN_BASE. If
   either already exists, inspect git worktree list, status/index, branch/owner
   and checkpoint; safely RESUME, never reset/delete or create a duplicate.
   ALL edits/staging/commits/runner dispatch happen in YOUR worktree. The canonical
   checkout and another host's worktree must not be edited. No independent merges
   to main or external pushes. Keep this plan loaded after changing directory.
4. Old ignored target/ evidence does NOT appear in a new worktree. Resolve every
   historical `target/goal-validation/...` or `target/remote-test/...` reference
   against the absolute CANONICAL repository above and read it there unchanged.
   Read tracked source from your worktree. Write NEW evidence to the canonical
   absolute `target/goal-validation/host-finish-20261128/freebsd/` with unique run
   subdirectories, or to your runner directory with an absolute checkpoint link.
   Do not infer evidence is missing from an empty new-worktree target/ directory.
5. Publish `status/freebsd.json` under the shared coordination root; only this owner
   writes that file, using a temporary sibling plus atomic rename. Record session
   UUID, worktree/branch, PLAN_BASE/current SHA, candidate/component hashes, tag
   states, real active jobs/run IDs/process identities, retained storage, absolute
   evidence/checkpoint paths, dependency requests and next action. Update at each
   milestone and before ending. Peers read these files, NOT your conversation.
6. Run the host preflight below, build the actual case ledger and execute the
   first unblocked milestone. Verify actual commands/resources/prerequisites
   before running preserved controllers. Startup alone is not a test pass.

### Independent cross-instance coordination

Use small durable requests/replies under the coordination root; never credentials
or raw transcript dumps. A requester alone writes `requests/REQUEST_UUID.json`;
the responding owner alone writes `replies/REQUEST_UUID-freebsd.json`. Use atomic
replacement. Include from/to host, path/tag, precise requested change or commit,
input identity and status. Check requests addressed to you and peer status at
milestones/dependency gates, without busy polling. If a peer is not launched,
record pending dependency and continue independent work; do not take over its host
or implement a conflicting fix just to avoid waiting.

Shared implementation authorities for this round:

- openSUSE: any NEW shared Linux NTFS behavior in linux_workflow.rs. Existing
  4cdd3e6 is already consumable; no peer reply is needed just to build/test it.
- Fedora: shared Linux UFS2 causal investigation and eligible prerequisite remedy.
- FreeBSD: common native/lkl protocol/runtime, shared BSD session integration and
  shared Cryptomator lifecycle/admission behavior.
- macOS: Darwin-specific adapters, service/provider and package integration.
- DragonFly: its ordinary userspace engine ports and OS-specific adapters.
- NetBSD: its retained ZFS fixture/controller/configuration and native adapters.
- Each host: its own reports/recipes and genuinely host-local packaging changes.

For overlapping folder.rs, bsd.rs, model/API/helper, shared builders/stagers or
docs, obtain a narrow path/hunk assignment from the primary behavior owner above
through a request/reply. FreeBSD owns common native/lkl interfaces; macOS consumes
a committed contract or negotiates explicit transfer. No default authority permits
overwriting another pending change. Worktree isolation prevents physical file
collisions; these assignments prevent duplicate incompatible implementations.

Publish ready fixes as full commit SHAs, prerequisite SHAs, affected paths/contracts,
branch, check/run IDs and evidence/artifact identities in your status/reply.
Recipients inspect and cherry-pick only named needed commits into THEIR worktree,
record the resulting SHA and run affected native target checks. Never copy an
uncommitted peer overlay or merge an entire branch blindly. On conflict preserve
both inputs and resolve with the owning request/reply; no reset/discard. Donor
passes do not qualify recipient installations. Record consumed dependencies and
revalidate affected cases if their contracts/inputs later change.

Use atomic mkdir for one of two cross-host heavy-job slots under the coordination
root: `capacity/slot-1.claim` or `capacity/slot-2.claim`, with owner/job metadata.
One heavy native build or VM-reboot batch per slot; one storage controller per
host. Measure actual hypervisor/guest capacity and reduce concurrency if needed.
Do not increase beyond two slots without a measured user-approved change. Recover
an old slot only after verifying the owning job/session is terminal; release only
your own completed slot. Do not hold capacity while waiting for code/dependencies.
Code/evidence review and light read-only preflight can continue without a slot.

No central merge session needs to run during host work. Finish/commit to YOUR
branch and publish exact results. Final cross-host integration/release is a later
user or user-designated-instance step; a host pass is not a combined release pass.
At handback mark status terminal, account for intentional retained fixtures/jobs
and release only your own cooperative claim after clean handover. Never delete
runner locks or detach failed fixtures merely to release a claim.

## Mission and non-negotiable boundaries

Finish this host's explicitly retained work, including implementation where needed,
qualified installed CLI and desktop/helper behavior, final validation and reporting.
This is an execution handoff prepared on 2026-11-28, not evidence that execution
has started. One independent instance owns this entire host, across its filesystems. Do not spawn
children or borrow another host without recorded ownership assignment. Six Linux distros
have six independent owners; shared Linux code still has one implementation.

Filesystem support scores below are FINAL researched capability ceilings copied
from the last snapshot. They can neither progress nor regress. Only Completion
changes. A fixed support 2/5, 3/5 or 4/5 can reach FINISHED. Do not add work to
chase support 5/5. Previously FINISHED pairs stay closed; missing old receipts do
not reopen them. Settled limitations are not a fresh implementation backlog.
Completion 5/5 means documentation/evidence consolidation ONLY: no remaining,
queued or running code or live engineering/test work. FINISHED additionally means
that consolidation is complete. Otherwise use 4/5 minor, 3/5 substantial, 2/5 major
work with a factual judgement, never an invented /4 scale.

Lurker is an encryption wrapper over native OS facilities, with CLI and Slint
(winit/software renderer) desktop over lurker-core. Desktop invokes the internal
helper, never the CLI. Bundle eligible independent encryption engines privately;
filesystem drivers/tools and FUSE remain administrator-installed prerequisites.
Use native decrypted disks/providers and normal OS formatting/mounting where
available. No VM/microVM, WSL, NFS/SMB/SSHFS or other network-mount compatibility
route qualifies, even if it works locally. Free/open-source, freeware, OS-provided,
and maintained/mature solutions qualify; paid-only and expiring trial software do
not. Source-available paid-store builds can be built from eligible source when
justified. Never elevate user-writable binaries or ancestors.

Use only established upstream/mainstream kernel/driver patches and documented
existing parameters/configuration, with exact provenance. No Lurker-invented
kernel code, ABI, hooks or experimental ports, including inside LKL. Normal
userspace core/helper/broker integration remains eligible. NetBSD/OpenBSD/
DragonFly timer_quiesce ABI work, NetBSD local syscall-bounds changes and proposed
novel kernel repairs are CUT; preserve historical files, never resume them.
New eligible custom kernel builds are last-stage work after ordinary-route
assessment/reporting; do not mistake this plan for an exception. Reuse explicitly
qualified existing kernel/module cohorts where this plan requires them.

The current task is finishing retained work, not restarting the full matrix from
zero. Preserve previous passes under their actual source/artifact identities.
Run the smallest sufficient affected checks, then the required affected final
candidate matrix. Broaden only for demonstrated shared impact. No new cipher,
backend, frontend mode or arbitrary stress/power-loss campaign is implied.

## Required reading and source precedence

Before edits read AGENTS.md, DIRECTIVES/LLM/CODEBASE.md, DEVELOPMENT.md,
FILESYSTEM_QUALIFICATION.md and relevant ENCRYPTION.md sections. Also inspect
DIRECTIVES/PLAN/KERNEL_SCOPE_RECONCILIATION_20261128.md,
DIRECTIVES/PLAN/CROSS_PLATFORMS.md, this host's pair reports listed below and its
NATIVE_FRESH_20261127 results. Latest explicit user rules and immutable support
snapshot override stale pending/running labels or historical roadmap wording.
For transport eligibility use the current native-round rules and actual transport;
an older FUSE-T SMB recommendation does not qualify a network route.
Use docs/remote-testing.md for runner mechanics. Read packaging/backend docs only
for the actual changed path. Do not apply unrelated dirty ENCRYPTION.md edits as
new scope; preserve them and resolve concrete conflicts through durable peer requests (or the user for scope decisions).

## Ownership, shared code and atomic commits

Inspect your assigned worktree AND index before edits/staging. Only your host
worktree is writable for code/docs; the canonical checkout is preserved input
with unrelated dirty/untracked WIP. Never git add -A, reset, clean, stash others'
work, amend or squash. Commit each ready atomic change immediately with directly
required supporting checks/docs, staging only your own paths/hunks. Branch
isolation does not waive shared-path ownership above.

FreeBSD only: this handoff authorizes REVIEWED COPYING of the specifically
retained phase-A WIP inputs from the canonical checkout into your own worktree:
`native/freebsd/lkl/guardian-service.h`,
`native/freebsd/lkl/guardian-platform.h`, and
`native/freebsd/lkl/tests/guardian-service-control.c`.
Capture original hashes, compare with the preserved input manifest, review the
actual diff, then adapt and commit in your branch. The canonical originals must
remain byte-for-byte unchanged. Different hashes require input reconciliation,
not blind adoption. No other dirty source is automatically adopted; obtain a
specific owner/user scope decision. Cut BSD kernel WIP remains historical.

Use the durable authority/request/reply protocol above; do not wait for an absent
parent. Give milestone updates in this instance and save durable checkpoints for
peers/resume. No main merge, external push or public release is authorized here.

## First execution gate: establish facts without disturbing fixtures

1. Save HEAD, git status/index, owned path hashes and the relevant assessment
   timestamps. Resolve the inventory key in scripts/remote-test/hosts.json; use
   existing SSH authentication, never copy credentials or put secrets in argv,
   logs, commits or manifests. Discover existing authorized SSH/root-key and
   sudo -n routes; do not assume a new instance knows a password from another
   chat. If authentication actually requires missing credentials, request secure
   user input in this instance, never store it in the plan/status or command argv.
   Use argv arrays and bounded timeouts; remote BSD
   shell scripts go to explicit /bin/sh -s. Inspect scripts before executing them.
2. Confirm exclusive host/domain ownership using the atomic claim above.
   Reconcile runner jobs and custom/root workers, PID birth/boot,
   locks, mounts, encrypted mappings, loop/vnd/md devices, physical-disk serials,
   existing sessions and pending shutdown hooks. Do not trust an old running label
   or absence of a single PID. Retained mounts are not automatically stale.
3. Capture OS/release/kernel/boot, driver/FUSE versions and contracts, installed
   package/source/component hashes and actual user IDs. Recheck assessed facts;
   dates and versions below are observations, not guaranteed current state.
4. Measure RAM/swap and free space for /, /tmp, source, fixture volume, Cargo
   cache/target and native cache, resolving symlinks. Plan peak link/archive space.
   One active storage/build controller per host. Start with at most two Cargo
   workers and the shared capacity slots for simultaneous heavy hosts.
   Do not lower safety floors to start a build or fill root/tmp.
5. Inventory OS/driver/tool updates versus the prior approved update receipts.
   Complete genuinely pending updates/install missing eligible dependencies in a
   recorded maintenance window before freezing a candidate. Do not perform an
   unrecorded blanket upgrade that invalidates qualified module/kernel cohorts.
   VM updates/reboots are authorized with coordinated job/storage ownership;
   Buran must NEVER reboot/shut down, including updates. Record reboot-required
   macOS changes pending. Restore a matching module/cohort or retain conditional
   evidence rather than claiming old results validate new kernel bytes.
6. Publish checkpoint: baseline, actual state, planned cases, available resources,
   exact next action and any dependency. Do not run a legacy controller unchanged
   if it has a stale device, root, executable, source or identity assumption.

## Build, test and evidence contract

All engineering tests, Rust/Python tests and native builds run on the assigned
remote host, never on the local workstation. Build as login user with existing managed
uv/rustup/nvm toolchains; honor approved BSD package exceptions. Commit source
before remote-test dispatch. Typical workspace dispatch from the owning worktree:
`python scripts/remote-test.py start --hosts freebsd --suite workspace`.
Record returned RUN_ID, collect/inspect persisted state, and retrieve named failed
logs (at most 40 lines/8 KiB in messages). Check actual recipe stage names first.
Workspace/core suites compile and unit-test only; native encryption, packaging
and installed qualification need reviewed host-specific --spec recipes. Inspect
scripts/build-*-package.py, scripts/stage-unix.py and host build history for actual
supported flags; do not invent a command line. Reuse exact-input caches and
qualified upstream engine/runtime artifacts, not just a similarly named binary.

Batch compatible fixes, freeze one candidate per batch and build/stage once per
required target. Keep source SHA, Cargo.lock, toolchain/features/profile, external
source pins/patch hashes, package and CLI/helper/desktop/engine/driver hashes,
product-vs-harness revisions and prerequisite versions. Root-authorized execution
uses an administrator-controlled installed/staged path. Development, staged and
installed results are distinct. A compile/list-only/dummy-worker success does not
admit a real provider or mounted product route.

Construct a case ledger BEFORE execution from each retained tag below and its
actual prior controller: filesystem; backend; inner-vs-directory-backing role;
container/device; caller UID/GID; frontend; privileges; prerequisite/cohort;
expected behavior; evidence pointer. Enumerate applicable cases from retained
scope and current approved profiles, not an imagined all-backend Cartesian product.
Explicitly mark prior qualified/carried-forward, to-run, blocked, settled limitation
or not-applicable with a reason. Keep one shared-engine milestone feeding many
filesystem rows instead of rebuilding the engine for each pair.

Containers first, then affected disposable device cases. Reuse pin-hashed payloads
bitcoin.pdf, ethereum.pdf, transformer.pdf (or documented legacy lamport.pdf) and
page.txt; do not redownload identical inputs. Prove actual native RW source and
mount identity, then write -> sync -> normal close -> reopen/verify -> append/new
file -> normal close/reopen -> verify all five hashes. Run retained namespace
operations through scripts/test-mounted-namespace.py and the frozen reviewed host
controller: mkdir/write/read/file+directory/cross-parent rename/unlink/rmdir,
absence after reopening and protected-data hashes, real worker exit codes.
For permissions prove real/effective UID/GID, caller success and foreign denial
with traversable ancestors and no extra capabilities; metadata alone is not an
access test. Never chmod the fixture in the harness to manufacture a product pass.
Preserve old-root metadata on ordinary open.

Quickly record ACL/ownership/permissions and journal/CoW supported/unsupported/
unknown/not-applicable where relevant. Reuse valid prior observations. Do not
expand into exhaustive filesystem certification. Wrong credentials, duplicates,
aliases, overwrite refusal, busy/signal/failed close and recovery are required
where changed behavior or the retained cases make them relevant. Native tools,
upstream controls and actual packaged CLI/helper flows remain distinct evidence.
Desktop uses helper directly; invoke the existing real callback/launch/UI proof
as appropriate, not a fake shell-to-CLI substitute.

When a suspected external failure occurs, preserve original fixture and diagnose
on a separate disposable copy. Compare pinned UNMODIFIED upstream under equivalent
OS/transport/credential/privilege/workload conditions. Distinguish hypotheses from
causes; capture the actual failed syscall/process exit where needed. Use an
eligible confirmed fix, or a precise demonstrated limitation only when consistent
with approved scope. Do not silently relabel a broken required route unavailable
to claim completion. A genuinely unresolved required task stays unfinished.

VM reboot is ordinary OS shutdown with exact owned fixtures and pre/post boot
IDs; preserve recovery metadata and collect pre-import state. No forced import,
repair, forced unmount, broad pkill or power cut counts as a normal pass. On Buran
use extra close/reopen and record OS reboot unexercised. Reuse the authorized small
qcow2 test disk after verifying libvirt domain, serial, geometry and all consumers;
never assume /dev/vdb is disposable. Toshiba 128GB USB samples are macOS-only,
limited, and unnecessary unless a changed device path requires one. Never touch
internal/system disks or unrelated storage.

Private evidence layout (gitignored):
`target/goal-validation/host-finish-20261128/freebsd/{preflight,checkpoints,build,cases,validation,logs,manifests}/`.
Use remote `/tmp/lurker-host-finish-20261128-freebsd/RUN_ID/` for isolated source/job
state only if space/lifetime fit; put durable large artifacts under an inventoried
host cache or /srv/build/lurker-host-finish-20261128-freebsd/ when appropriate.
Do not move an existing fixture by guessing a destination. Preserve originals and
failed attempts. Keep raw logs/payloads/binaries out of git. Track concise human
results in DIRECTIVES/PLAN/HOST_FINISH_20261128/results/freebsd.md and update affected
pair report references without rewriting history. Atomic commits as work lands.

Each result records case/tag, expected/observed behavior, status, source/harness
SHA, host/boot, artifacts/prerequisites, command/log hashes, five payload digests,
actual identities, cleanup and limitation. A lost SSH connection is unknown until
reconciled, not a pass or instruction to restart. Stop only exact owned workers
through their controller, retaining failed sessions when lifecycle requires it.

## Checkpoints, final validation and definition of done

After each ready commit/milestone send a short row: host, filesystem/tags, source
SHA, run ID, passed/failed/blocked counts, evidence path, resource state, next
step and dependency. Save that checkpoint before context loss. Continue independent
pairs while another dependency waits. Do not send entire transcripts or ask to
repeat already authorized reversible routine work. Raise a concrete required
scope/ownership decision with evidence when it genuinely blocks progress.

For changed Rust/shared product code run cargo check --workspace and cargo test
--workspace remotely, plus relevant native/backend/build/package checks. For
isolated desktop-only code at least cargo test -p lurker-desktop. Assert the
relevant tests actually executed; record ignored tests, not assumed coverage.
Use meaningful regression checks for changed semantics, not tests mirroring code.
Documentation-only commits need diff/reference review, not a needless rebuild.

Before each pair closes, map EVERY retained tag to a terminal result or an
explicit approved bounded limitation; independently inspect raw decisive receipts,
source/package/component hashes, real installed CLI/helper/desktop behavior and
normal cleanup. Re-run only affected final-candidate cases whose inputs changed;
carry unchanged results with exact provenance. If shared integration changes
other hosts/pairs, publish a durable impact notice and qualify that affected scope before
release. The eventual integration owner handles the combined final candidate/integration decision.
Previously FINISHED classifications remain closed; any new concrete regression
must be reported separately with matching before/after evidence.

Pair FINISHED requires all retained engineering/tests complete plus committed
findings, limitations, evidence index and report. Host done requires all its
retained pairs closed, pending maintenance/config choices honestly reconciled,
final inventory compared with preflight (sessions/devices/hooks/authorization/
packages/scratch), no unaccounted worker, and a concise reproducible handoff.
Preserve intentionally retained failed fixtures with owner/reason/next action.
Use Completion 5/5 only during the final docs-only interval. Do not claim success
merely because an agent stopped, a driver compiled or one encryption method passed.

## Fixed baseline and closure protection

| Filesystem | Starting Completion | Final filesystem support | Assigned action |
| --- | --- | --- | --- |
| ext4 | 3/5 | 4/5 | Finish retained tags below |
| btrfs | 3/5 | 2/5 | Finish retained tags below |
| xfs | 3/5 | 2/5 | Finish retained tags below |
| apfs | FINISHED | 1/5 | Preserve closed scope |
| ufs1 | 3/5 | 4/5 | Finish retained tags below |
| ufs2 | 3/5 | 4/5 | Finish retained tags below |
| hammer2 | 3/5 | 4/5 | Finish retained tags below |
| ntfs | 3/5 | 4/5 | Finish retained tags below |
| exfat | 3/5 | 4/5 | Finish retained tags below |
| zfs | 3/5 | 4/5 | Finish retained tags below |

Source of support: DIRECTIVES/PLAN/LAST_STATUS_BEFORE_GOL_CRASH.md. Latest
completion baseline: DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/REPORT.md, consolidated
in commit 56587611dfe5f10a61f552d515701d29e43131f1. Pair assessment timestamps are
historical read-only observations, not new live-test receipts.

## Ordered host work and dependency graph

Nine retained pairs share three engineering tracks. Do not build Cryptomator or a
guardian nine times. Complete shared prerequisites, prove one representative
native route, then qualify actual backing/inner-filesystem rows individually.

### A. Resource/fixture gate and real Cryptomator pilot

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

### B. Shared Btrfs/XFS external driver and guardian integration

Read native/freebsd/lkl/{README.md,guardian-platform.h,guardian-service.h}, the
service control, native/lkl/{guardian-runtime.h,guardian-protocol.h}, and
crates/lurker-core/src/bsd/freebsd/{lkl.rs,filesystems.rs}, shared bsd.rs.
Existing final12 external-driver controls passed regular-file and GELI-512 I/O,
flush/error/checked-halt. They did NOT qualify Lurker product admission.
The phase-A service/control are pre-existing untracked WIP and platform glue is
dirty: follow the reviewed WIP-copy procedure above before editing your copy.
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
recorded shared-path ownership for common interfaces and publish a versioned contract.
Keep product guards until real admission conditions pass. Qualify encrypted
Btrfs/XFS containers through approved GELI/VeraCrypt paths first, then applicable
owned devices, persistence, caller/foreign/namespace, failure/recovery and exact
installed package/helper/desktop. External driver/FUSE stays outside Lurker.
Use only admitted official Ports inputs and documented build adaptations; do not
extend an embedded kernel ABI or invent a kernel shutdown fix.

### C. Broader orderly shutdown and ext4 failure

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

## Pair-by-pair work packages and acceptance mapping

### ext4: Completion 3/5; fixed support 4/5

**Starting judgement:** Installed native/file/device and PEFS/gocryptfs/CryFS ext4 lifecycles pass, but actual Cryptomator lifecycle/admission and affected delivery checks remain substantial; broader shutdown also retains a real GELI/ext4 writable-reopen failure. This is engineering work, not evidence-only consolidation.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ext4.md` (report commit `cc44be7be0b942c65d1aa78bc61ab9912baf561f`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/freebsd/ext4/assessment.json`.

- **FREEBSD-CRYPTOMATOR-EXT4** — Complete the shared real native Cryptomator pilot and managed close/busy retry, ordinary core/build admission, then actual ext4 backing qualification; refresh disk/memory admission first.
  - Complexity: High. Real native Java/FUSE/provider lifecycle and authenticated close authority remain unexercised together; ordinary support and build factory still exclude FreeBSD.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **EXT4-SHUTDOWN** — Complete retained broader shutdown qualification, including the actual GELI/ext4 writable-reopen failure and three blocked directory backings, using eligible application/configuration work while preserving failed fixtures.
  - Complexity: High. A broader cohort stalled and ext4 subsequently refused writable reopening; the separate ZFS/gocryptfs service reboot does not establish ext4 recovery or cause.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **EXT4-DELIVERY** — Qualify affected methods, canonical package and CLI/helper/desktop after the retained changes; preserve prior passes under their original identities.
  - Complexity: Medium. Established package/frontend machinery can be reused, but changed lifecycle/backend behavior needs a frozen candidate and coordinated native replay.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/freebsd/ext4/ssh-observation.json`
- `target/goal-validation/pair-progress-20261128/freebsd/ext4/ssh-gates.json`
- `target/goal-validation/pair-progress-20261128/freebsd/ext4/ssh-methods-v2.json`
- `target/goal-validation/pair-progress-20261128/freebsd/ext4/local-review.json`

### btrfs: Completion 3/5; fixed support 2/5

**Starting judgement:** 3/5: a native writable external driver and extensive custody/IPC primitives are demonstrated, but the service candidate is uncompiled source and standalone lifecycle, real worker/core-session admission and encrypted product/package qualification remain substantial engineering.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/btrfs.md` (report commit `42f835160275b9583f473d284bbe2a9541418f1c`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/freebsd/btrfs/assessment.json`.

- **BTRFS-SERVICE-COMPOSITION** — Review and commit the preserved phase-A guardian source, compile it natively and execute its eleven dummy-worker cases plus affected primitive regressions. No native service compilation/result currently exists.
  - Complexity: Medium. The composition and focused test source already exist with frozen hashes, so the first step is a bounded native integration gate; failures may still expose state-machine or credential-stream defects.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **BTRFS-CUSTODY-LIFECYCLE** — Implement standalone bootstrap/finalization and ACK policy, root-to-caller worker transition, character-provider custody, actual native ready/global-FSID-absence callbacks, and integration with the real LKL worker. Keep failed wait, flush, close and persistence results sticky and retain custody.
  - Complexity: High. The source currently accepts only login-user regular files and has no standalone exit/ACK contract. Real provider custody and privilege changes must preserve owned wait and storage ordering across failures.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **BTRFS-CORE-ADMISSION** — Wire the guardian binding and authenticated live completion into the shared BSD Session/Registry and create/mount/normal-close/recovery lifecycle, with source/provider/process/status/boot identities and trusted external FUSE provider validation. Replace the existing guarded path only after this authority is demonstrated.
  - Complexity: High. The current Rust module supplies auxiliary status leases only. Journal recovery and authenticated guardian RPC must be integrated without releasing an encrypted mapping from clean-looking status bytes or vanished processes.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **BTRFS-PRODUCT-QUALIFICATION** — Qualify actual encrypted Btrfs creation and read/write lifecycles through the applicable GELI/VeraCrypt container routes, followed by scoped device routes, ordinary reboot persistence, caller access and affected failure cases. Existing standalone/GELI driver controls do not qualify these product paths.
  - Complexity: High. A representative native driver route is proven, but actual product lifecycle, encryption/source-kind integration and reboot/failure behavior must be exercised against one candidate; this is substantial qualification, not a receipt edit.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **BTRFS-RELEASE-FRONTENDS** — Stage and qualify the resulting exact candidate package, CLI and desktop/helper flows with documented administrator-installed prerequisites, and reconcile guarded/stale product wording with the admitted behavior.
  - Complexity: Medium. The architecture and packaging machinery exist; package/source provenance and helper/UI lifecycle checks follow the changed admission path and cannot be credited from the older installed binaries.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `crates/lurker-core/src/bsd/freebsd/filesystems.rs`
- `crates/lurker-core/src/bsd/freebsd/lkl.rs`
- `native/freebsd/lkl/guardian-service.h`
- `target/goal-validation/pair-progress-20261128/freebsd/btrfs/source-freeze-comparison.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/lkl-driver-final12/lkl-final12-evidence.tar.gz`
- `target/goal-validation/pair-progress-20261128/freebsd/btrfs/raw-log-samples.json`
- 5 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### xfs: Completion 3/5; fixed support 2/5

**Starting judgement:** Native writable driver and guardian primitives are established, but uncompiled service composition, real worker/provider custody, core/session admission and product qualification remain substantial userspace engineering.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/xfs.md` (report commit `79a9d4f039fbdd9cd530d59a509107abbb4a0f03`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/freebsd/xfs/assessment.json`.

- **XFS-GUARDIAN** — Finish and natively qualify service composition, standalone bootstrap/finalization/ACK, real worker progress, and native READY/global absence callbacks.
  - Complexity: High. Native primitives exist, but the uncompiled service still needs real worker and mount callbacks, owned exit, failure retention and terminal protocol composition.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **XFS-CORE-CUSTODY** — Integrate trusted driver and live completion negotiation with persisted BSD session identities, root-to-caller transitions, GEOM provider custody, create/open/close/recovery and guarded admission.
  - Complexity: High. Cross-process persistent authority must preserve source/status/mount/process identities across privilege and GEOM lifetime boundaries and recovery.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **XFS-ENCRYPTED-QUALIFICATION** — Qualify approved encrypted containers and applicable devices through the actual product, caller payload/namespace persistence, controls, normal closure, recovery and ordinary guest reboot.
  - Complexity: High. Multiple encryption and storage lifecycles remain unexecuted through the product; native diagnostics do not cover product shutdown and recovery.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **XFS-PACKAGE-FRONTENDS** — Qualify installed CLI and desktop/helper, external host prerequisites, artifact provenance and affected packaging/install checks; reconcile documentation from results.
  - Complexity: Medium. Reuse existing package/frontend tooling while qualifying a newly integrated lifecycle and separately administrator-installed filesystem prerequisite.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/freebsd/xfs/source-review.json`
- `target/goal-validation/pair-progress-20261128/freebsd/xfs/ssh-inventory.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/xfs/ssh-raw-evidence.json`
- `target/goal-validation/pair-progress-20261128/freebsd/xfs/ssh-failure-controls.txt`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/lkl-driver-final12/result.json`
- `native/freebsd/lkl/guardian-service.h`
- 2 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ufs1: Completion 3/5; fixed support 4/5

**Starting judgement:** Existing UFS1 native and directory routes have installed normal lifecycle passes; substantial shared FreeBSD real Cryptomator integration, affected product qualification and broader shutdown work remain. This is engineering work, not documentation-only consolidation.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ufs1.md` (report commit `9906e5620094a8fa19c1ea9d7092ba645e00a29b`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/freebsd/ufs1/assessment.json`.

- **FREEBSD-CRYPTOMATOR-REAL** — Refresh the narrow disk/resource preflight and execute the retained real Cryptomator pilot; prove actual provider mount, payload persistence, native FSID normal close and busy retry. Prepared images, fake-resource interop and compile/list-only results do not cover this.
  - Complexity: High. First genuine mounted execution crosses Java FFM/FUSE, CryptoFS, authenticated Rust/Java close and native FSID ownership; existing tests use fake resources or only compile/list. Memory is sufficient but root/tmp have little margin.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **UFS1-CRYPTOMATOR-PRODUCT** — After the real pilot establishes the route, finish retained Cryptomator integration and qualification on UFS1 directory backings, including the affected shipped package and CLI/helper/desktop behavior; ordinary FreeBSD Cryptomator admission is still disabled.
  - Complexity: High. Provider/control code exists, but admission, real UFS1 backing behavior, backend packaging and both frontend paths must agree on normal and failed lifecycle behavior; no current product pass covers Cryptomator.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **FREEBSD-SHUTDOWN** — Finish retained broader ordinary shutdown qualification for the applicable native/directory cohort, including UFS1. Keep the failed 33-fixture stock shutdown and the successful explicitly configured single VeraCrypt/ZFS plus gocryptfs cohort separate.
  - Complexity: High. An actual broader shutdown stalled with a suspended VeraCrypt/ZFS pool. Correct ordering of nested folder, filesystem and encryption teardown must be established with ordinary documented configuration; one small configured reboot does not establish cohort coverage.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/freebsd/ufs1/ssh-observe.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ufs1/ssh-receipts.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ufs1/ssh-features.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ufs1/ssh-namespaces.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ufs1/ssh-retained-sessions.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ufs1/inspected-evidence.json`
- 3 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ufs2: Completion 3/5; fixed support 4/5

**Starting judgement:** Installed native UFS2 methods pass, while real Cryptomator lifecycle, ordinary admission, affected product qualification and broader shutdown remain substantial technical work.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ufs2.md` (report commit `27381ef084e51da729750aca5221947db246ebc1`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/freebsd/ufs2/assessment.json`.

- **UFS2-CRYPTOMATOR** — Refresh admission and run the actual native mounted Cryptomator pilot; resolve demonstrated lifecycle failures and admit ordinary UFS2 backing use.
  - Complexity: High. Actual Java/FUSE storage ownership, native FSID unmount and authenticated close remain unexercised together.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **UFS2-PRODUCT** — Complete affected UFS2 method/source-kind, frontend/helper and installed package qualification after real Cryptomator integration; preserve existing qualified methods.
  - Complexity: Medium. Existing harnesses are reusable, but new backend admission must be qualified across sources, frontends and installed artifacts.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **UFS2-SHUTDOWN** — Finish retained broader ordinary/configured shutdown and postboot persistence qualification across affected UFS2 chains; single ZFS service proof is insufficient.
  - Complexity: High. Nested directory/filesystem/encryption teardown must survive actual OS shutdown; the broad failure and narrow pass remain separate.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/freebsd/cases/container-final-expanded-d601bc5.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/device/final-direct-d601bc5.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/recovery-preserved-receipts/device-final-directories.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/recovery-preserved-receipts/reboot-final-state-v2.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/build/cryptomator-real-compile-freeze2-v2/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/build/cryptomator-managed-core/native-v3/native-java-rust-interop.log`
- 6 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### hammer2: Completion 3/5; fixed support 4/5

**Starting judgement:** Existing HAMMER2 disk and directory methods are qualified within their recorded scope, but real FreeBSD Cryptomator integration/admission and affected candidate qualification remain substantial, together with retained broader ordinary shutdown qualification. This is technical work, not documentation-only closeout.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/hammer2.md` (report commit `fb4aa480c5e7599c4df76f4c3478c4d41ea703d9`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/freebsd/hammer2/assessment.json`.

- **HAMMER2-CRYPTOMATOR** — Run the retained genuine FreeBSD Cryptomator mount/managed-normal-close/busy-retry pilot after fresh resource checks, resolve any actual runtime failures, then qualify HAMMER2 backing and complete ordinary core/builder admission. The native provider and client controls do not establish this product route.
  - Complexity: High. Actual native FileStore/FUSE creation, authenticated live completion, owned normal-unmount worker exit, JVM lifetime and busy retention must work together before enabling the presently excluded platform.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **HAMMER2-CANDIDATE** — After native Cryptomator admission, finish its affected method, package and CLI/helper/desktop qualification using an identified candidate. Preserve the existing d601bc5 HAMMER2 passes and the separately tested PEFS placement guard; do not relabel them as results for new binaries.
  - Complexity: Medium. Existing package/frontends and mounted harnesses are reusable, but the new provider/runtime and core admission change shipped inputs and require focused native product validation.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **HAMMER2-SHUTDOWN** — Finish the retained broader ordinary shutdown/reopen qualification covering the HAMMER2 native and directory methods with explicitly documented host setup. The one configured VeraCrypt/ZFS plus gocryptfs reboot does not cover that cohort; the failed stock shutdown and recovery remain separate.
  - Complexity: High. The original mixed-method shutdown stalled; orderly close sequencing and persisted HAMMER2 results need real multi-method qualification. Existing application/service integration is in scope; novel kernel repair is excluded.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/freebsd/hammer2/ssh-observation.json`
- `target/goal-validation/pair-progress-20261128/freebsd/hammer2/ssh-root-receipts.json`
- `target/goal-validation/pair-progress-20261128/freebsd/hammer2/ssh-final-receipts.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/cases/container-final-expanded-d601bc5.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/device/final-direct-d601bc5.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/pefs-placement-product-proof-result.json`
- 7 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ntfs: Completion 3/5; fixed support 4/5

**Starting judgement:** Existing NTFS routes are usable and settled PEFS/CryFS limitations stay closed; real Cryptomator integration, affected product delivery and broader shutdown qualification remain substantial technical work.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/ntfs.md` (report commit `c093d2effaf14954063f55fdcd194b2d05e98033`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/freebsd/ntfs/assessment.json`.

- **NTFS-CRYPTOMATOR** — Refresh capacity; run the retained real managed-close pilot, resolve demonstrated application integration failures, and qualify actual Cryptomator on NTFS backing before product admission.
  - Complexity: High. Native ABI/provider and managed-close components exist but no real vault has proved startup ownership, payload persistence, busy retention and worker/engine disposal together.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **NTFS-DELIVERY** — Qualify affected CLI/helper/desktop and packaged artifacts against a frozen integrated candidate; preserve existing installed-method passes.
  - Complexity: Medium. Established stager/install/frontend paths can be reused after integration; affected frozen-candidate validation remains.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **NTFS-SHUTDOWN** — Finish retained broader ordinary shutdown/reopen qualification for applicable NTFS methods using the reviewed administrator setup; the small ZFS/gocryptfs reboot is scoped separately.
  - Complexity: High. The original 33-fixture shutdown stalled; the later configured two-layer reboot does not cover NTFS/all retained methods.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-preflight.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-inventory.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-receipts.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-ntfs-raw-evidence.json`
- `target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-options-results.json`
- `target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-final-state.txt`
- 11 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### exfat: Completion 3/5; fixed support 4/5

**Starting judgement:** Substantial Cryptomator native mounted integration and qualification remain; core admission is still disabled, no real pilot ran, and broader shutdown plus subsequent candidate qualification are retained. Existing exFAT GELI/VeraCrypt/gocryptfs lifecycles already pass. Settled PEFS/CryFS restrictions and cut kernel invention are excluded from new tasks.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/exfat.md` (report commit `42536b2e40cbc24243c323a9e738720c7b2cea20`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/freebsd/exfat/assessment.json`.

- **EXFAT-CRYPTOMATOR** — Run the prepared real native pilot after refreshing resource admission; resolve mounted provider/normal-close/busy-retry findings, finish ordinary core/provider admission, and qualify retained exFAT backing workflows.
  - Complexity: High. Native ABI and fake controls exist, but real mounted lifecycle, direct native FSID close, authenticated worker completion, failure retention, and Rust/Java product admission still cross multiple components.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **EXFAT-SHUTDOWN** — Complete retained broader ordinary shutdown and reopen qualification for eligible exFAT methods with supported administrator setup; preserve failed full-cohort and passing small configured-cohort results separately.
  - Complexity: Medium. Existing normal-close service and configured reboot provide a route, but broader backend/dependency order and persisted caller data require qualification; busy refusal cannot veto OS shutdown.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **EXFAT-CANDIDATE** — Freeze the changed native candidate, complete affected method/CLI/helper/desktop/package qualification, and consolidate the report while retaining earlier passing artifact identities.
  - Complexity: Medium. Reuse existing native build, package and frontend procedures, but exercise the changed backend with consistent final artifacts rather than transferring old passes.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/freebsd/exfat/ssh-inventory.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/exfat/ssh-receipts.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/exfat/ssh-native-evidence.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/exfat/ssh-final-raw.txt`
- `target/goal-validation/pair-progress-20261128/freebsd/exfat/local-exfat-receipts.json`
- `target/goal-validation/pair-progress-20261128/freebsd/exfat/local-evidence-index.json`
- 4 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### zfs: Completion 3/5; fixed support 4/5

**Starting judgement:** 3/5: Existing GELI/VeraCrypt inner-ZFS and PEFS/gocryptfs/CryFS ZFS-backing product lifecycles are well advanced. Real Cryptomator/product admission and broader shutdown qualification remain substantial engineering; RAM maintenance removed the old memory hold but did not execute that work.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/freebsd/zfs.md` (report commit `9b4508f354f1af3bfd5dc713588a941c7b643e47`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/freebsd/zfs/assessment.json`.

- **ZFS-CRYPTOMATOR** — Run the retained real managed Cryptomator pilot on native ZFS backing, resolve any actual lifecycle findings, then finish ordinary product admission and affected ZFS method, installed-package, helper and desktop qualification.
  - Complexity: High. ABI/provider, authenticated managed-close and controller pieces exist, but no real mounted pilot has run and ordinary FreeBSD Cryptomator remains disabled. Actual JVM/FUSE drain, busy retention, successful worker exit, reopen and product/package/frontend admission form a substantial dependent integration batch.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **ZFS-SHUTDOWN** — Finish the retained ZFS method/layer shutdown integration and qualification beyond the single configured VeraCrypt/ZFS plus gocryptfs cohort; preserve the stock-shutdown failure and use documented administrator prerequisites without inventing kernel repairs.
  - Complexity: Moderate to high. A normal explicit pool close and one configured reboot are proven. The earlier 33-fixture ordinary shutdown suspended the VeraCrypt/ZFS pool; the remaining method/layer cohort needs controlled native lifecycle qualification and any ordinary userspace/configuration correction it exposes, not merely report editing.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/freebsd/cases/container-final-expanded-d601bc5.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/device/final-direct-d601bc5.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/recovery-preserved-receipts/device-final-directories.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/recovery-preserved-receipts/reboot-final-state-v2.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/freebsd-shutdown-service-reboot-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/service-reboot-console.log`
- 12 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

## First message and final handback

First checkpoint: confirm host ownership, actual installed/source/kernel identity,
owned/retained mounts and jobs, resources, exact frozen starting commit, selected
first milestone, ledger path and dependencies. Reconcile differences from this
historical snapshot before mutation. Do not claim a preflight as a live case pass.

Final handback must contain a nested row per assigned filesystem with Completion,
Completion judgement, unchanged Filesystem support, completed tag -> receipt map,
remaining tags (or None), concrete limitations and cleanup. Include every atomic
commit, candidate/run IDs, package/component hashes and final report path. State
actual active jobs versus retained fixtures. If blocked, give evidence and the
smallest next action; do not call it FINISHED. No source/fixture deletion to make
an inventory look idle, and no unexplained change to a historical support score.
