# NetBSD: standalone host completion plan

Prepared: 2026-11-28. Planning baseline: `56587611dfe5f10a61f552d515701d29e43131f1`.
Execution: **NOT STARTED by this handoff**. Launch exactly one independent Codex instance for inventory
key `netbsd`, SSH `adjutant@netbsd-core-01`, expected NetBSD/amd64.
Assigned remaining pairs: **7**; already FINISHED: **3**.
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
Your inventory key: **netbsd**. Your mandatory editable worktree:
`/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-netbsd`.
Your branch: `host-finish-20261128-netbsd`.
Shared private coordination root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/coordination`.

1. Inspect canonical HEAD/branch/status/index and read this plan first. Determine
   the common launch revision using:
   `git -C /home/adjutant/workspace/engineering/adjutant/lurker log -1 --format=%H -- DIRECTIVES/PLAN/netbsd_FINISH_20261128`.
   Save its full SHA as PLAN_BASE; confirm it contains this independent-startup
   section and all eleven plans. The old planning baseline at this file's top is
   historical, not a command to reset to it. Later product fixes arrive as named
   dependency commits. Record any launch-revision difference between peers before
   sharing artifacts; do not assume branches have identical inputs.
2. Create parent directories under the shared coordination root, then atomically
   mkdir `hosts/netbsd.claim` to claim this host. Write owner.json with unique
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
   absolute `target/goal-validation/host-finish-20261128/netbsd/` with unique run
   subdirectories, or to your runner directory with an absolute checkpoint link.
   Do not infer evidence is missing from an empty new-worktree target/ directory.
5. Publish `status/netbsd.json` under the shared coordination root; only this owner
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
the responding owner alone writes `replies/REQUEST_UUID-netbsd.json`. Use atomic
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
`python scripts/remote-test.py start --hosts netbsd --suite workspace`.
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
`target/goal-validation/host-finish-20261128/netbsd/{preflight,checkpoints,build,cases,validation,logs,manifests}/`.
Use remote `/tmp/lurker-host-finish-20261128-netbsd/RUN_ID/` for isolated source/job
state only if space/lifetime fit; put durable large artifacts under an inventoried
host cache or /srv/build/lurker-host-finish-20261128-netbsd/ when appropriate.
Do not move an existing fixture by guessing a destination. Preserve originals and
failed attempts. Keep raw logs/payloads/binaries out of git. Track concise human
results in DIRECTIVES/PLAN/HOST_FINISH_20261128/results/netbsd.md and update affected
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
| ext4 | 4/5 | 4/5 | Finish retained tags below |
| btrfs | FINISHED | 0/5 | Preserve closed scope |
| xfs | FINISHED | 0/5 | Preserve closed scope |
| apfs | FINISHED | 0/5 | Preserve closed scope |
| ufs1 | 4/5 | 4/5 | Finish retained tags below |
| ufs2 | 4/5 | 4/5 | Finish retained tags below |
| hammer2 | 4/5 | 4/5 | Finish retained tags below |
| ntfs | 4/5 | 4/5 | Finish retained tags below |
| exfat | 4/5 | 4/5 | Finish retained tags below |
| zfs | 4/5 | 3/5 | Finish retained tags below |

Source of support: DIRECTIVES/PLAN/LAST_STATUS_BEFORE_GOL_CRASH.md. Latest
completion baseline: DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/REPORT.md, consolidated
in commit 56587611dfe5f10a61f552d515701d29e43131f1. Pair assessment timestamps are
historical read-only observations, not new live-test receipts.

## Ordered host work: fixture ownership before idle-gated supplements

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

## Pair-by-pair work packages and acceptance mapping

### ext4: Completion 4/5; fixed support 4/5

**Starting judgement:** Installed CGD and CryFS container/GPT payload, permissions, normal-close and representative reboot evidence pass. Two explicitly retained small mounted-deletion/absence scopes have never executed; finite stale ledger correction also remains. No ext4 implementation defect is indicated, but remaining storage work rules out5/5.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ext4.md` (report commit `3ebb9f19999b47ed7c9ff4a2f92729104f9bbf13`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/netbsd/ext4/assessment.json`.

- **NETBSD-EXT4-DELETE** — Execute the two retained actual-UID1300 mounted unlink/rmdir/absence scopes on CGD ext4 and CryFS plaintext backed by ext4, with sync, normal close/reopen and protected hashes. Requires a replacement minimal ext4 container and coordinated normal resolution of the separately owned mounted ZFS review fixture before the all-maps-idle gate.
  - Complexity: Low. Bounded existing controller and identity checks; no ext4 code or kernel repair indicated. Storage execution remains unstarted and depends on the separate fixture owner restoring idle maps.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **NETBSD-EXT4-LEDGER** — Correct stale ext4 CGD source/package/CLI/receipt pointers and CryFS engine identity in cases/applicability-final.json against installed8e receipts; consolidate eventual deletion results.
  - Complexity: Low. Known finite field/pointer replacement and receipt reconciliation, with historical identities preserved.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-device-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/namespace-supplement/frozen-plan.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/namespace-supplement/namespace-round.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/cases/applicability-final.json`
- 6 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ufs1: Completion 4/5; fixed support 4/5

**Starting judgement:** Installed CGD container/GPT and CryFS UFS1-backing lifecycles are proven; only the retained focused mounted deletion/absence supplement and finite stale-ledger repair remain. This includes engineering verification, so it is not 5/5.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ufs1.md` (report commit `79e5a89355a96940cb95ad92f19e25ccb980ec11`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/netbsd/ufs1/assessment.json`.

- **UFS1-NAMESPACE** — Execute the UFS1 CGD and CryFS scopes of the frozen eleven-scope namespace supplement as actual UID/EUID1300: own-file unlink and own-directory rmdir, sync, absence after normal close/reopen, and unchanged protected hashes. Its all-CGD/vnd-idle preflight currently depends on separately resolving the retained ZFS fixture.
  - Complexity: Low. Finite verification on two already working native paths with a frozen controller and no demonstrated deletion failure; it needs a fresh small UFS1 fixture and scoped CryFS host prerequisites. Retained ZFS state is a sequencing dependency, not UFS1 implementation work.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **UFS1-LEDGER** — Correct UFS1 CGD source/binary/package/receipt references and CryFS engine reference in applicability-final.json to the actual installed8e evidence, then consolidate the namespace outcome.
  - Complexity: Low. Deterministic evidence-reference correction: the reason names installed8e while CGD fields still identify dac5010; CryFS native_engine_sha256 names an earlier engine instead of the proven e1b3f3c identity.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-device-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-container-harness-inputs.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-device-harness-inputs.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/namespace-supplement/frozen-plan.json`
- 10 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ufs2: Completion 4/5; fixed support 4/5

**Starting judgement:** Two small explicitly retained mounted deletion scopes remain unexecuted, plus finite ledger corrections; installed CGD and CryFS container/device payload/permission/normal-close qualification and representative UFS2 CGD reboot are complete. This is minor technical verification, not documentation-only 5/5.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ufs2.md` (report commit `3e324f05b10202d673fc1dd67c334f4f0e2fae93`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/netbsd/ufs2/assessment.json`.

- **UFS2-DELETE** — Run the two retained UID/EUID 1300 mounted deletion/absence-after-reopen scopes on native CGD/UFS2 and CryFS plaintext over UFS2 after the separately owned ZFS fixture permits the all-maps-idle precondition; protect baseline hashes and restore scoped prerequisites.
  - Complexity: Low. Two bounded existing-operation scopes with a frozen sequential harness; no code/kernel/driver implementation is identified. Guest-idle coordination and a minimal fresh UFS2 fixture are needed.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **UFS2-LEDGER** — Correct the UFS2 applicability/source/package/engine and receipt pointers to installed 8e09ac8 and record the supplement outcomes while preserving prior evidence identities.
  - Complexity: Low. Finite known artifact and receipt metadata corrections plus supplement indexing.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-device-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-container-harness-inputs.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-device-harness-inputs.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/namespace-supplement/frozen-plan.json`
- 7 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### hammer2: Completion 4/5; fixed support 4/5

**Starting judgement:** Minor retained live namespace qualification remains for CGD/HAMMER2 and CryFS-on-HAMMER2; concrete stale ledger provenance also needs correction. Existing payload/persistence/reboot qualification remains valid.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/hammer2.md` (report commit `2ef16b32d5f03aa9e8607de25e2c16c70cd38bf4`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/netbsd/hammer2/assessment.json`.

- **HAMMER2-NAMESPACE** — Execute retained CGD/HAMMER2 and CryFS-on-HAMMER2 UID/EUID1300 unlink/rmdir/absence and normal-close/reopen proof with protected hashes/native identities. Use minimal fresh1.25GiB fixture after the separate retained ZFS fixture permits all-maps-idle preflight.
  - Complexity: Low. Two bounded scopes have prepared controller/helper and already qualified native route; careful host-state coordination remains, no new filesystem code indicated.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **HAMMER2-LEDGER** — Correct stale HAMMER2 applicability source, CLI, engine and receipt pointers to installed8e and consolidate the eventual namespace result.
  - Complexity: Low. Finite correction of two cells and exact receipt association; documentation only.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/reboot-installed8e.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/final-installed-device-matrix.py`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/namespace-supplement/frozen-plan.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/namespace-supplement/namespace-round.py`
- 5 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ntfs: Completion 4/5; fixed support 4/5

**Starting judgement:** Installed ordinary workflows are established; explicit retained mounted deletion/reopen-absence supplement remains unexecuted, followed by finite ledger correction. Minor technical verification remains.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/ntfs.md` (report commit `88af783848bb59c482a47b0c80fc17c87486e4d3`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/netbsd/ntfs/assessment.json`.

- **NTFS-DELETE** — Run retained CGD NTFS and CryFS-on-NTFS actual UID/EUID1300 synced unlink/rmdir/absence plus normal reopen and protected-hash checks after coordinated all-maps-idle preflight; preserve original fixture.
  - Complexity: Low. Prepared bounded two-scope native verification using retained 256MiB NTFS fixture; current separate ZFS mapping blocks idle gate. No backend/driver implementation indicated.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **NTFS-LEDGER** — Correct stale NTFS source/binary/engine/receipt references and link successful continuation plus eventual supplement while retaining original failures.
  - Complexity: Low. Finite manifest and evidence-pointer reconciliation.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/netbsd/ntfs/ssh-observation.txt`
- `target/goal-validation/pair-progress-20261128/netbsd/ntfs/ssh-root-observation2.txt`
- `target/goal-validation/pair-progress-20261128/netbsd/ntfs/ssh-receipts.txt`
- `target/goal-validation/pair-progress-20261128/netbsd/ntfs/ssh-raw-logs.txt`
- `target/goal-validation/pair-progress-20261128/netbsd/ntfs/local-evidence.json`
- `crates/lurker-core/src/bsd/netbsd/filesystems.rs`
- 2 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### exfat: Completion 4/5; fixed support 4/5

**Starting judgement:** Installed CGD container/device actual-user payload and persistence passes stand; bounded live namespace deletion proof and stale ledger correction remain. More than documentation remains, so 5/5 is not justified.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/exfat.md` (report commit `3a98625d195ad0683bc0c2ebface398817a5df32`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/netbsd/exfat/assessment.json`.

- **NETBSD-EXFAT-NAMESPACE** — Run retained CGD-only actual-user synced deletion/rmdir/absence and normal-reopen proof on a clone after the shared idle gate is available; preserve original payload hashes and fixtures.
  - Complexity: Low. Prepared bounded case on a working 256 MiB CGD image; no demonstrated implementation change. The separately retained ZFS fixture blocks host readiness.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **NETBSD-EXFAT-LEDGER** — Correct stale dac5010/old engine artifact pointers in exFAT applicability entries to actual installed8e continuation/device/failure evidence; consolidate namespace result without changing support.
  - Complexity: Low. Finite evidence/artifact-reference correction; no code or host-prerequisite changes.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-cgd-container-continuation.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/exfat8e-inner-failure.tgz`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/device/final-installed8e/exfat-retained/case-evidence.tgz`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/namespace-supplement/frozen-plan.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/namespace-supplement/namespace-round.py`
- 10 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### zfs: Completion 4/5; fixed support 3/5

**Starting judgement:** Focused technical qualification remains: the reviewed alias continuation has never run, and the configured graceful reboot has only been proved on an unencrypted vdev. Existing installed CGD/ZFS creation, caller payload and normal close/reopen passes make this 4/5 rather than substantial new integration; live engineering cases prevent 5/5 or FINISHED.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/netbsd/zfs.md` (report commit `02c5713aca4f911604866f29ff7d40c368426504`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/netbsd/zfs/assessment.json`.

- **ZFS-ALIAS-CONTINUATION** — Execute the exact reviewed same-fixture alias continuation: actual core-flock coupling, UID/EUID 1300 payload and deletion persistence, normal CLI reopen/append, busy export, fourteen identity mismatch controls, authenticated export and ordinary CLI mapping cleanup. Preserve the current fixture until that controlled continuation is released.
  - Complexity: Medium. Bounded qualification of an existing adapter and frozen reviewed controller. The hard part is proving alias/session/native-chain agreement under the real registry lock without accidentally exporting or detaching unrelated storage; no new filesystem or kernel implementation is indicated.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **ZFS-CGD-REBOOT** — After phase A closes successfully, complete the separately reviewed configured encrypted-CGD shutdown batch: exact identity-bound hook export, one ordinary shutdown reboot, exported-label verification before import, normal non-forced CLI reopen and payload/append verification, then matching-hook removal and terminal inventory/report reconciliation.
  - Complexity: Medium. The documented shutdown hook already passed on an unencrypted vdev. The remaining case must bind that mechanism to the real CGD/vnd chain across boot, retain credentials and recovery metadata correctly, and distinguish normal export from stale ACTIVE labels. It is a focused but privileged multi-stage persistence case.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/reboot-zfs-qualified-dac5010/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/reboot-zfs-qualified-dac5010/04-zfs-mount.log`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/zfs-shutdown-config-proof/reboot-collected/phase6-preimport.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/zfs-shutdown-config-proof/reboot-collected/phase6-finish.json`
- `target/goal-validation/native-fresh-20261127/hosts/netbsd/build/zfs-shutdown-config-proof/reboot-collected/final-reboot-cleanup.json`
- 14 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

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
