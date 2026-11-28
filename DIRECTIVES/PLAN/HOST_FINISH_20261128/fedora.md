# Goal: finish the remaining Lurker work on Fedora

## 1. Context and goal

You are an independent Codex instance assigned only to **Fedora**, inventory
key **fedora**. The user will give you this file and ask you to carry it out. Start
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
There are **2 retained pairs** and **8 FINISHED pairs** on this host.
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
| ext4 | FINISHED | 5/5 | Preserve closed scope |
| btrfs | FINISHED | 5/5 | Preserve closed scope |
| xfs | FINISHED | 5/5 | Preserve closed scope |
| apfs | FINISHED | 5/5 | Preserve closed scope |
| ufs1 | FINISHED | 5/5 | Preserve closed scope |
| ufs2 | 3/5 | 3/5 | Finish the retained tasks below |
| hammer2 | FINISHED | 5/5 | Preserve closed scope |
| ntfs | 4/5 | 4/5 | Finish the retained tasks below |
| exfat | FINISHED | 5/5 | Preserve closed scope |
| zfs | FINISHED | 5/5 | Preserve closed scope |

## 2. Prerequisites, tools and host access

- Canonical repository and historical evidence: `/home/adjutant/workspace/engineering/adjutant/lurker`.
- Your SSH target: `adjutant@fedora-core-01`; expected Linux/x86_64.
  Resolve the actual inventory in scripts/remote-test/hosts.json. Use existing SSH
  configuration/agent/authorized keys. Buran permits scoped passwordless sudo;
  VM sudo credentials were supplied separately by the user, not in this tracked
  plan. Discover existing authorized root-key/sudo -n access before asking for
  credentials. If access actually fails for missing credentials, request secure
  user input in THIS instance; never put secrets in argv, commits or logs.
- Your dedicated local editing worktree:
  `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-fedora`;
  branch `host-finish-20261128-fedora`. Inspect canonical HEAD/status/index first.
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
Only write `fedora.json`; read peer files. Include session identity, host/worktree,
branch/full SHAs, current tags, actual jobs/run IDs, locks/retained fixtures,
absolute evidence paths, dependency requests, next action and terminal state.
Write via temporary sibling plus atomic rename; no passwords. Claim your host
with atomic mkdir `claims/fedora` there, recording owner identity. An existing claim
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

Own the shared Linux UFS2 causal investigation, coordinating exact input receipts
with Debian/Ubuntu and applicability with openSUSE. Start a bounded diagnostic
milestone, then run independent NTFS package work rather than blocking the host
behind an unbounded source search. Publish the diagnosis/remedy SHA, upstream
provenance, build flags and reproduction receipt when established. Ask each
affected host owner to validate it; Fedora success alone cannot clear them.
Fedora's eight non-NTFS/UFS2 groups are FINISHED, including the committed prior
report closeout (4a74501). Do not put them back into a 5/5 documentation queue.
Read FEDORA_UFS2_DIAGNOSIS.md, FEDORA_NAMESPACE.md and FEDORA_RESULTS.md under
NATIVE_FRESH_20261127; historical barrier/rename patches are not proof of the newly
observed failure cause. Preserve all failed receipts and actual daemon evidence.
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


### Retained work packages

#### ufs2 — Completion 3/5; fixed support 3/5

Substantial diagnosis and qualification remain: actual ordinary-unlink EIO and daemon disappearance, no captured daemon exit cause, no implemented remedy, four quarantined namespace scopes. Earlier payload/reboot passes remain valid.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/fedora/ufs2.md` (commit `5944a52af4f766eca778438b325458144f717187`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/fedora/ufs2/assessment.json`.

- **UFS2-UNLINK-CAUSE:** Confirm actual filesystem-daemon failure/exit cause with a bounded disposable-fixture investigation when authorized; preserve original failed evidence and distinguish allocator hypothesis from cause.
  - Complexity: High. No daemon wait status/backtrace; several allocator/bitmap assertions and layout dependence remain plausible.
- **UFS2-ROUTE-RESOLUTION:** Apply an eligible confirmed driver/application remedy or complete a precise bounded limitation assessment with exact inputs/provenance; do not resume excluded kernel work.
  - Complexity: High. No confirmed repair or selected ready-made remedy; change size and eligible scope depend on diagnosis.
- **UFS2-NAMESPACE-REQUALIFICATION:** After resolution, complete four native-inner/directory-backing namespace scopes, protected-byte checks and ordinary product close, plus input-affected lifecycle qualification, or explicitly close excluded scope under the evidenced limitation.
  - Complexity: Medium. Four defined scopes and existing harnesses; dependent on resolving common backing-driver failure and verifying normal close.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/fedora/ufs2/ssh-observation.json`
- `target/goal-validation/pair-progress-20261128/fedora/ufs2/local-evidence.json`
- `target/goal-validation/native-fresh-20261127/hosts/fedora/build/mounted-namespace/initial-collected/25-backing-ufs2-gocryptfs/namespace.json`
- `target/goal-validation/native-fresh-20261127/hosts/fedora/build/mounted-namespace/initial-namespace-public-receipts.tar.gz`

#### ntfs — Completion 4/5; fixed support 4/5

A shared fix is implemented and scoped elsewhere, but Fedora delivery/affected technical verification and four explicitly held namespace scopes remain. This is minor technical work, not documentation only.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/fedora/ntfs.md` (commit `175b95fd3111c83feed874b670b151b4519204ba`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/fedora/ntfs/assessment.json`.

- **NTFS-CANDIDATE:** Deliver an identified Fedora candidate containing 4cdd3e6 and complete affected fresh-create CLI/helper, caller/foreign-user, private-root persistence and existing-metadata-preservation checks within the established packaging scope.
  - Complexity: Low. The shared ordinary application fix exists and has a scoped native reference; packaging/deployment and focused Fedora verification remain without driver/kernel/crypto work.
- **NTFS-NAMESPACE:** Complete the four retained eleven-action NTFS scopes: LUKS2 inner plus gocryptfs/CryFS/Cryptomator on native NTFS backing, including identity/protected-data/normal-close gates.
  - Complexity: Low. Reuse the committed probe and retained scope plan for four explicitly unattempted scopes after candidate admission.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/fedora/validation/576505d-final-container-576505d-reconciled-matrix.json`
- `target/goal-validation/native-fresh-20261127/hosts/fedora/device/final-576505d/final-device-576505d-inner30/device.json`
- `target/goal-validation/native-fresh-20261127/hosts/fedora/device/final-576505d/final-device-576505d-directories/device-directories.json`
- `target/goal-validation/native-fresh-20261127/hosts/fedora/validation/67894f6-final-reboot-and-audit/logs/final-reboot-678-reconciled.json`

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
  your worktree: `python scripts/remote-test.py start --hosts fedora --suite workspace`.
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
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/fedora/`
with clear preflight/build/cases/validation/logs/checkpoints/manifests and unique
run IDs. Use remote isolated source/staging and durable cache/build storage whose
location/capacity was measured. Large logs, binaries, PDFs and failed fixtures
stay uncommitted. Track concise human results in your worktree at
`DIRECTIVES/PLAN/HOST_FINISH_20261128/results/fedora.md`, linking decisive raw receipts.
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
