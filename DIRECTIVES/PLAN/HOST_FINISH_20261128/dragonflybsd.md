# DragonFly BSD: standalone host completion plan

Prepared: 2026-11-28. Planning baseline: `56587611dfe5f10a61f552d515701d29e43131f1`.
Execution: **NOT STARTED by this handoff**. Launch exactly one independent Codex instance for inventory
key `dragonflybsd`, SSH `adjutant@dragonflybsd-core-01`, expected DragonFly/x86_64.
Assigned remaining pairs: **5**; already FINISHED: **5**.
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
Your inventory key: **dragonflybsd**. Your mandatory editable worktree:
`/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-dragonflybsd`.
Your branch: `host-finish-20261128-dragonflybsd`.
Shared private coordination root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/coordination`.

1. Inspect canonical HEAD/branch/status/index and read this plan first. Determine
   the common launch revision using:
   `git -C /home/adjutant/workspace/engineering/adjutant/lurker log -1 --format=%H -- DIRECTIVES/PLAN/dragonflybsd_FINISH_20261128`.
   Save its full SHA as PLAN_BASE; confirm it contains this independent-startup
   section and all eleven plans. The old planning baseline at this file's top is
   historical, not a command to reset to it. Later product fixes arrive as named
   dependency commits. Record any launch-revision difference between peers before
   sharing artifacts; do not assume branches have identical inputs.
2. Create parent directories under the shared coordination root, then atomically
   mkdir `hosts/dragonflybsd.claim` to claim this host. Write owner.json with unique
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
   absolute `target/goal-validation/host-finish-20261128/dragonflybsd/` with unique run
   subdirectories, or to your runner directory with an absolute checkpoint link.
   Do not infer evidence is missing from an empty new-worktree target/ directory.
5. Publish `status/dragonflybsd.json` under the shared coordination root; only this owner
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
the responding owner alone writes `replies/REQUEST_UUID-dragonflybsd.json`. Use atomic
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
`python scripts/remote-test.py start --hosts dragonflybsd --suite workspace`.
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
`target/goal-validation/host-finish-20261128/dragonflybsd/{preflight,checkpoints,build,cases,validation,logs,manifests}/`.
Use remote `/tmp/lurker-host-finish-20261128-dragonflybsd/RUN_ID/` for isolated source/job
state only if space/lifetime fit; put durable large artifacts under an inventoried
host cache or /srv/build/lurker-host-finish-20261128-dragonflybsd/ when appropriate.
Do not move an existing fixture by guessing a destination. Preserve originals and
failed attempts. Keep raw logs/payloads/binaries out of git. Track concise human
results in DIRECTIVES/PLAN/HOST_FINISH_20261128/results/dragonflybsd.md and update affected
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
| ext4 | 3/5 | 5/5 | Finish retained tags below |
| btrfs | FINISHED | 0/5 | Preserve closed scope |
| xfs | FINISHED | 1/5 | Preserve closed scope |
| apfs | FINISHED | 1/5 | Preserve closed scope |
| ufs1 | 3/5 | 5/5 | Finish retained tags below |
| ufs2 | FINISHED | 0/5 | Preserve closed scope |
| hammer2 | 3/5 | 5/5 | Finish retained tags below |
| ntfs | 3/5 | 5/5 | Finish retained tags below |
| exfat | 3/5 | 5/5 | Finish retained tags below |
| zfs | FINISHED | 0/5 | Preserve closed scope |

Source of support: DIRECTIVES/PLAN/LAST_STATUS_BEFORE_GOL_CRASH.md. Latest
completion baseline: DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/REPORT.md, consolidated
in commit 56587611dfe5f10a61f552d515701d29e43131f1. Pair assessment timestamps are
historical read-only observations, not new live-test receipts.

## Ordered host work: shared directory engines, five backing filesystems

Last live kernel was DragonFly 6.5-DEVELOPMENT/e17b9176, NOT the older 6.4.2
qualification label. Boot/kernel provenance must match the ABI inputs used.
Installed native disk candidate 8ca1a4e and its LUKS1/VeraCrypt container/device
matrices, caller permissions, frontends and reboot proof stay closed. No extra
native-disk deletion campaign is owed. The retained LKLWORK mount is ordinary
work storage, not an eligible continuation of cut kernel experiments.
Persistent old evidence is under
/home/adjutant/.cache/lurker/native-fresh-20261127-dragonflybsd/evidence;
the former /tmp alias was absent. Reconcile actual paths, do not reconstruct
lost ABI001 receipts. Use durable ABI002 inputs and raw observations instead.

1. Review shared retained userspace directory scope across all five reports,
   folder.rs/model platform admission, scripts/build-folder-backends.py and
   build-cryptomator.py. The old generic matrix may still mark these engines
   unselected on DragonFly; this plan carries ONLY the explicitly retained
   assessed gocryptfs/CryFS/Cryptomator integration, not other roadmap engines.
   Coordinate truthful admission/docs as each route qualifies.
2. Review the preserved 27-file draft (22 Go-FUSE + 5 gocryptfs) under old private
   build/gocryptfs-abi-002/. It has never compiled and intentionally refuses
   mount/unmount. Pristine pinned gocryptfs2.7.0 failed native compilation.
   Freeze pristine/draft hashes and native dirent/stat/time/FUSE protocol/INIT64
   layouts, format/build as user, repair ordinary userspace marshalling/adapter
   issues against existing public interfaces. A passing C ABI probe alone is
   not Go compilation or live transport. No kernel port/timer hook changes.
3. Implement a trusted authorized mount broker and unprivileged engine lifecycle:
   held source/mount/state directories, caller ownership, FUSE-FD transfer,
   INIT/native-FSID readiness, actual process birth and mount identity, safe
   normal/busy/signal/failed-close behavior. Upstream adopted-FD WaitMount omits
   readiness probing and SIGTERM can exit after refused unmount; qualify these
   paths explicitly. Do not infer clean close from process disappearance.
4. CryFS actual UID1300 failed mlock with EPERM; protected root-only HAMMER2
   control passed. Keep both identities. Evaluate established native facilities
   and eligible userspace design; proposed prelocked-key arena/bootstrap and
   permanent credential drop are source-only, NOT implementation evidence.
   If selected, prove key memory locking/wipe/lifetime/exhaustion and no-fork
   assumptions plus confinement/caller-owned I/O and authorized mount before
   admission. Do not disable mlock or run routine encryption/data I/O as root
   just to make a control pass. Resolve through verified eligible design or
   present the precise remaining provider constraint to the relevant shared owner/user.
5. Establish actual native Cryptomator FUSE/JVM provider and JDK/runtime/build
   feasibility. Current launcher/builder excludes DragonFly. Another BSD's
   provider is not ABI proof. Build/native-check required existing interfaces,
   then real mounted startup/FSID/managed close/busy/persistence; only then
   admit core and privately package provider/runtime/notices. No Java package
   install alone counts as product support, and no bespoke kernel patch.
6. After EACH shared engine passes a representative native pilot, qualify its
   actual product/backing workflows on ext4/UFS1/HAMMER2/NTFS/exFAT as retained.
   Build/stage shared engine once; record individual cases for each filesystem.
   Prove caller/foreign, namespace/payload and normal close/reopen/append,
   lifecycle failures and affected persistence. Container/backing tests first,
   applicable disposable qcow2 physical backing afterward. Preserve native
   disk passes and backing-vs-inner roles separately.
7. Freeze exact package and qualify private dependency closure, notices, trusted
   install paths, CLI and desktop/helper, actual platform admission and relevant
   workspace/native tests. A documented limitation needs an equivalent upstream
   native control, not merely an unsupported draft stub. If provider work remains
   unresolved, keep its tags incomplete instead of abandoning them silently.

## Pair-by-pair work packages and acceptance mapping

### ext4: Completion 3/5; fixed support 5/5

**Starting judgement:** Native ext4 LUKS1 and VeraCrypt container/device routes are mature and retained; three directory engines still need substantial native userspace integration and product qualification, beyond minor technical work or report consolidation.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/dragonflybsd/ext4.md` (report commit `9fb9253ce4bb9e49b062c7cdf931d57b2db34e60`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/assessment.json`.

- **GOCRYPTFS-PORT** — Finish the retained 27-file userspace Go-FUSE/gocryptfs port, native ABI/syscall semantics and trusted transport/normal-close integration.
  - Complexity: High. C layout proof does not validate the uncompiled Go port, optional syscall policies, directory cookies, unsafe marshalling or transport ownership.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **CRYFS-BROKER** — Finish safe caller-I/O, confinement and authorized native mounting while preserving memory locking and caller ownership.
  - Complexity: High. UID 1300 fails mlock and FUSE setup needs privilege; safe caller I/O, confinement and shutdown must work together.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **CRYPTOMATOR-PROVIDER** — Implement and qualify the missing DragonFly native FUSE/JVM provider and managed lifecycle.
  - Complexity: High. No admitted native provider or mounted product pilot exists; substantive provider/lifecycle integration remains.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **EXT4-DIRECTORY-QUALIFICATION** — Qualify each retained engine on actual ext4 backing storage, with caller/privacy, payload/namespace persistence, close/reopen/reboot and installed CLI/helper/desktop paths.
  - Complexity: Medium. Existing disk/harness work is reusable but actual engine/backing-storage, frontend and package executions are still required.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/local-evidence-review.json`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/remote-user-observation.txt`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/remote-root-observation.txt`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/remote-followup-observation.txt`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/build/gocryptfs-abi-002/adapter-review.json`
- `crates/lurker-core/src/bsd/dragonfly/filesystems.rs`
- 1 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ufs1: Completion 3/5; fixed support 5/5

**Starting judgement:** Native disk UFS1 scope is complete; substantial retained directory-engine port, safe privilege/managed lifecycle and product qualification remain.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/dragonflybsd/ufs1.md` (report commit `e224952dc411b38a50b8654976385169e4ecaacb`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/dragonflybsd/ufs1/assessment.json`.

- **DFLY-GOCRYPTFS-PORT** — Review, format and build the retained 27-file gocryptfs/Go-FUSE userspace draft against the frozen native ABI; resolve actual compile/marshalling failures before transport admission.
  - Complexity: High. Native dirent/stat/wire layouts differ from FreeBSD. The draft has never been compiled and contains explicit transport refusal stubs; passing the C probe alone removes no Go or live-I/O gate.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **DFLY-DIRECTORY-BROKER** — Implement the trusted native mount broker, caller/held-directory checks, FUSE-FD ownership, INIT/FSID readiness, native process identity and managed normal/busy/signal/failed-close retention.
  - Complexity: High. Native mounting requires privileged mediation while encryption and caller data access remain confined. Readiness, directory-swap races, exact process/FSID identities and safe resource retention cross core, helper and engine boundaries.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **DFLY-CRYFS-CALLER** — Complete the retained CryFS caller-safe privilege/confinement design and proof. The proposed locked-key bootstrap/arena and permanent credential drop are source-only; root-only controls do not qualify the product.
  - Complexity: High. Actual UID1300 startup fails mlock with EPERM. A prelocked arena and permanent caller drop need secure allocation lifetime/wipe/exhaustion and foreground/no-fork proof, plus ordinary mount and close integration.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **DFLY-CRYPTOMATOR-PROVIDER** — Resolve the retained DragonFly native FUSE/JVM provider and JDK prerequisite gap before Cryptomator can be admitted; no native provider or product pass is established.
  - Complexity: High. A DragonFly FUSE2/JVM provider is absent from the qualified product route; another OS provider is not ABI-compatible evidence. Provider/runtime integration precedes lifecycle validation.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **DFLY-UFS1-DIRECTORY-QUALIFICATION** — After safe engine admission, qualify UFS1 as directory backing storage with caller/foreign-user controls, payload and namespace operations, normal close/reopen/append, lifecycle failures and persistence, then private packaging and CLI/desktop-helper paths.
  - Complexity: Medium. The native UFS1 backing facility already works. Once engine/broker work lands, the remaining effort is a bounded real-product matrix and packaging/frontend integration, with failures assessed against pinned upstream controls.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/cases/final-8ca1a4e/cell-luks1-ufs1-receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/cases/final-8ca1a4e/cell-veracrypt-ufs1-receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/device/final-8ca1a4e/cell-luks1-ufs1-receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/device/final-8ca1a4e/cell-veracrypt-ufs1-receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/validation/ordinary-reboot-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/validation/final-package-install.json`
- 14 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### hammer2: Completion 3/5; fixed support 5/5

**Starting judgement:** Native HAMMER2 disk-encryption work remains complete. Substantial retained directory-engine port, privilege/close integration and product qualification remain; the durable C ABI control does not finish those routes.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/dragonflybsd/hammer2.md` (report commit `c30c680b524fefdfcf658c91d46fc8c2d5077832`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/dragonflybsd/hammer2/assessment.json`.

- **DF-GOCRYPTFS-PORT** — Review and compile the retained 27-file gocryptfs/Go-FUSE userspace draft, then implement and qualify the native broker, INIT readiness and checked normal-close transport without changing the kernel.
  - Complexity: High. The draft is uncompiled and deliberately rejects mounting. Native ABI marshaling, no-follow operations, unsupported optional operations, readiness and process/FD lifetime must agree before real transport can be admitted.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **DF-CRYFS-CALLER** — Complete the safe CryFS caller/confinement and native mount broker design, preserving locked key material and caller-owned ciphertext/state; prove checked process/mount identity and normal close.
  - Complexity: High. The engine builds and root-only payload control passes, but UID 1300 fails mlock; native FUSE mounting also needs authorization. Resolving these while retaining confinement and locked secrets requires ordinary userspace privilege/lifecycle engineering.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **DF-CRYPTOMATOR-PROVIDER** — Supply and qualify a native DragonFly JVM/FUSE provider and suitable JDK runtime, with real callback, ownership, readiness and close behavior.
  - Complexity: High. No DragonFly provider or target runtime is admitted. Native FUSE structures/callbacks, JVM foreign access and teardown need platform integration; FreeBSD adapters cannot establish DragonFly correctness.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **DF-DIRECTORY-PRODUCT** — Integrate the completed directory routes into shared core capabilities, private builders/staging and CLI/helper/desktop workflows; qualify HAMMER2 backing storage with caller payload/privacy, persistence, normal close and relevant failure cases.
  - Complexity: Medium. Existing shared lifecycle and HAMMER2 disk receipts are reusable, but each retained directory backend still needs explicit capability/package/frontend admission and a native product qualification batch after its transport is safe.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/dragonflybsd/hammer2/ssh-inventory.stdout`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/hammer2/ssh-root.stdout`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/hammer2/ssh-receipts.json`
- `crates/lurker-core/src/folder.rs`
- `crates/lurker-core/src/bsd/dragonfly/filesystems.rs`
- `native/folder/gocryptfs/dragonfly/freeze.py`
- 3 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ntfs: Completion 3/5; fixed support 5/5

**Starting judgement:** Native LUKS1/VeraCrypt NTFS container/device routes retain their completed qualification. The uncompiled 27-file Go-FUSE/gocryptfs port, CryFS confinement/privilege broker and Cryptomator provider/admission remain substantial engineering, followed by NTFS directory-backing qualification.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/dragonflybsd/ntfs.md` (report commit `3d6ed334d21af2bbd13c23fc2b33772d949f1246`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/assessment.json`.

- **NTFS-GOCRYPTFS-PORT** — Finish the retained ordinary userspace Go-FUSE/gocryptfs DragonFly port, native ABI/semantics review, trusted FUSE broker and checked readiness/close integration. The 27 draft files are uncompiled and unapplied on DragonFly.
  - Complexity: High. Native dirent/stat/wire layouts differ; the draft transport deliberately refuses mount/unmount. Real broker, readiness and close implementation remains beyond C ABI proof.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **NTFS-CRYFS-BROKER** — Integrate safe caller I/O and confinement with native mlock/FUSE privilege requirements, precise process/mount identities and checked close. The completed root-only HAMMER2 control is not a login-user product route.
  - Complexity: High. UID 1300 mlock and native inherited-FD mount both fail EPERM. A confined privilege boundary and completion authority must preserve caller ownership.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **NTFS-CRYPTOMATOR-PROVIDER** — Resolve retained DragonFly native FUSE/JVM provider integration and admission; current provider selection, runtime build and package gates exclude DragonFly.
  - Complexity: High. Native FUSE/JVM ABI and lifecycle integration remain beyond packaging an existing qualified binary; no DragonFly provider is selected by the launcher or builder.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **NTFS-DIRECTORY-QUALIFICATION** — After admission, qualify retained directory engines using NTFS backing through packaged CLI/helper paths, including caller I/O, close/reopen, payload persistence and applicable lifecycle cases.
  - Complexity: Medium. The backing NTFS driver and disk routes are already qualified. Directory-engine workflows need native runtime evidence after their shared engineering gates pass.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/local-review.json`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/ssh-observation.json`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/ssh-root-observation.json`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/ssh-final-observation.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/build/gocryptfs-abi-002/go-fuse-adapter-UNVALIDATED.patch`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/build/cryfs-native-controls/cryfs-native-control-_th9ls3v/failure.log`
- 2 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### exfat: Completion 3/5; fixed support 5/5

**Starting judgement:** Native exFAT LUKS1/VeraCrypt disk work is complete. Retained directory-engine work still requires an uncompiled userspace port, the first safe caller mount/broker/close integration and actual backing-filesystem/product qualification. This is substantial engineering, not only documentation or a small verification batch.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/dragonflybsd/exfat.md` (report commit `d71c196c33bf0608562245e23efbe9c80589876a`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/dragonflybsd/exfat/assessment.json`.

- **GOC-PORT** — Review and finish the retained 27-file gocryptfs/Go-FUSE userspace draft, then perform the bounded native formatting/build and pure ABI checks; no live transport is currently admitted.
  - Complexity: Substantial. The native C layouts are measured, but Go file selection, unsafe marshalling, directory-entry bounds, native syscall adapters and optional operation semantics remain uncompiled.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **DIR-BROKER-CLOSE** — Implement and qualify the trusted native FUSE broker, caller/target/source identity checks, protocol readiness and managed normal/busy/signal/failure close with an unprivileged engine.
  - Complexity: Complex. Upstream adopted-FD WaitMount omits readiness probing and its SIGTERM path exits after Unmount refuses that FD form; a precise privileged broker/unprivileged-engine lifecycle and failure retention are required.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **DIR-EXFAT-QUALIFY** — After a safe directory route exists, qualify it over the existing exFAT backing route with caller/foreign-user I/O, payload/reopen/append, no-clobber/durability, package and desktop/helper checks.
  - Complexity: Substantial. Real mounted directory-engine acceptance and delivered frontend/package behavior cannot be inferred from disk-encryption receipts or C ABI controls; the same shared integration must be exercised on exFAT.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/cases/final-8ca1a4e-state.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/device/final-8ca1a4e-state.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/validation/ordinary-reboot-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/build/gocryptfs-native-build.log`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/build/gocryptfs-abi-002/adapter-review.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/build/gocryptfs-abi-002/evidence/inputs.json`
- 15 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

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
