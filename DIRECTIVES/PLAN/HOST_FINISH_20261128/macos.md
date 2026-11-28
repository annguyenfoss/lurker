# Goal: finish the remaining Lurker work on macOS

## 1. Context and goal

You are an independent Codex instance assigned only to **macOS**, inventory
key **macos**. The user will give you this file and ask you to carry it out. Start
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
| ext4 | 4/5 | 4/5 | Finish the retained tasks below |
| btrfs | 2/5 | 2/5 | Finish the retained tasks below |
| xfs | 2/5 | 2/5 | Finish the retained tasks below |
| apfs | 4/5 | 4/5 | Finish the retained tasks below |
| ufs1 | FINISHED | 0/5 | Preserve closed scope |
| ufs2 | FINISHED | 4/5 | Preserve closed scope |
| hammer2 | FINISHED | 0/5 | Preserve closed scope |
| ntfs | FINISHED | 4/5 | Preserve closed scope |
| exfat | 4/5 | 4/5 | Finish the retained tasks below |
| zfs | FINISHED | 4/5 | Preserve closed scope |

## 2. Prerequisites, tools and host access

- Canonical repository and historical evidence: `/home/adjutant/workspace/engineering/adjutant/lurker`.
- Your SSH target: `adjutant@buran`; expected Darwin/arm64.
  Resolve the actual inventory in scripts/remote-test/hosts.json. Use existing SSH
  configuration/agent/authorized keys. Buran permits scoped passwordless sudo;
  VM sudo credentials were supplied separately by the user, not in this tracked
  plan. Discover existing authorized root-key/sudo -n access before asking for
  credentials. If access actually fails for missing credentials, request secure
  user input in THIS instance; never put secrets in argv, commits or logs.
- Your dedicated local editing worktree:
  `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-macos`;
  branch `host-finish-20261128-macos`. Inspect canonical HEAD/status/index first.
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
Only write `macos.json`; read peer files. Include session identity, host/worktree,
branch/full SHAs, current tags, actual jobs/run IDs, locks/retained fixtures,
absolute evidence paths, dependency requests, next action and terminal state.
Write via temporary sibling plus atomic rename; no passwords. Claim your host
with atomic mkdir `claims/macos` there, recording owner identity. An existing claim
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

### Execution sequence: finish three bounded findings and two native routes

Buran is the shared physical Mac, last observed macOS27.2.1/26B131 Darwin27.2
arm64 with installed025f558. NEVER reboot/shut down it or change boot/security
policy casually. Prefer unprivileged work; scoped passwordless sudo is available.
Use small private app/DMG copies and disposable file fixtures; USB is bandwidth
limited and no new USB mutation is implied by the current remaining findings.
NTFS/UFS2/ZFS newly FINISHED assessments and UFS1/HAMMER2 closed limitations stay
closed. Do not repeat their proof6 representative tail or every-engine matrix.

#### A. Three bounded remaining findings, one evidence/diagnostic batch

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

#### B. Shared Btrfs/XFS guardian/service/core integration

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

#### C. One frozen native package and final qualification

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


### Retained work packages

#### ext4 — Completion 4/5; fixed support 4/5

Existing encrypted-image, directory-payload and helper/package qualification is retained. The newer inner-ext4 namespace/deleted-absence sample passed, but actual gocryptfs-on-ext4 empty-directory ENOTEMPTY needs a bounded technical disposition and targeted verification; this is not documentation-only or a full implementation project.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/ext4.md` (commit `c84cb2b1cd093ec3f170fdcf9b5505bf50a5142f`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/macos/ext4/assessment.json`.

- **EXT4-GOCRYPTFS-RMDIR:** Attribute plaintext empty-directory ENOTEMPTY with an equivalent pinned upstream/native-driver control, resolve any eligible application integration fault or document the demonstrated configuration/workload limitation, then verify the supported namespace/normal-close/reopen/deleted-absence boundary without blanket AppleDouble deletion.
  - Complexity: Medium. Small reproducible operation and retained fixture bound the work, but gocryptfs, Darwin transport and macFUSE ext4 backing require comparison before causal attribution; sidecar correlation is insufficient.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/lurker-fs-cli-2b7gg4pu/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/lurker-fs-cli-zek9be0x/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/renewed-directory-ext4-hhpc7p9h/receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/renewed-apple-helper-ext4-8z459cch/receipt.json`

#### btrfs — Completion 2/5; fixed support 2/5

Major engineering remains before a first safe native encrypted product route: the formatter/older driver prove component functionality, while current released-library/guardian evidence stops at compilation and refusal. Supervisor, provider and core implementation plus native package qualification remain, rather than documentation-only closeout.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/btrfs.md` (commit `fbb104e8f7b87b89fc83b23f52167c47fb0cdf91`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/macos/btrfs/assessment.json`.

- **BTRFS-GUARDIAN:** Complete public supervisor/caller and final RETIRE acknowledgement/exit policy; qualify valid worker BIND, released-library initialization, native mounted identity, checked drain, sticky errors and custody using existing interfaces.
  - Complexity: High. Live peer/process identity, actual owned worker wait, filesystem drain, backing custody and replayable RPC must agree. Real valid startup against the released library and final service exit remain unqualified.
- **BTRFS-PRODUCT:** Integrate native Create/open/close into core sessions with actual VeraCrypt decrypted-file provider controls, fresh-root ownership and trusted host tools; reconcile reachable ineligible VM/SSHFS path. Mapped-provider admission separately requires geometry, identity and flush proof.
  - Complexity: High. Core still uses VM transport; the new guardian owns exact regular-file descriptors. Crypto provider, formatter, initialization and durable session integration need product code, with mapped devices a separate boundary.
- **BTRFS-QUALIFICATION:** Qualify the resulting exact CLI and desktop/helper package through native encrypted payload, normal-close/reopen/append, permission/refusal/recovery and applicable backing/source-kind scopes; document retained limits using extra reopen, never a Buran reboot.
  - Complexity: High. Host-tool success must become an encrypted product/frontend/package result. Old installed v13, private checked-halt v14 and current released-library guardian have distinct identities and evidence scopes.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/macos/build/guardian-driver-integration-1/retained/guardian-driver-integration-2/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/build/release-lkl-2cdd-1/retained/release-lkl-2cdd-4/source-provenance.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/guardian-service-1/retained/guardian-service-1/attempt-3/control.log`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/native-lkl-installed-v13/btrfs/retained/native-btrfs-create-1/cold-validation-v3.json`

#### xfs — Completion 2/5; fixed support 2/5

Major implementation remains before the first safe encrypted product route. Native formatter/RW controls and dummy guardian controls are substantial completed prerequisites, but current XFS dispatch refuses operations; the released-library real-worker candidate has only compile/refusal evidence and no valid BIND, initialization or storage execution.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/xfs.md` (commit `2d9dfc3e0a504ae8b172f23ae04d5e86e232f099`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/macos/xfs/assessment.json`.

- **MAC-XFS-SERVICE:** Finish the standalone public guardian entry and checked RETIRE/final service exit acknowledgement. The finalization proposal is source-only; preserve live correlated storage authority and failure custody.
  - Complexity: High. A real long-lived service must complete metadata retirement without claiming worker/provider success from files or disappearance; terminal acknowledgement is still only a design proposal.
- **MAC-XFS-NATIVE-PILOT:** Exercise valid BIND, actual native identities, released-library initialization and mounted RW/drain/fault controls on the exact guardian candidate. Carry old library/driver controls under their original identities.
  - Complexity: High. The selected released library has never initialized in these receipts; real worker/FUSE identity and failure-retention composition must first be demonstrated.
- **MAC-XFS-CORE-CREATE:** Integrate core/session/capability fencing and owned-session close, narrowly initialize new filesystem ownership, and qualify actual encrypted VeraCrypt views plus any retained Apple/mapped-provider route with checked geometry, flush and identity.
  - Complexity: High. Changes cross core dispatch, persisted source/process/status identity, crypto-provider teardown, fresh-root ownership and legacy-helper fences. Regular-file prototype assumptions do not cover mapped providers.
- **MAC-XFS-INSTALLED:** Qualify administrator-controlled external prerequisites and one frozen installed CLI/helper/desktop package through create, RW payload, normal closes/reopens and scoped lifecycle/failure controls; retain Buran reboot as unexercised.
  - Complexity: Moderate. A bounded native installation/frontend acceptance batch is defined once integration is stable, but it is actual technical qualification rather than report consolidation.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `crates/lurker-core/src/macos/filesystems.rs`
- `native/macos/lkl-guardian-launch.h`
- `native/macos/lkl-guardian-worker.h`
- `native/macos/lklfuse-darwin.patch`

#### apfs — Completion 4/5; fixed support 4/5

Mounted deletion/normal reopen is complete; a bounded plaintext mount-policy isolation investigation and affected regression remain, so this is minor technical work rather than documentation-only.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/apfs.md` (commit `607a45f9ffae808c6cda16fd4a7e7eb032545e4d`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/macos/apfs/assessment.json`.

- **APFS-MOUNT-PRIVACY:** Resolve observed noowners foreign read/write against ordinary native mounting policy, apply any required userspace correction and run the smallest affected denial/close/reopen check; distinguish integration choice from settled limitation.
  - Complexity: Low. Existing create/write/persistence routes pass; established native policy evaluation and focused regression remain. No kernel work, full matrix repeat or new USB mutation is inferred.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/proof6-closeout-1/collected/proof6-closeout-2/run-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/proof6-closeout-1/collected/proof6-closeout-3/run-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/proof6-closeout-1/collected/proof6-closeout-5/run-result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/validation/proof6-closeout-1/collected/proof6-closeout-6/run-result.json`

#### exfat — Completion 4/5; fixed support 4/5

One bounded CryFS directory-preparation EIO still needs technical attribution and disposition, followed by the affected namespace/persistence closeout. Existing complete lifecycle cells remain closed; no new filesystem integration is required.

Assessment to inspect: `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/exfat.md` (commit `dfa6e6ecfb258ff62257faa8593060963e418bc8`).
Private detailed assessment: `target/goal-validation/pair-progress-20261128/macos/exfat/assessment.json`.

- **CRYFS-EXFAT-EIO:** Attribute the first CryFS plaintext mkdir/chmod-boundary EIO using an equivalent unmodified-upstream control on the recorded native backing/transport; exact failing syscall is unknown. Correct ordinary integration if implicated or document a demonstrated bounded limitation, then close the affected namespace/normal-close/reopen check.
  - Complexity: Moderate. The scope is small with retained fixtures, but plaintext CryFS via FUSE-T/FSKit and ciphertext exFAT via macFUSE are separate layers. The serialized error and successful cleanup do not establish cause; no equivalent upstream control was located.

Decisive evidence entry points (canonical-root paths; full index in assessment):

- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/lurker-fs-cli-wa2nd1zz/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/lurker-fs-cli-pkrcrau2/result.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/renewed-directory-exfat-cof3jtqw/receipt.json`
- `target/goal-validation/native-fresh-20261127/hosts/macos/cases/renewed-directory-exfat-knjkmbc_/receipt.json`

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
  your worktree: `python scripts/remote-test.py start --hosts macos --suite workspace`.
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
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/macos/`
with clear preflight/build/cases/validation/logs/checkpoints/manifests and unique
run IDs. Use remote isolated source/staging and durable cache/build storage whose
location/capacity was measured. Large logs, binaries, PDFs and failed fixtures
stay uncommitted. Track concise human results in your worktree at
`DIRECTIVES/PLAN/HOST_FINISH_20261128/results/macos.md`, linking decisive raw receipts.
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
