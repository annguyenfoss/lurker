# Goal: finish the remaining Lurker work on openSUSE

## 1. Context and goal

You are an independent Codex instance assigned only to **openSUSE**, inventory
key **opensuse**. The user will give you this file and ask you to carry it out. Start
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
There are **10 retained pairs** and **0 FINISHED pairs** on this host.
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
| btrfs | 4/5 | 4/5 | Finish the retained tasks below |
| xfs | 4/5 | 4/5 | Finish the retained tasks below |
| apfs | 4/5 | 4/5 | Finish the retained tasks below |
| ufs1 | 4/5 | 4/5 | Finish the retained tasks below |
| ufs2 | 4/5 | 4/5 | Finish the retained tasks below |
| hammer2 | 4/5 | 4/5 | Finish the retained tasks below |
| ntfs | 4/5 | 4/5 | Finish the retained tasks below |
| exfat | 4/5 | 4/5 | Finish the retained tasks below |
| zfs | 4/5 | 4/5 | Finish the retained tasks below |

## 2. Prerequisites, tools and host access

- Canonical repository and historical evidence: `/home/adjutant/workspace/engineering/adjutant/lurker`.
- Your SSH target: `adjutant@opensuse-core-01`; expected Linux/x86_64.
  Resolve the actual inventory in scripts/remote-test/hosts.json. Use existing SSH
  configuration/agent/authorized keys. Buran permits scoped passwordless sudo;
  VM sudo credentials were supplied separately by the user, not in this tracked
  plan. Discover existing authorized root-key/sudo -n access before asking for
  credentials. If access actually fails for missing credentials, request secure
  user input in THIS instance; never put secrets in argv, commits or logs.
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
Only write `opensuse.json`; read peer files. Include session identity, host/worktree,
branch/full SHAs, current tags, actual jobs/run IDs, locks/retained fixtures,
absolute evidence paths, dependency requests, next action and terminal state.
Write via temporary sibling plus atomic rename; no passwords. Claim your host
with atomic mkdir `claims/opensuse` there, recording owner identity. An existing claim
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
   report. No new NTFS kernel driver or filesystem-support score change is needed.

#### Shared Linux UFS2 failure investigation gate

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


### Retained work packages

#### ext4 — Completion 4/5; fixed support 4/5

Create/read-write/persistence and four representative owner/foreign-user scopes pass; four retained mounted namespace scopes still require execution. Minor qualification remains, not documentation only.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ext4.md` (commit `5e0213738e14078ad13fef2ce5a848ec71f8c51e`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/opensuse/ext4/assessment.json`.

- **EXT4-NAMESPACE:** Execute the existing identity-checked eleven-action namespace benchmark on native encrypted ext4 plus gocryptfs, CryFS and Cryptomator backed by ext4; preserve protected data, close normally, and reconcile existing passing permission receipts.
  - Complexity: Low. Existing common harness and qualified ext4 lifecycles/permission samples make this four bounded native cases plus evidence reconciliation; no current ext4 defect or prerequisite implementation was demonstrated.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/opensuse/ext4/remote-observation.json`
- `target/goal-validation/pair-progress-20261128/opensuse/ext4/local-lifecycle-review.json`
- `target/goal-validation/pair-progress-20261128/opensuse/ext4/evidence-hashes.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/validation/final-reboot-six-678.json`

#### btrfs — Completion 4/5; fixed support 4/5

Ordinary lifecycle, persistence and representative permissions are complete. Four explicitly retained Btrfs namespace scopes require minor live qualification; this is more than documentation consolidation.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/btrfs.md` (commit `9e8ee918ad2649b36d9e443931b3cf580c75fdd5`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/opensuse/btrfs/assessment.json`.

- **BTRFS-NAMESPACE:** Execute and consolidate four retained eleven-action namespace scopes as UID 1300: one native Btrfs mount plus gocryptfs, CryFS and Cryptomator plaintext on Btrfs; verify mount/source identity, protected bytes/metadata, worker exit zero and normal closes.
  - Complexity: Low. Four bounded sessions reuse qualified Btrfs product routes and the committed shared namespace harness. No implementation repair, new prerequisite, full matrix repeat or reboot identified.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/device/final-device-576.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/validation/final-reboot-six-678.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/validation/final-reboot-physical-678.json`

#### xfs — Completion 4/5; fixed support 4/5

Original native/container/device and e927 unprivileged XFS lifecycles are established; explicitly retained small namespace and caller/foreign-user supplements require live product sessions. No XFS implementation defect identified; these are technical checks rather than documentation-only work.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/xfs.md` (commit `45229c3cf5877fbc9be6c2d94c92e9a002b11072`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/opensuse/xfs/assessment.json`.

- **XFS-NAMESPACE:** Complete the retained eleven-action namespace supplement on one native XFS mount and each of gocryptfs, CryFS and Cryptomator backed by XFS, binding actual caller/mount identity, preserved payload, successful worker exit and normal product close.
  - Complexity: Low. Four bounded mounted scopes can reuse the existing namespace probe and qualified routes. No new filesystem integration, driver or kernel work is indicated.
- **XFS-PERMISSIONS:** Close uncovered XFS-specific owner access and unrelated-user denial with traversable ancestor controls and actual credentials; reconcile native and directory-backing scope without treating other-filesystem checks as XFS passes.
  - Complexity: Low. Existing credential and owner/foreign controllers supply the machinery. Remaining work is scoped runtime verification and diagnosis only if an actual failure is exposed.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/opensuse/xfs/local-evidence-review.json`
- `target/goal-validation/pair-progress-20261128/opensuse/xfs/ssh-observation.txt`
- `target/goal-validation/pair-progress-20261128/opensuse/xfs/ssh-latest-gates.txt`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`

#### apfs — Completion 4/5; fixed support 4/5

Original native APFS lifecycles pass. The explicitly retained four-scope namespace and actual caller/foreign-user APFS supplement remain minor live qualification work; no APFS implementation defect was established.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/apfs.md` (commit `ea91630422f24e0dd860e300be995aa2d2fae213`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/opensuse/apfs/assessment.json`.

- **APFS-NAMESPACE:** Execute the retained native APFS plus three directory-plaintext namespace scopes with protected-data checks, caller identity and normal closes.
  - Complexity: Low. Existing eleven-action identity-bound harness and established writable APFS provider are available; no implementation change is presently established.
- **APFS-PERMISSIONS:** Resolve the retained APFS caller/foreign-user coverage with actual owner I/O and denial attempts under traversable ancestors, preserving existing ACL limits.
  - Complexity: Low. Reuse the established separate-UID/traversal-control method and reconcile the bounded APFS routes; no new permission defect is assumed.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/device/final-device-576.json`
- `target/goal-validation/pair-progress-20261128/opensuse/apfs/apfs-lifecycle-summary.json`
- `target/goal-validation/pair-progress-20261128/opensuse/apfs/remote-root-evidence.json`

#### ufs1 — Completion 4/5; fixed support 4/5

Original twelve UFS1 lifecycles passed. The retained four-scope mounted namespace supplement and uncovered UFS1 caller/foreign-access observations remain minor technical verification, not documentation-only consolidation. No new implementation defect was established.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ufs1.md` (commit `12472bdd08f944f4308c6a3612acc8f9f32a8dce`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/opensuse/ufs1/assessment.json`.

- **UFS1-NAMESPACE:** Complete the existing eleven-action mounted namespace supplement on one native UFS1 mount and gocryptfs, CryFS and Cryptomator plaintext mounts backed by UFS1; bind actual caller, provider and mount identities, protect existing payload and record normal closes.
  - Complexity: Low. Four bounded sessions use a qualified writable packaged UFS provider and existing namespace harness. Backend/protected-data identity and normal closes need care; no new code or broad matrix is presently indicated.
- **UFS1-PERMISSIONS:** Resolve uncovered UFS1 caller/foreign-user observations using real owner/foreign processes with independently traversable ancestors and recorded capabilities. Reconcile representative coverage without inventing an exhaustive backend matrix.
  - Complexity: Low. Reuse established owner/foreign-process procedure on missing UFS1 scope, with actual traversal and identity evidence. No new kernel work or permission mechanism is indicated.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/opensuse/ufs1/ssh-observation.txt`
- `target/goal-validation/pair-progress-20261128/opensuse/ufs1/ssh-root-observation.txt`
- `target/goal-validation/pair-progress-20261128/opensuse/ufs1/ssh-permission-scope.txt`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`

#### ufs2 — Completion 4/5; fixed support 4/5

Basic product integration, create/read/write/persistence and prerequisite controls are complete in their recorded scope. The shared-driver applicability assessment and small held namespace/permission supplement remain technical work, so this is not documentation-only 5/5 or FINISHED. No openSUSE unlink failure has been established.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ufs2.md` (commit `599f9a0c43ee176abc16958bdf838e52ff4bd116`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/opensuse/ufs2/assessment.json`.

- **UFS2-APPLICABILITY:** Resolve applicability of the shared ordinary-unlink/daemon-loss finding to the retained openSUSE driver and layouts before releasing the hold. No openSUSE failure or confirmed crash cause is currently established.
  - Complexity: Moderate. The same allocator source is retained, but failures elsewhere are layout-dependent and lack captured daemon exit/backtrace. Source matching establishes exposure to the hypothesis, not its runtime cause or openSUSE applicability.
- **UFS2-NAMESPACE:** After the applicability hold is resolved, finish the retained native UFS2 and three UFS2-backed directory-engine namespace scopes, including real unlink/rmdir, worker exit and normal close evidence; reconcile their exact source/driver scope.
  - Complexity: Low, conditional. The eleven-action harness and prior fixtures/provenance exist; four bounded scopes remain after the hold. Any newly observed failure would require separate diagnosis rather than a presumed pass.
- **UFS2-PERMISSIONS:** Finish the already prepared, unstarted LUKS1/UFS2 representative caller/foreign-user permission sample and report its scope, without duplicating completed other-filesystem samples.
  - Complexity: Low, conditional. The approved single representative has an existing plan and controller; it was never launched. Actual owner/foreign calls with traversable ancestors are still needed, rather than metadata inference.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-678-ufs2-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/device/final-device-678-ufs2.json`
- `target/goal-validation/pair-progress-20261128/opensuse/ufs2/ssh-observation.stdout`
- `target/goal-validation/pair-progress-20261128/opensuse/ufs2/ssh-retained.stdout`

#### hammer2 — Completion 4/5; fixed support 4/5

Original native integration and twelve container/device/backing lifecycles pass; retained HAMMER2 namespace/permission supplement remains unexecuted, a minor technical verification task.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/hammer2.md` (commit `866622423fde9983897ec8762712eb659c4f8714`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/opensuse/hammer2/assessment.json`.

- **HAMMER2-SUPPLEMENT:** Execute the retained representative native inner plus three directory-engine namespace scopes using the existing harness; bind caller/mount/artifact identities, settle the retained permission evidence, preserve protected data and prove normal closes.
  - Complexity: Low. Existing native driver, formatter, product integration and eleven-action harness are available; bounded verification and evidence reconciliation remain, with no identified HAMMER2 implementation or kernel change.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/device/final-device-576.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/filesystem-feature-observations.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/foreign-uid-proof/audit-index.json`

#### ntfs — Completion 4/5; fixed support 4/5

The fresh-root fix, native full-six candidate stage and targeted product/component/NTFS namespace qualification are complete. Actual installed RPM remains e927; release/install integration and affected installed verification remain minor technical work.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/ntfs.md` (commit `b60469db2ce94c4ecdc0840f665b87ea7f702af4`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/opensuse/ntfs/assessment.json`.

- **NTFS-RELEASE:** Integrate the qualified correction into the released/native installed artifact with explicit source/component identity, then finish affected installed-path verification; reuse matching completed candidate gates and preserve ordinary-open metadata.
  - Complexity: Low. Reuse completed native builds, full-six staging and targeted product/component/namespace gates. Work is bounded package/install integration and affected verification, with no new driver/kernel/backend design established as necessary.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `crates/lurker-core/src/linux_workflow.rs`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/ntfs-root-candidate-1/first4-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/ntfs-root-candidate-1/followup-native-evidence/namespace-ntfs-v1/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/opensuse/build/ntfs-root-candidate-1/old-open-result.json`

#### exfat — Completion 4/5; fixed support 4/5

Minor live testing remains: the explicitly retained four exFAT mounted namespace scopes are unexecuted. Original twelve lifecycle rows and representative inner-route owner/foreign access proof passed. Existing NTFS namespace work does not close this pair, so this is not documentation-only closeout.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/exfat.md` (commit `90ded28a3c80fe498f6b9657c209ab854efc347d`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/opensuse/exfat/assessment.json`.

- **EXFAT-NAMESPACE:** Run the existing eleven-action probe as the intended caller on one normally opened native exFAT encrypted filesystem and gocryptfs, CryFS, Cryptomator backed by exFAT; bind mount/backing identity, require normal zero worker exits, unchanged protected data and normal closes,then consolidate the four receipts. Preserve established representative permission scope; no broad matrix repetition is required.
  - Complexity: Low. Four bounded sessions reuse a working native driver and qualified existing harness. No new kernel, formatter or encryption implementation was identified; live rename/unlink/rmdir proof remains technical work.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/opensuse/exfat/lifecycle-review.json`
- `target/goal-validation/pair-progress-20261128/opensuse/exfat/ssh-observation.json`
- `target/goal-validation/pair-progress-20261128/opensuse/exfat/ssh-relocated-observation.json`
- `target/goal-validation/pair-progress-20261128/opensuse/exfat/ssh-reboot-source-observation.json`

#### zfs — Completion 4/5; fixed support 4/5

Native route and ordinary container/device payload qualification are complete; the retained four-scope namespace supplement requires engineering execution. No new ZFS product defect was established.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/zfs.md` (commit `2d3a4e37fc6a10810f58f0bd1c8d4d14c3cf1587`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/opensuse/zfs/assessment.json`.

- **ZFS-NAMESPACE:** Complete the retained four-scope eleven-action namespace supplement on one encrypted native ZFS mount and gocryptfs/CryFS/Cryptomator on ZFS backing, preserving caller/mount identity, ownership/permission observations, protected data, normal worker exit and normal closes.
  - Complexity: Low. Four bounded scopes use the existing qualified harness and demonstrated native/engine routes; fixture selection and guarded functional execution remain, without indicated kernel or product design work.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/opensuse/zfs/selected-raw-receipts.json`
- `target/goal-validation/pair-progress-20261128/opensuse/zfs/source-comparison.json`
- `target/goal-validation/pair-progress-20261128/opensuse/zfs/ssh-inventory.txt`
- `target/goal-validation/pair-progress-20261128/opensuse/zfs/ssh-inventory-continuation.txt`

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
  your worktree: `python scripts/remote-test.py start --hosts opensuse --suite workspace`.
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
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/opensuse/`
with clear preflight/build/cases/validation/logs/checkpoints/manifests and unique
run IDs. Use remote isolated source/staging and durable cache/build storage whose
location/capacity was measured. Large logs, binaries, PDFs and failed fixtures
stay uncommitted. Track concise human results in your worktree at
`DIRECTIVES/PLAN/HOST_FINISH_20261128/results/opensuse.md`, linking decisive raw receipts.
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
