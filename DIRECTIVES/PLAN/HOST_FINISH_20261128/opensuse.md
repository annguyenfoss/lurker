# openSUSE: standalone host completion plan

Prepared: 2026-11-28. Planning baseline: `56587611dfe5f10a61f552d515701d29e43131f1`.
Execution: **NOT STARTED by this handoff**. Launch exactly one independent Codex instance for inventory
key `opensuse`, SSH `adjutant@opensuse-core-01`, expected Linux/x86_64.
Assigned remaining pairs: **10**; already FINISHED: **0**.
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
Your inventory key: **opensuse**. Your mandatory editable worktree:
`/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-opensuse`.
Your branch: `host-finish-20261128-opensuse`.
Shared private coordination root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/coordination`.

1. Inspect canonical HEAD/branch/status/index and read this plan first. Determine
   the common launch revision using:
   `git -C /home/adjutant/workspace/engineering/adjutant/lurker log -1 --format=%H -- DIRECTIVES/PLAN/opensuse_FINISH_20261128`.
   Save its full SHA as PLAN_BASE; confirm it contains this independent-startup
   section and all eleven plans. The old planning baseline at this file's top is
   historical, not a command to reset to it. Later product fixes arrive as named
   dependency commits. Record any launch-revision difference between peers before
   sharing artifacts; do not assume branches have identical inputs.
2. Create parent directories under the shared coordination root, then atomically
   mkdir `hosts/opensuse.claim` to claim this host. Write owner.json with unique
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
   absolute `target/goal-validation/host-finish-20261128/opensuse/` with unique run
   subdirectories, or to your runner directory with an absolute checkpoint link.
   Do not infer evidence is missing from an empty new-worktree target/ directory.
5. Publish `status/opensuse.json` under the shared coordination root; only this owner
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
the responding owner alone writes `replies/REQUEST_UUID-opensuse.json`. Use atomic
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
`python scripts/remote-test.py start --hosts opensuse --suite workspace`.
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
`target/goal-validation/host-finish-20261128/opensuse/{preflight,checkpoints,build,cases,validation,logs,manifests}/`.
Use remote `/tmp/lurker-host-finish-20261128-opensuse/RUN_ID/` for isolated source/job
state only if space/lifetime fit; put durable large artifacts under an inventoried
host cache or /srv/build/lurker-host-finish-20261128-opensuse/ when appropriate.
Do not move an existing fixture by guessing a destination. Preserve originals and
failed attempts. Keep raw logs/payloads/binaries out of git. Track concise human
results in DIRECTIVES/PLAN/HOST_FINISH_20261128/results/opensuse.md and update affected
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
| btrfs | 4/5 | 4/5 | Finish retained tags below |
| xfs | 4/5 | 4/5 | Finish retained tags below |
| apfs | 4/5 | 4/5 | Finish retained tags below |
| ufs1 | 4/5 | 4/5 | Finish retained tags below |
| ufs2 | 4/5 | 4/5 | Finish retained tags below |
| hammer2 | 4/5 | 4/5 | Finish retained tags below |
| ntfs | 4/5 | 4/5 | Finish retained tags below |
| exfat | 4/5 | 4/5 | Finish retained tags below |
| zfs | 4/5 | 4/5 | Finish retained tags below |

Source of support: DIRECTIVES/PLAN/LAST_STATUS_BEFORE_GOL_CRASH.md. Latest
completion baseline: DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/REPORT.md, consolidated
in commit 56587611dfe5f10a61f552d515701d29e43131f1. Pair assessment timestamps are
historical read-only observations, not new live-test receipts.

## Ordered host work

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
   current driver hash/version/layout and compare the failing distro inputs with
   Fedora. Execute a bounded disposable native sample after the shared gate is
   understood; if applicable, use the same remedy before namespace/permissions.
   If not applicable, record concrete distinguishing inputs and finish only the
   retained checks. Never infer failure or success from distro identity.
4. Batch final installed/frontends/package checks with the same candidate, keeping
   UFS2 independent if held. Own any genuinely necessary new shared NTFS change;
   other Linux agents consume a committed correction instead of editing copies.

Read OPENSUSE_PERMISSION_RESULTS.md, OPENSUSE_RESULTS.md and the pair-specific
namespace evidence in NATIVE_FRESH_20261127. Actual last cohort was Leap 16.1,
7.3.6-lp160.4.gf857b30-default; utility-disk bind mounts were retained work, not
active product jobs. Verify current state before maintenance or deletion.
### Linux NTFS delivery and validation sequence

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
   report. No new NTFS kernel driver or filesystem-support score change is needed.

### Shared Linux UFS2 failure investigation gate

The observed worker action groups unlink, parent fsync and absence verification;
it returned EIO and the backing filesystem daemon disappeared. Exact failing
syscall and daemon exit/backtrace are NOT established. A worker exit 1 is not the
daemon exit. An allocator/balloc theory is a hypothesis, not a diagnosis. Arch and
Gentoo successes remain separate; NetBSD's native FFS2 is not this driver.

Fedora is the shared investigation/remedy owner. Debian/Ubuntu supply exact pinned
inputs and local evidence, then verify the agreed remedy; do not develop three
competing patches. Preserve failed originals, identify backing driver build/pins,
transport, filesystem layout, outer engine and operation ordering from each pair
report. Build a minimal disposable equivalent reproduction and capture syscall
ordering plus ACTUAL daemon exit/signal/assertion/backtrace with source symbols
and log identities. Prove root cause or delimit what remains unknown. Compare an
unmodified equivalent upstream driver/workload before assigning product blame.

A confirmed userspace driver/application fix or an established upstream remedy
may be integrated with provenance; no invented kernel fix. Scope candidate impact
across the three failing distros and openSUSE. Keep further UFS2 product cases
held until the remedial gate is passed. Requalify the failed native namespace
scope and three directory-engine backings, then affected normal closes/reopens,
protected payload and installed route. If no eligible remedy exists, present a
precise limitation disposition for coordinator reconciliation with retained work;
do not manufacture a support downgrade or mark unknown cause fixed.

## Pair-by-pair work packages and acceptance mapping

### ext4: Completion 4/5; fixed support 4/5

**Starting judgement:** Create/read-write/persistence and four representative owner/foreign-user scopes pass; four retained mounted namespace scopes still require execution. Minor qualification remains, not documentation only.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ext4.md` (report commit `5e0213738e14078ad13fef2ce5a848ec71f8c51e`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/opensuse/ext4/assessment.json`.

- **EXT4-NAMESPACE** — Execute the existing identity-checked eleven-action namespace benchmark on native encrypted ext4 plus gocryptfs, CryFS and Cryptomator backed by ext4; preserve protected data, close normally, and reconcile existing passing permission receipts.
  - Complexity: Low. Existing common harness and qualified ext4 lifecycles/permission samples make this four bounded native cases plus evidence reconciliation; no current ext4 defect or prerequisite implementation was demonstrated.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/opensuse/ext4/remote-observation.json`
- `target/goal-validation/pair-progress-20261128/opensuse/ext4/local-lifecycle-review.json`
- `target/goal-validation/pair-progress-20261128/opensuse/ext4/evidence-hashes.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/validation/final-reboot-six-678.json`

### btrfs: Completion 4/5; fixed support 4/5

**Starting judgement:** Ordinary lifecycle, persistence and representative permissions are complete. Four explicitly retained Btrfs namespace scopes require minor live qualification; this is more than documentation consolidation.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/btrfs.md` (report commit `9e8ee918ad2649b36d9e443931b3cf580c75fdd5`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/opensuse/btrfs/assessment.json`.

- **BTRFS-NAMESPACE** — Execute and consolidate four retained eleven-action namespace scopes as UID 1300: one native Btrfs mount plus gocryptfs, CryFS and Cryptomator plaintext on Btrfs; verify mount/source identity, protected bytes/metadata, worker exit zero and normal closes.
  - Complexity: Low. Four bounded sessions reuse qualified Btrfs product routes and the committed shared namespace harness. No implementation repair, new prerequisite, full matrix repeat or reboot identified.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/device/final-device-576.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/validation/final-reboot-six-678.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/validation/final-reboot-physical-678.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/validation/final-helper-file-678.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/validation/final-helper-physical-678.json`
- 11 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### xfs: Completion 4/5; fixed support 4/5

**Starting judgement:** Original native/container/device and e927 unprivileged XFS lifecycles are established; explicitly retained small namespace and caller/foreign-user supplements require live product sessions. No XFS implementation defect identified; these are technical checks rather than documentation-only work.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/xfs.md` (report commit `45229c3cf5877fbc9be6c2d94c92e9a002b11072`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/opensuse/xfs/assessment.json`.

- **XFS-NAMESPACE** — Complete the retained eleven-action namespace supplement on one native XFS mount and each of gocryptfs, CryFS and Cryptomator backed by XFS, binding actual caller/mount identity, preserved payload, successful worker exit and normal product close.
  - Complexity: Low. Four bounded mounted scopes can reuse the existing namespace probe and qualified routes. No new filesystem integration, driver or kernel work is indicated.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **XFS-PERMISSIONS** — Close uncovered XFS-specific owner access and unrelated-user denial with traversable ancestor controls and actual credentials; reconcile native and directory-backing scope without treating other-filesystem checks as XFS passes.
  - Complexity: Low. Existing credential and owner/foreign controllers supply the machinery. Remaining work is scoped runtime verification and diagnosis only if an actual failure is exposed.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/opensuse/xfs/local-evidence-review.json`
- `target/goal-validation/pair-progress-20261128/opensuse/xfs/ssh-observation.txt`
- `target/goal-validation/pair-progress-20261128/opensuse/xfs/ssh-latest-gates.txt`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/device/final-device-576.json`
- `/var/lib/lurker-native-fresh-20261127-data/unprivileged-e927e40-20261127/workspace/healthy-e927-v2/aes-password-xfs/lurker-fs-cli-6xc6atrn/result.json`
- 3 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### apfs: Completion 4/5; fixed support 4/5

**Starting judgement:** Original native APFS lifecycles pass. The explicitly retained four-scope namespace and actual caller/foreign-user APFS supplement remain minor live qualification work; no APFS implementation defect was established.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/apfs.md` (report commit `ea91630422f24e0dd860e300be995aa2d2fae213`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/opensuse/apfs/assessment.json`.

- **APFS-NAMESPACE** — Execute the retained native APFS plus three directory-plaintext namespace scopes with protected-data checks, caller identity and normal closes.
  - Complexity: Low. Existing eleven-action identity-bound harness and established writable APFS provider are available; no implementation change is presently established.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **APFS-PERMISSIONS** — Resolve the retained APFS caller/foreign-user coverage with actual owner I/O and denial attempts under traversable ancestors, preserving existing ACL limits.
  - Complexity: Low. Reuse the established separate-UID/traversal-control method and reconcile the bounded APFS routes; no new permission defect is assumed.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/device/final-device-576.json`
- `target/goal-validation/pair-progress-20261128/opensuse/apfs/apfs-lifecycle-summary.json`
- `target/goal-validation/pair-progress-20261128/opensuse/apfs/remote-root-evidence.json`
- `target/goal-validation/pair-progress-20261128/opensuse/apfs/remote-observation.txt`
- `crates/lurker-core/src/linux_workflow.rs`
- 2 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ufs1: Completion 4/5; fixed support 4/5

**Starting judgement:** Original twelve UFS1 lifecycles passed. The retained four-scope mounted namespace supplement and uncovered UFS1 caller/foreign-access observations remain minor technical verification, not documentation-only consolidation. No new implementation defect was established.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ufs1.md` (report commit `12472bdd08f944f4308c6a3612acc8f9f32a8dce`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/opensuse/ufs1/assessment.json`.

- **UFS1-NAMESPACE** — Complete the existing eleven-action mounted namespace supplement on one native UFS1 mount and gocryptfs, CryFS and Cryptomator plaintext mounts backed by UFS1; bind actual caller, provider and mount identities, protect existing payload and record normal closes.
  - Complexity: Low. Four bounded sessions use a qualified writable packaged UFS provider and existing namespace harness. Backend/protected-data identity and normal closes need care; no new code or broad matrix is presently indicated.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **UFS1-PERMISSIONS** — Resolve uncovered UFS1 caller/foreign-user observations using real owner/foreign processes with independently traversable ancestors and recorded capabilities. Reconcile representative coverage without inventing an exhaustive backend matrix.
  - Complexity: Low. Reuse established owner/foreign-process procedure on missing UFS1 scope, with actual traversal and identity evidence. No new kernel work or permission mechanism is indicated.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/opensuse/ufs1/ssh-observation.txt`
- `target/goal-validation/pair-progress-20261128/opensuse/ufs1/ssh-root-observation.txt`
- `target/goal-validation/pair-progress-20261128/opensuse/ufs1/ssh-permission-scope.txt`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/device/final-device-576.json`
- `target/goal-validation/pair-progress-20261128/opensuse/ufs1/local-evidence-review.json`
- 2 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ufs2: Completion 4/5; fixed support 4/5

**Starting judgement:** Basic product integration, create/read/write/persistence and prerequisite controls are complete in their recorded scope. The shared-driver applicability assessment and small held namespace/permission supplement remain technical work, so this is not documentation-only 5/5 or FINISHED. No openSUSE unlink failure has been established.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ufs2.md` (report commit `599f9a0c43ee176abc16958bdf838e52ff4bd116`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/opensuse/ufs2/assessment.json`.

- **UFS2-APPLICABILITY** — Resolve applicability of the shared ordinary-unlink/daemon-loss finding to the retained openSUSE driver and layouts before releasing the hold. No openSUSE failure or confirmed crash cause is currently established.
  - Complexity: Moderate. The same allocator source is retained, but failures elsewhere are layout-dependent and lack captured daemon exit/backtrace. Source matching establishes exposure to the hypothesis, not its runtime cause or openSUSE applicability.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **UFS2-NAMESPACE** — After the applicability hold is resolved, finish the retained native UFS2 and three UFS2-backed directory-engine namespace scopes, including real unlink/rmdir, worker exit and normal close evidence; reconcile their exact source/driver scope.
  - Complexity: Low, conditional. The eleven-action harness and prior fixtures/provenance exist; four bounded scopes remain after the hold. Any newly observed failure would require separate diagnosis rather than a presumed pass.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **UFS2-PERMISSIONS** — Finish the already prepared, unstarted LUKS1/UFS2 representative caller/foreign-user permission sample and report its scope, without duplicating completed other-filesystem samples.
  - Complexity: Low, conditional. The approved single representative has an existing plan and controller; it was never launched. Actual owner/foreign calls with traversable ancestors are still needed, rather than metadata inference.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-678-ufs2-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/device/final-device-678-ufs2.json`
- `target/goal-validation/pair-progress-20261128/opensuse/ufs2/ssh-observation.stdout`
- `target/goal-validation/pair-progress-20261128/opensuse/ufs2/ssh-retained.stdout`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/foreign-uid-proof/checkpoint.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/foreign-uid-proof/plan-ufs2-v2.json`
- 2 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### hammer2: Completion 4/5; fixed support 4/5

**Starting judgement:** Original native integration and twelve container/device/backing lifecycles pass; retained HAMMER2 namespace/permission supplement remains unexecuted, a minor technical verification task.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/hammer2.md` (report commit `866622423fde9983897ec8762712eb659c4f8714`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/opensuse/hammer2/assessment.json`.

- **HAMMER2-SUPPLEMENT** — Execute the retained representative native inner plus three directory-engine namespace scopes using the existing harness; bind caller/mount/artifact identities, settle the retained permission evidence, preserve protected data and prove normal closes.
  - Complexity: Low. Existing native driver, formatter, product integration and eleven-action harness are available; bounded verification and evidence reconciliation remain, with no identified HAMMER2 implementation or kernel change.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/device/final-device-576.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/filesystem-feature-observations.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/foreign-uid-proof/audit-index.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/foreign-uid-proof/native-evidence/foreign-uid-proof-20261127-v1/luks1-ext4/foreign.stdout`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/ntfs-root-candidate-1/namespace-plan-v1.json`
- 8 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### ntfs: Completion 4/5; fixed support 4/5

**Starting judgement:** The fresh-root fix, native full-six candidate stage and targeted product/component/NTFS namespace qualification are complete. Actual installed RPM remains e927; release/install integration and affected installed verification remain minor technical work.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ntfs.md` (report commit `b60469db2ce94c4ecdc0840f665b87ea7f702af4`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/opensuse/ntfs/assessment.json`.

- **NTFS-RELEASE** — Integrate the qualified correction into the released/native installed artifact with explicit source/component identity, then finish affected installed-path verification; reuse matching completed candidate gates and preserve ordinary-open metadata.
  - Complexity: Low. Reuse completed native builds, full-six staging and targeted product/component/namespace gates. Work is bounded package/install integration and affected verification, with no new driver/kernel/backend design established as necessary.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `crates/lurker-core/src/linux_workflow.rs`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/ntfs-root-candidate-1/first4-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/ntfs-root-candidate-1/followup-native-evidence/namespace-ntfs-v1/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/ntfs-root-candidate-1/old-open-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/foreign-uid-proof/native-controls-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
- 4 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### exfat: Completion 4/5; fixed support 4/5

**Starting judgement:** Minor live testing remains: the explicitly retained four exFAT mounted namespace scopes are unexecuted. Original twelve lifecycle rows and representative inner-route owner/foreign access proof passed. Existing NTFS namespace work does not close this pair, so this is not documentation-only closeout.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/exfat.md` (report commit `90ded28a3c80fe498f6b9657c209ab854efc347d`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/opensuse/exfat/assessment.json`.

- **EXFAT-NAMESPACE** — Run the existing eleven-action probe as the intended caller on one normally opened native exFAT encrypted filesystem and gocryptfs, CryFS, Cryptomator backed by exFAT; bind mount/backing identity, require normal zero worker exits, unchanged protected data and normal closes,then consolidate the four receipts. Preserve established representative permission scope; no broad matrix repetition is required.
  - Complexity: Low. Four bounded sessions reuse a working native driver and qualified existing harness. No new kernel, formatter or encryption implementation was identified; live rename/unlink/rmdir proof remains technical work.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/opensuse/exfat/lifecycle-review.json`
- `target/goal-validation/pair-progress-20261128/opensuse/exfat/ssh-observation.json`
- `target/goal-validation/pair-progress-20261128/opensuse/exfat/ssh-relocated-observation.json`
- `target/goal-validation/pair-progress-20261128/opensuse/exfat/ssh-reboot-source-observation.json`
- `target/goal-validation/pair-progress-20261128/opensuse/exfat/source-review.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
- 4 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### zfs: Completion 4/5; fixed support 4/5

**Starting judgement:** Native route and ordinary container/device payload qualification are complete; the retained four-scope namespace supplement requires engineering execution. No new ZFS product defect was established.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/zfs.md` (report commit `2d3a4e37fc6a10810f58f0bd1c8d4d14c3cf1587`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/opensuse/zfs/assessment.json`.

- **ZFS-NAMESPACE** — Complete the retained four-scope eleven-action namespace supplement on one encrypted native ZFS mount and gocryptfs/CryFS/Cryptomator on ZFS backing, preserving caller/mount identity, ownership/permission observations, protected data, normal worker exit and normal closes.
  - Complexity: Low. Four bounded scopes use the existing qualified harness and demonstrated native/engine routes; fixture selection and guarded functional execution remain, without indicated kernel or product design work.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/pair-progress-20261128/opensuse/zfs/selected-raw-receipts.json`
- `target/goal-validation/pair-progress-20261128/opensuse/zfs/source-comparison.json`
- `target/goal-validation/pair-progress-20261128/opensuse/zfs/ssh-inventory.txt`
- `target/goal-validation/pair-progress-20261128/opensuse/zfs/ssh-inventory-continuation.txt`
- `target/goal-validation/pair-progress-20261128/opensuse/zfs/ssh-root-pair-records.txt`
- `target/goal-validation/pair-progress-20261128/opensuse/zfs/ssh-raw-identity-and-gates.txt`
- 4 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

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
