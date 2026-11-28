# macOS: standalone host completion plan

Prepared: 2026-11-28. Planning baseline: `56587611dfe5f10a61f552d515701d29e43131f1`.
Execution: **NOT STARTED by this handoff**. Launch exactly one independent Codex instance for inventory
key `macos`, SSH `adjutant@buran`, expected Darwin/arm64.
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
Your inventory key: **macos**. Your mandatory editable worktree:
`/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-macos`.
Your branch: `host-finish-20261128-macos`.
Shared private coordination root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/coordination`.

1. Inspect canonical HEAD/branch/status/index and read this plan first. Determine
   the common launch revision using:
   `git -C /home/adjutant/workspace/engineering/adjutant/lurker log -1 --format=%H -- DIRECTIVES/PLAN/macos_FINISH_20261128`.
   Save its full SHA as PLAN_BASE; confirm it contains this independent-startup
   section and all eleven plans. The old planning baseline at this file's top is
   historical, not a command to reset to it. Later product fixes arrive as named
   dependency commits. Record any launch-revision difference between peers before
   sharing artifacts; do not assume branches have identical inputs.
2. Create parent directories under the shared coordination root, then atomically
   mkdir `hosts/macos.claim` to claim this host. Write owner.json with unique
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
   absolute `target/goal-validation/host-finish-20261128/macos/` with unique run
   subdirectories, or to your runner directory with an absolute checkpoint link.
   Do not infer evidence is missing from an empty new-worktree target/ directory.
5. Publish `status/macos.json` under the shared coordination root; only this owner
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
the responding owner alone writes `replies/REQUEST_UUID-macos.json`. Use atomic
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
`python scripts/remote-test.py start --hosts macos --suite workspace`.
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
`target/goal-validation/host-finish-20261128/macos/{preflight,checkpoints,build,cases,validation,logs,manifests}/`.
Use remote `/tmp/lurker-host-finish-20261128-macos/RUN_ID/` for isolated source/job
state only if space/lifetime fit; put durable large artifacts under an inventoried
host cache or /srv/build/lurker-host-finish-20261128-macos/ when appropriate.
Do not move an existing fixture by guessing a destination. Preserve originals and
failed attempts. Keep raw logs/payloads/binaries out of git. Track concise human
results in DIRECTIVES/PLAN/HOST_FINISH_20261128/results/macos.md and update affected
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
| btrfs | 2/5 | 2/5 | Finish retained tags below |
| xfs | 2/5 | 2/5 | Finish retained tags below |
| apfs | 4/5 | 4/5 | Finish retained tags below |
| ufs1 | FINISHED | 0/5 | Preserve closed scope |
| ufs2 | FINISHED | 4/5 | Preserve closed scope |
| hammer2 | FINISHED | 0/5 | Preserve closed scope |
| ntfs | FINISHED | 4/5 | Preserve closed scope |
| exfat | 4/5 | 4/5 | Finish retained tags below |
| zfs | FINISHED | 4/5 | Preserve closed scope |

Source of support: DIRECTIVES/PLAN/LAST_STATUS_BEFORE_GOL_CRASH.md. Latest
completion baseline: DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/REPORT.md, consolidated
in commit 56587611dfe5f10a61f552d515701d29e43131f1. Pair assessment timestamps are
historical read-only observations, not new live-test receipts.

## Ordered host work: finish three bounded findings and two native routes

Buran is the shared physical Mac, last observed macOS27.2.1/26B131 Darwin27.2
arm64 with installed025f558. NEVER reboot/shut down it or change boot/security
policy casually. Prefer unprivileged work; scoped passwordless sudo is available.
Use small private app/DMG copies and disposable file fixtures; USB is bandwidth
limited and no new USB mutation is implied by the current remaining findings.
NTFS/UFS2/ZFS newly FINISHED assessments and UFS1/HAMMER2 closed limitations stay
closed. Do not repeat their proof6 representative tail or every-engine matrix.

### A. Three bounded remaining findings, one evidence/diagnostic batch

- APFS: observed noowners mounting allowed foreign read0600/write0700 after
  searchable ancestors. hdiutil attach omits -owners and native manuals describe
  owners-on. Reproduce equivalent native attach policy on disposable fixture,
  establish intended integration vs settled host limit, apply narrowly scoped
  ordinary userspace policy correction if required, and verify caller/foreign,
  mounted deletion, normal close/reopen and data. Do not claim a permission
  workaround from inaccessible parents. No support-score change.
- ext4: gocryptfs empty plaintext directory rmdir returned ENOTEMPTY66; inner ext4
  namespace/deletion itself passed. AppleDouble-IV sidecar correlation is not
  proven cause. Compare pinned unmodified upstream on same macFUSE ext4 backing,
  credential and FUSE-T FSKit plaintext workload; attribute exact operation,
  correct eligible integration or demonstrate bounded upstream limit, then
  targeted namespace/normal-close/reopen/absence. No blanket sidecar deletion.
- exFAT: CryFS directory-preparation grouped mkdir/chmod returned EIO. Exact failed
  syscall UNKNOWN: existence of0755 dir does not prove mkdir succeeded or chmod
  failed. Capture actual boundary using equivalent pinned upstream/native
  backing/transport, disposition and affected normal-close/reopen/namespace.
  Keep FUSE-T/FSKit plaintext separate from macFUSE exFAT ciphertext backing.

Batch compatible code changes and rebuild only the affected artifacts; reuse the
installed baseline for initial equivalent controls when inputs still match.

### B. Shared Btrfs/XFS guardian/service/core integration

Read native/macos/{guardian-service.md,guardian-service.h,guardian.md,
lkl-guardian-launch.h,lkl-guardian-native.h,lkl-guardian-worker.h}, native/lkl
common contracts, scripts/build-macos-lkl-filesystem-driver.py and current macos
core dispatch. Resolve exact remaining files from pair reports. Older native
formatter/RW controls passed; CURRENT released-library guardian has compile/
refusal only: valid BIND/init/real storage is unqualified. Do not promote it from
old library hashes or fake workers. XFS dispatch currently refuses; Btrfs retains
reachable legacy VM transport, which must not qualify or silently fallback.

1. Agree common protocol edits with FreeBSD shared owner before touching native/lkl.
   Complete standalone public service bootstrap, caller binding, checked RETIRE
   terminal acknowledgement/service exit and owned-worker wait semantics. Keep
   sticky storage errors, provider custody, real source/status/native-FSID/process/
   boot identities. Persisted drained status or disappearance is insufficient.
2. Use the existing released eligible library and documented Darwin symbol-export
   procedure. Prove valid BIND, real worker startup/library initialization, actual
   native mount/readiness identity, RW, drain/flush and sticky-error/fault controls.
   No new embedded-kernel ABI/teardown invention; if the library needs that, stop
   the ineligible branch and reconcile a demonstrated eligible alternative/limit.
3. Integrate core Session/Registry, capability fencing and source ownership with
   actual encrypted VeraCrypt decrypted-file provider, native formatter and fresh
   root initialization; owned close/recovery keeps crypto until authenticated
   final success. Regular-file proof does not admit mapped providers. Retained
   Apple/mapped route needs independent geometry/identity/flush custody controls
   before admission. Legacy helpers must refuse new sessions they cannot close.
4. Reconcile/remove ineligible VM/SSHFS runtime selection for the target route;
   fail safely when native prerequisites are absent. Filesystem tools/driver and
   FUSE remain separately installed administrator-controlled dependencies.
5. Qualify Btrfs and XFS separately through actual encrypted Create, RW payload,
   namespace/permissions, busy/failed close, recovery and extra close/reopen;
   applicable source-kind/backing scopes from the ledger, no fake full matrix.
   Keep old installedv13, privatev14 and released-library candidate identities
   separate. Buran reboot remains UNEXERCISED.

### C. One frozen native package and final qualification

Use scripts/build-macos-backends.py, build-folder-backends.py,
build-cryptomator.py and build-macos-dmg.py according to changed inputs; do not
rebuild all engines merely because a core file changed. Native VeraCrypt uses
qualified macFUSE transport; default FUSE-T SMB is ineligible here. Directory
engines use qualified local FUSE-T FSKit (gocryptfs helper1.2.9); report actual
transport. Prefer existing mature drivers and installed prerequisites, no in-house
FSKit/FUSE replacement. macOS symbols/export procedure is allowed, arbitrary
vendor/kernel patches are not automatically approved.

Extract/copy the exact candidate DMG app into the private test location; verify
CLI/helper/desktop/backend/library hashes, dependency closure, trusted escalation
and native launch/callback behavior. Keep ad-hoc developer signing distinct from
public notarized releases; no public signing/publishing task implied. Run affected
workspace/package/native checks, the three corrected/limited finding cases and
new Btrfs/XFS installed workflows. Do not reopen completed NTFS/UFS2/ZFS cases
merely because they were adjacent in the old representative batch.

## Pair-by-pair work packages and acceptance mapping

### ext4: Completion 4/5; fixed support 4/5

**Starting judgement:** Existing encrypted-image, directory-payload and helper/package qualification is retained. The newer inner-ext4 namespace/deleted-absence sample passed, but actual gocryptfs-on-ext4 empty-directory ENOTEMPTY needs a bounded technical disposition and targeted verification; this is not documentation-only or a full implementation project.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/ext4.md` (report commit `c84cb2b1cd093ec3f170fdcf9b5505bf50a5142f`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/macos/ext4/assessment.json`.

- **EXT4-GOCRYPTFS-RMDIR** — Attribute plaintext empty-directory ENOTEMPTY with an equivalent pinned upstream/native-driver control, resolve any eligible application integration fault or document the demonstrated configuration/workload limitation, then verify the supported namespace/normal-close/reopen/deleted-absence boundary without blanket AppleDouble deletion.
  - Complexity: Medium. Small reproducible operation and retained fixture bound the work, but gocryptfs, Darwin transport and macFUSE ext4 backing require comparison before causal attribution; sidecar correlation is insufficient.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/lurker-fs-cli-2b7gg4pu/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/lurker-fs-cli-zek9be0x/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/renewed-directory-ext4-hhpc7p9h/receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/renewed-apple-helper-ext4-8z459cch/receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/renewed-package-evidence/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/proof6-closeout-1/collected/proof6-closeout-2/run-result.json`
- 10 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### btrfs: Completion 2/5; fixed support 2/5

**Starting judgement:** Major engineering remains before a first safe native encrypted product route: the formatter/older driver prove component functionality, while current released-library/guardian evidence stops at compilation and refusal. Supervisor, provider and core implementation plus native package qualification remain, rather than documentation-only closeout.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/btrfs.md` (report commit `fbb104e8f7b87b89fc83b23f52167c47fb0cdf91`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/macos/btrfs/assessment.json`.

- **BTRFS-GUARDIAN** — Complete public supervisor/caller and final RETIRE acknowledgement/exit policy; qualify valid worker BIND, released-library initialization, native mounted identity, checked drain, sticky errors and custody using existing interfaces.
  - Complexity: High. Live peer/process identity, actual owned worker wait, filesystem drain, backing custody and replayable RPC must agree. Real valid startup against the released library and final service exit remain unqualified.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **BTRFS-PRODUCT** — Integrate native Create/open/close into core sessions with actual VeraCrypt decrypted-file provider controls, fresh-root ownership and trusted host tools; reconcile reachable ineligible VM/SSHFS path. Mapped-provider admission separately requires geometry, identity and flush proof.
  - Complexity: High. Core still uses VM transport; the new guardian owns exact regular-file descriptors. Crypto provider, formatter, initialization and durable session integration need product code, with mapped devices a separate boundary.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **BTRFS-QUALIFICATION** — Qualify the resulting exact CLI and desktop/helper package through native encrypted payload, normal-close/reopen/append, permission/refusal/recovery and applicable backing/source-kind scopes; document retained limits using extra reopen, never a Buran reboot.
  - Complexity: High. Host-tool success must become an encrypted product/frontend/package result. Old installed v13, private checked-halt v14 and current released-library guardian have distinct identities and evidence scopes.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/macos/build/guardian-driver-integration-1/retained/guardian-driver-integration-2/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/build/release-lkl-2cdd-1/retained/release-lkl-2cdd-4/source-provenance.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/guardian-service-1/retained/guardian-service-1/attempt-3/control.log`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/native-lkl-installed-v13/btrfs/retained/native-btrfs-create-1/cold-validation-v3.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/native-lkl-installed-v13/btrfs/retained/native-btrfs-created-mounted-controls/receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/native-lkl-installed-v13/btrfs/retained/native-btrfs-created-mounted-controls/btrfs/driver-3.log`
- 15 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### xfs: Completion 2/5; fixed support 2/5

**Starting judgement:** Major implementation remains before the first safe encrypted product route. Native formatter/RW controls and dummy guardian controls are substantial completed prerequisites, but current XFS dispatch refuses operations; the released-library real-worker candidate has only compile/refusal evidence and no valid BIND, initialization or storage execution.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/xfs.md` (report commit `2d9dfc3e0a504ae8b172f23ae04d5e86e232f099`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/macos/xfs/assessment.json`.

- **MAC-XFS-SERVICE** — Finish the standalone public guardian entry and checked RETIRE/final service exit acknowledgement. The finalization proposal is source-only; preserve live correlated storage authority and failure custody.
  - Complexity: High. A real long-lived service must complete metadata retirement without claiming worker/provider success from files or disappearance; terminal acknowledgement is still only a design proposal.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **MAC-XFS-NATIVE-PILOT** — Exercise valid BIND, actual native identities, released-library initialization and mounted RW/drain/fault controls on the exact guardian candidate. Carry old library/driver controls under their original identities.
  - Complexity: High. The selected released library has never initialized in these receipts; real worker/FUSE identity and failure-retention composition must first be demonstrated.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **MAC-XFS-CORE-CREATE** — Integrate core/session/capability fencing and owned-session close, narrowly initialize new filesystem ownership, and qualify actual encrypted VeraCrypt views plus any retained Apple/mapped-provider route with checked geometry, flush and identity.
  - Complexity: High. Changes cross core dispatch, persisted source/process/status identity, crypto-provider teardown, fresh-root ownership and legacy-helper fences. Regular-file prototype assumptions do not cover mapped providers.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.
- **MAC-XFS-INSTALLED** — Qualify administrator-controlled external prerequisites and one frozen installed CLI/helper/desktop package through create, RW payload, normal closes/reopens and scoped lifecycle/failure controls; retain Buran reboot as unexercised.
  - Complexity: Moderate. A bounded native installation/frontend acceptance batch is defined once integration is stable, but it is actual technical qualification rather than report consolidation.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `crates/lurker-core/src/macos/filesystems.rs`
- `native/macos/lkl-guardian-launch.h`
- `native/macos/lkl-guardian-worker.h`
- `native/macos/lklfuse-darwin.patch`
- `scripts/build-macos-lkl-filesystem-driver.py`
- `target/goal-validation/native-fresh-20261127/hosts/macos/build/guardian-driver-integration-1/retained/guardian-driver-integration-2/result.json`
- 10 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### apfs: Completion 4/5; fixed support 4/5

**Starting judgement:** Mounted deletion/normal reopen is complete; a bounded plaintext mount-policy isolation investigation and affected regression remain, so this is minor technical work rather than documentation-only.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/apfs.md` (report commit `607a45f9ffae808c6cda16fd4a7e7eb032545e4d`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/macos/apfs/assessment.json`.

- **APFS-MOUNT-PRIVACY** — Resolve observed noowners foreign read/write against ordinary native mounting policy, apply any required userspace correction and run the smallest affected denial/close/reopen check; distinguish integration choice from settled limitation.
  - Complexity: Low. Existing create/write/persistence routes pass; established native policy evaluation and focused regression remain. No kernel work, full matrix repeat or new USB mutation is inferred.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/proof6-closeout-1/collected/proof6-closeout-2/run-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/proof6-closeout-1/collected/proof6-closeout-3/run-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/proof6-closeout-1/collected/proof6-closeout-5/run-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/proof6-closeout-1/collected/proof6-closeout-6/run-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/proof6-closeout-1/attempt-2/controller.py`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/renewed-case-index.json`
- 5 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

### exfat: Completion 4/5; fixed support 4/5

**Starting judgement:** One bounded CryFS directory-preparation EIO still needs technical attribution and disposition, followed by the affected namespace/persistence closeout. Existing complete lifecycle cells remain closed; no new filesystem integration is required.

**Read before executing:** `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/exfat.md` (report commit `dfa6e6ecfb258ff62257faa8593060963e418bc8`).
Private structured assessment: `target/goal-validation/pair-progress-20261128/macos/exfat/assessment.json`.

- **CRYFS-EXFAT-EIO** — Attribute the first CryFS plaintext mkdir/chmod-boundary EIO using an equivalent unmodified-upstream control on the recorded native backing/transport; exact failing syscall is unknown. Correct ordinary integration if implicated or document a demonstrated bounded limitation, then close the affected namespace/normal-close/reopen check.
  - Complexity: Moderate. The scope is small with retained fixtures, but plaintext CryFS via FUSE-T/FSKit and ciphertext exFAT via macFUSE are separate layers. The serialized error and successful cleanup do not establish cause; no equivalent upstream control was located.
  - Terminal proof: case-ledger row bearing this exact tag, linked actual
    implementation/configuration commit if any, decisive raw execution outcome,
    unchanged protected hashes and owned resource cleanup; for delivery tags,
    package/component identities plus affected installed-path acceptance; for
    ledger-only work, verified source/receipt pointers and committed report.

**Evidence entry points (follow the pair report for full paths and identities):**

- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/lurker-fs-cli-wa2nd1zz/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/lurker-fs-cli-pkrcrau2/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/renewed-directory-exfat-cof3jtqw/receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/renewed-directory-exfat-knjkmbc_/receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/renewed-package-evidence/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/renewed-desktop-veracrypt-7gina4kn/receipt.json`
- 10 further indexed receipts in the structured assessment; inspect relevant decisive raw logs, not just summaries.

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
