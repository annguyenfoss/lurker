# Goal: finish the remaining Lurker work on DragonFly BSD

## 1. Context and goal

You are an independent Codex instance assigned only to **DragonFly BSD**, inventory
key **dragonflybsd**. The user will give you this file and ask you to carry it out. Start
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
There are **5 retained pairs** and **5 FINISHED pairs** on this host.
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
| ext4 | 3/5 | 5/5 | Finish the retained tasks below |
| btrfs | FINISHED | 0/5 | Preserve closed scope |
| xfs | FINISHED | 1/5 | Preserve closed scope |
| apfs | FINISHED | 1/5 | Preserve closed scope |
| ufs1 | 3/5 | 5/5 | Finish the retained tasks below |
| ufs2 | FINISHED | 0/5 | Preserve closed scope |
| hammer2 | 3/5 | 5/5 | Finish the retained tasks below |
| ntfs | 3/5 | 5/5 | Finish the retained tasks below |
| exfat | 3/5 | 5/5 | Finish the retained tasks below |
| zfs | FINISHED | 0/5 | Preserve closed scope |

## 2. Prerequisites, tools and host access

- Canonical repository and historical evidence: `/home/adjutant/workspace/engineering/adjutant/lurker`.
- Your SSH target: `adjutant@dragonflybsd-core-01`; expected DragonFly/x86_64.
  Resolve the actual inventory in scripts/remote-test/hosts.json. Use existing SSH
  configuration/agent/authorized keys. Buran permits scoped passwordless sudo;
  VM sudo credentials were supplied separately by the user, not in this tracked
  plan. Discover existing authorized root-key/sudo -n access before asking for
  credentials. If access actually fails for missing credentials, request secure
  user input in THIS instance; never put secrets in argv, commits or logs.
- Your dedicated local editing worktree:
  `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-dragonflybsd`;
  branch `host-finish-20261128-dragonflybsd`. Inspect canonical HEAD/status/index first.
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
Only write `dragonflybsd.json`; read peer files. Include session identity, host/worktree,
branch/full SHAs, current tags, actual jobs/run IDs, locks/retained fixtures,
absolute evidence paths, dependency requests, next action and terminal state.
Write via temporary sibling plus atomic rename; no passwords. Claim your host
with atomic mkdir `claims/dragonflybsd` there, recording owner identity. An existing claim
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

### Execution sequence: shared directory engines, five backing filesystems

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
   present the precise remaining provider constraint to the user with evidence.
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


### Retained work packages

#### ext4 — Completion 3/5; fixed support 5/5

Native ext4 LUKS1 and VeraCrypt container/device routes are mature and retained; three directory engines still need substantial native userspace integration and product qualification, beyond minor technical work or report consolidation.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/dragonflybsd/ext4.md` (commit `9fb9253ce4bb9e49b062c7cdf931d57b2db34e60`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/assessment.json`.

- **GOCRYPTFS-PORT:** Finish the retained 27-file userspace Go-FUSE/gocryptfs port, native ABI/syscall semantics and trusted transport/normal-close integration.
  - Complexity: High. C layout proof does not validate the uncompiled Go port, optional syscall policies, directory cookies, unsafe marshalling or transport ownership.
- **CRYFS-BROKER:** Finish safe caller-I/O, confinement and authorized native mounting while preserving memory locking and caller ownership.
  - Complexity: High. UID 1300 fails mlock and FUSE setup needs privilege; safe caller I/O, confinement and shutdown must work together.
- **CRYPTOMATOR-PROVIDER:** Implement and qualify the missing DragonFly native FUSE/JVM provider and managed lifecycle.
  - Complexity: High. No admitted native provider or mounted product pilot exists; substantive provider/lifecycle integration remains.
- **EXT4-DIRECTORY-QUALIFICATION:** Qualify each retained engine on actual ext4 backing storage, with caller/privacy, payload/namespace persistence, close/reopen/reboot and installed CLI/helper/desktop paths.
  - Complexity: Medium. Existing disk/harness work is reusable but actual engine/backing-storage, frontend and package executions are still required.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/local-evidence-review.json`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/remote-user-observation.txt`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/remote-root-observation.txt`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/remote-followup-observation.txt`

#### ufs1 — Completion 3/5; fixed support 5/5

Native disk UFS1 scope is complete; substantial retained directory-engine port, safe privilege/managed lifecycle and product qualification remain.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/dragonflybsd/ufs1.md` (commit `e224952dc411b38a50b8654976385169e4ecaacb`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/dragonflybsd/ufs1/assessment.json`.

- **DFLY-GOCRYPTFS-PORT:** Review, format and build the retained 27-file gocryptfs/Go-FUSE userspace draft against the frozen native ABI; resolve actual compile/marshalling failures before transport admission.
  - Complexity: High. Native dirent/stat/wire layouts differ from FreeBSD. The draft has never been compiled and contains explicit transport refusal stubs; passing the C probe alone removes no Go or live-I/O gate.
- **DFLY-DIRECTORY-BROKER:** Implement the trusted native mount broker, caller/held-directory checks, FUSE-FD ownership, INIT/FSID readiness, native process identity and managed normal/busy/signal/failed-close retention.
  - Complexity: High. Native mounting requires privileged mediation while encryption and caller data access remain confined. Readiness, directory-swap races, exact process/FSID identities and safe resource retention cross core, helper and engine boundaries.
- **DFLY-CRYFS-CALLER:** Complete the retained CryFS caller-safe privilege/confinement design and proof. The proposed locked-key bootstrap/arena and permanent credential drop are source-only; root-only controls do not qualify the product.
  - Complexity: High. Actual UID1300 startup fails mlock with EPERM. A prelocked arena and permanent caller drop need secure allocation lifetime/wipe/exhaustion and foreground/no-fork proof, plus ordinary mount and close integration.
- **DFLY-CRYPTOMATOR-PROVIDER:** Resolve the retained DragonFly native FUSE/JVM provider and JDK prerequisite gap before Cryptomator can be admitted; no native provider or product pass is established.
  - Complexity: High. A DragonFly FUSE2/JVM provider is absent from the qualified product route; another OS provider is not ABI-compatible evidence. Provider/runtime integration precedes lifecycle validation.
- **DFLY-UFS1-DIRECTORY-QUALIFICATION:** After safe engine admission, qualify UFS1 as directory backing storage with caller/foreign-user controls, payload and namespace operations, normal close/reopen/append, lifecycle failures and persistence, then private packaging and CLI/desktop-helper paths.
  - Complexity: Medium. The native UFS1 backing facility already works. Once engine/broker work lands, the remaining effort is a bounded real-product matrix and packaging/frontend integration, with failures assessed against pinned upstream controls.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/cases/final-8ca1a4e/cell-luks1-ufs1-receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/cases/final-8ca1a4e/cell-veracrypt-ufs1-receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/device/final-8ca1a4e/cell-luks1-ufs1-receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/device/final-8ca1a4e/cell-veracrypt-ufs1-receipt.json`

#### hammer2 — Completion 3/5; fixed support 5/5

Native HAMMER2 disk-encryption work remains complete. Substantial retained directory-engine port, privilege/close integration and product qualification remain; the durable C ABI control does not finish those routes.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/dragonflybsd/hammer2.md` (commit `c30c680b524fefdfcf658c91d46fc8c2d5077832`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/dragonflybsd/hammer2/assessment.json`.

- **DF-GOCRYPTFS-PORT:** Review and compile the retained 27-file gocryptfs/Go-FUSE userspace draft, then implement and qualify the native broker, INIT readiness and checked normal-close transport without changing the kernel.
  - Complexity: High. The draft is uncompiled and deliberately rejects mounting. Native ABI marshaling, no-follow operations, unsupported optional operations, readiness and process/FD lifetime must agree before real transport can be admitted.
- **DF-CRYFS-CALLER:** Complete the safe CryFS caller/confinement and native mount broker design, preserving locked key material and caller-owned ciphertext/state; prove checked process/mount identity and normal close.
  - Complexity: High. The engine builds and root-only payload control passes, but UID 1300 fails mlock; native FUSE mounting also needs authorization. Resolving these while retaining confinement and locked secrets requires ordinary userspace privilege/lifecycle engineering.
- **DF-CRYPTOMATOR-PROVIDER:** Supply and qualify a native DragonFly JVM/FUSE provider and suitable JDK runtime, with real callback, ownership, readiness and close behavior.
  - Complexity: High. No DragonFly provider or target runtime is admitted. Native FUSE structures/callbacks, JVM foreign access and teardown need platform integration; FreeBSD adapters cannot establish DragonFly correctness.
- **DF-DIRECTORY-PRODUCT:** Integrate the completed directory routes into shared core capabilities, private builders/staging and CLI/helper/desktop workflows; qualify HAMMER2 backing storage with caller payload/privacy, persistence, normal close and relevant failure cases.
  - Complexity: Medium. Existing shared lifecycle and HAMMER2 disk receipts are reusable, but each retained directory backend still needs explicit capability/package/frontend admission and a native product qualification batch after its transport is safe.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/dragonflybsd/hammer2/ssh-inventory.stdout`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/hammer2/ssh-root.stdout`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/hammer2/ssh-receipts.json`
- `crates/lurker-core/src/folder.rs`

#### ntfs — Completion 3/5; fixed support 5/5

Native LUKS1/VeraCrypt NTFS container/device routes retain their completed qualification. The uncompiled 27-file Go-FUSE/gocryptfs port, CryFS confinement/privilege broker and Cryptomator provider/admission remain substantial engineering, followed by NTFS directory-backing qualification.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/dragonflybsd/ntfs.md` (commit `3d6ed334d21af2bbd13c23fc2b33772d949f1246`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/assessment.json`.

- **NTFS-GOCRYPTFS-PORT:** Finish the retained ordinary userspace Go-FUSE/gocryptfs DragonFly port, native ABI/semantics review, trusted FUSE broker and checked readiness/close integration. The 27 draft files are uncompiled and unapplied on DragonFly.
  - Complexity: High. Native dirent/stat/wire layouts differ; the draft transport deliberately refuses mount/unmount. Real broker, readiness and close implementation remains beyond C ABI proof.
- **NTFS-CRYFS-BROKER:** Integrate safe caller I/O and confinement with native mlock/FUSE privilege requirements, precise process/mount identities and checked close. The completed root-only HAMMER2 control is not a login-user product route.
  - Complexity: High. UID 1300 mlock and native inherited-FD mount both fail EPERM. A confined privilege boundary and completion authority must preserve caller ownership.
- **NTFS-CRYPTOMATOR-PROVIDER:** Resolve retained DragonFly native FUSE/JVM provider integration and admission; current provider selection, runtime build and package gates exclude DragonFly.
  - Complexity: High. Native FUSE/JVM ABI and lifecycle integration remain beyond packaging an existing qualified binary; no DragonFly provider is selected by the launcher or builder.
- **NTFS-DIRECTORY-QUALIFICATION:** After admission, qualify retained directory engines using NTFS backing through packaged CLI/helper paths, including caller I/O, close/reopen, payload persistence and applicable lifecycle cases.
  - Complexity: Medium. The backing NTFS driver and disk routes are already qualified. Directory-engine workflows need native runtime evidence after their shared engineering gates pass.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/local-review.json`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/ssh-observation.json`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/ssh-root-observation.json`
- `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/ssh-final-observation.json`

#### exfat — Completion 3/5; fixed support 5/5

Native exFAT LUKS1/VeraCrypt disk work is complete. Retained directory-engine work still requires an uncompiled userspace port, the first safe caller mount/broker/close integration and actual backing-filesystem/product qualification. This is substantial engineering, not only documentation or a small verification batch.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/dragonflybsd/exfat.md` (commit `d71c196c33bf0608562245e23efbe9c80589876a`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/dragonflybsd/exfat/assessment.json`.

- **GOC-PORT:** Review and finish the retained 27-file gocryptfs/Go-FUSE userspace draft, then perform the bounded native formatting/build and pure ABI checks; no live transport is currently admitted.
  - Complexity: Substantial. The native C layouts are measured, but Go file selection, unsafe marshalling, directory-entry bounds, native syscall adapters and optional operation semantics remain uncompiled.
- **DIR-BROKER-CLOSE:** Implement and qualify the trusted native FUSE broker, caller/target/source identity checks, protocol readiness and managed normal/busy/signal/failure close with an unprivileged engine.
  - Complexity: Complex. Upstream adopted-FD WaitMount omits readiness probing and its SIGTERM path exits after Unmount refuses that FD form; a precise privileged broker/unprivileged-engine lifecycle and failure retention are required.
- **DIR-EXFAT-QUALIFY:** After a safe directory route exists, qualify it over the existing exFAT backing route with caller/foreign-user I/O, payload/reopen/append, no-clobber/durability, package and desktop/helper checks.
  - Complexity: Substantial. Real mounted directory-engine acceptance and delivered frontend/package behavior cannot be inferred from disk-encryption receipts or C ABI controls; the same shared integration must be exercised on exFAT.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/cases/final-8ca1a4e-state.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/device/final-8ca1a4e-state.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/validation/ordinary-reboot-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/build/gocryptfs-native-build.log`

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
  your worktree: `python scripts/remote-test.py start --hosts dragonflybsd --suite workspace`.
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
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/dragonflybsd/`
with clear preflight/build/cases/validation/logs/checkpoints/manifests and unique
run IDs. Use remote isolated source/staging and durable cache/build storage whose
location/capacity was measured. Large logs, binaries, PDFs and failed fixtures
stay uncommitted. Track concise human results in your worktree at
`DIRECTIVES/PLAN/HOST_FINISH_20261128/results/dragonflybsd.md`, linking decisive raw receipts.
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
