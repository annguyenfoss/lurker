# NetBSD close failures: investigation and conditional repair plan

Date: 2026-11-28. Planning baseline:
`7cc2077154eb7bd8a83f2dc77c42c6d3944698b4`, branch
`host-finish-20261128-netbsd`.

The user requested deep investigation, tests, assessment and possible fixes for
the two close failures. A fix is desirable, not promised. This document delivers
the plan; its experiments and proposed repairs have **not** been executed.
Existing run 03 evidence remains frozen. Its completed namespace sequences and
successful cleanup do not establish that these failures were repaired.

| Follow-up task | Current status | Required output |
| --- | --- | --- |
| NETBSD-NTFS-CLOSE | Planned; first-close EBUSY remains unfixed | Reduced reproducer, causal assessment, eligible repair or explicit unresolved/upstream disposition, native and installed validation |
| NETBSD-CRYFS-EXIT-IDENTITY | Planned; incomplete-identity refusal remains unfixed | Identify failing process and native state transition; assess and test a safe userspace repair if supported by evidence |

## 1. Evidence and unanswered questions

Evidence root `E`:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/netbsd/20261128-netbsd-finish-03`.
The historical summary is `results/netbsd.md` in this directory. Preserve its
raw failures and manifests; put follow-up evidence in a new unique run directory.

| Issue | Demonstrated | Not demonstrated |
| --- | --- | --- |
| NTFS outer unmount | Installed CLI and direct native NTFS-3G/CryFS workloads both reach `unmount(path, 0)` returning errno 16. A subsequent ordinary close succeeds. A late native snapshot changes from 42 vnodes to root-only USE=1 across the failed attempt. | Which kernel/provider operation returns EBUSY; whether delay alone prevents it; which reference holder or ordering causes it; an upstream fix; reliable first-close behavior |
| UFS1/CryFS close | UID1300 CLI unmount returned `Incomplete NetBSD process birth identity; preserve its session.` The mount was subsequently confirmed absent; a normal CLI retry succeeded, followed by successful reopen/absence/hash checks. | Whether the failing query concerned CryFS or its supervisor; exact sysctl fields at failure; frequency; whether UFS1 matters; whether a retry inside the existing close deadline safely resolves it |

Decisive existing files:

- `E/cases/namespace/result.json`, its `first_attempt` link, and
  `E/cases/namespace-user/cli-1795878777125681486.log`.
- `E/cases/ntfs/{cli,native,native-vnodes}.json` and
  `E/validation/ntfs-close-assessment.json`.
- `E/logs/{ntfs-cli-trace,ntfs-native-trace,vflush-cause-source,puffs-root-references}.json`.
- `E/manifests/{source,official-source,evidence-files}.json`.

### Initial source assessment

The following are investigation leads, not newly reproduced causes.

1. In `crates/lurker-core/src/folder/netbsd_process.rs`, `snapshot()` checks
   `p_stat` for LSZOMB, then rejects invalid/missing birth fields. Its three-query
   loop retries EINTR, not incomplete identity. The native test already accepts
   temporary query errors while waiting for a child to become a zombie.
2. In `folder.rs`, the backend and supervisor exit loops call `alive(...)?`.
   A query error therefore exits the close operation immediately, rather than
   consuming its existing 15-second wait. Initial identity acquisition already
   has a bounded retry for an owned, unreaped child. Acquisition and close-time
   observation have different ownership conditions; do not copy that logic
   indiscriminately.
3. NetBSD's `fill_kproc2()` exposes `p_realstat` separately from `p_stat`, which
   can reflect the primary LWP. Birth fields depend on the kernel's zombie/dead
   classification. Capture both states and the validity fields before deciding
   how the application should classify this transition. Do not infer death
   merely from `p_uvalid == 0`.
4. `folder_supervisor.rs` already owns the backend child, waits for its actual
   exit, joins output readers, and publishes `backend-result.json`. A later CLI
   invocation does not own that child. `waitpid()` in the CLI is not a substitute
   for the supervisor's wait. A result file alone must not authorize closing a
   live or replaced resource.
5. `bsd.rs` executes ordinary `/sbin/umount` before clearing mounted state or
   detaching CGD/vnd. Native failure currently preserves the encrypted mapping.
   Preserve that ordering in any proposed NTFS handling.
6. The reviewed NetBSD source calls `vflush()` before asking the PUFFS provider
   to unmount. `vflush()` allows three passes; PUFFS reclaim releases cached
   parent references, and perfuse enables dot-dot caching. This supports a
   reference-reclamation hypothesis. Snapshots around a syscall do not identify
   its internal failing branch. VFS sync or provider refusal remain alternatives.

The installed baseline is source
`8e09ac8779bfd022bff05a8753d351db5611a552`, not branch HEAD. Review exact relevant
files at both revisions; shared folder code differs. The NetBSD process-query
file has no diff between those revisions. Existing installed results qualify
their actual artifact, not an unbuilt current source tree.

## 2. Freeze inputs and prepare one controlled host window

Use only inventory key `netbsd`, SSH `adjutant@netbsd-core-01`, and this dedicated
worktree. No subagents, other-host campaign, workstation engineering tests or
repetition of the completed original ZFS/reboot work. Test-host administration,
disposable storage and rebuild authority are already granted; routine operations
do not need another permission request. This plan itself starts no host job.

Before execution:

- Reconcile runner ownership, PID births/boot identity, pools, mounts, providers,
  hooks, session registries and CGD/vnd maps. Obtain the existing exclusive host
  lock. Treat the run 03 terminal inventory as historical input, not live state.
- Recheck NetBSD/kernel/modules, toolchain, package and actual CLI/helper/desktop/
  CryFS hashes; native NTFS-3G, perfuse/puffs/refuse hashes and patch provenance;
  user-mount policy, putter ownership, `kern.sbmax` and existing prerequisites.
  Preserve mandatory CGD parameters and per-vault CryFS integrity state.
- Keep the installed8e prefix intact. Stage diagnostic and candidate artifacts in
  separate administrator-controlled prefixes. Record their full source/harness
  commits, features, build profiles and hashes. Commit before remote dispatch.
- Measure RAM/swap and each root/tmp/cache/fixture filesystem. Historical free
  space was approximately 1.9 GiB on root and 1.5 GiB on work storage; remeasure.
  Budget extracted sources, link peaks, traces, clones and archives before a
  build. Provision owned storage if needed; do not lower runner safety floors.
  At most two Cargo workers and one storage controller on this host.
- Use small owned UFS1 fixtures and NTFS clones. Preserve originals and all run
  03 receipts. Reset a trial only after normal closure and verified idle maps;
  clone fresh bytes or generate a new vault, with separate documented CryFS
  local-state directories per independent clone. Never disable rollback checks.
- Keep credentials off argv/traces. Trace process/syscall metadata only; do not
  capture credential I/O. Log commands, monotonic times, boot identities, exit
  statuses, native mount identities, hashes and cleanup. Supervisors/providers
  and test controllers have separate exit results.

## 3. Establish reproduction rates without changing behavior

First reuse the known workload on installed8e: same credential privilege,
CGD partition, native options, UID/EUID/GID/EGID1300 and groups [1300]. Run a
separate direct-native control using the same engines and libraries. Preserve
each initial failure even when a subsequent explicit close succeeds.

Start each main reproducer with three independent trials to validate the
harness. Then measure 30 sequential trials for each issue's original workload.
Use bounded, serial low-load and ordinary two-CPU-load batches; do not fill RAM
or storage. Record first-call failure counts, exact syscall attempts, durations,
timeouts, explicit retries, mount/session state and reopened hashes. Thirty clean
trials describe this sample; they are not a proof that a rare race cannot occur.

For NTFS distinguish one user close request, its number of native unmount
attempts, and an additional user retry. For CryFS distinguish native unmount
success, backend exit, supervisor exit, accepted close receipt and session removal.
An outer mapping becoming idle is not evidence that every preceding close was
successful. Run traced and untraced controls to detect observation effects.

## 4. UFS1/CryFS: identify and test the process-state transition

### Measurements and discriminating cases

Add narrowly scoped diagnostic logging in a separate committed diagnostic
candidate, or a native probe. Record query role (backend/supervisor), expected
PID/birth, raw errno/returned length, observed PID, `p_stat`, `p_realstat`,
`p_uvalid`, birth seconds/microseconds, and monotonic ordering relative to native
unmount, backend wait completion and result publication. Do not log secrets.
Confirm header/libc field sizes and offsets against a native C probe on this
host before blaming an exit race; reject truncated/invalid ABI results.

| Case | What it distinguishes |
| --- | --- |
| Small native child exits naturally while its parent samples KERN_PROC2; 100 bounded trials, including unreaped/reaped states | Native state transition versus filesystem behavior; calibrates probe against parent wait status |
| CryFS over UFS1: idle close, then original synced namespace workload | Workload dependence and backend-versus-monitor query failure |
| Same CryFS workload over existing UFS2 route, then NTFS only if necessary | Whether backing UFS1 is causal; avoid expanding to a full filesystem matrix |
| Direct CryFS engine, same UID/libraries/workload, parent records real exit | Backend failure versus Lurker process-observation failure |
| Delayed backend exit and delayed supervisor/result publication in owned test workers | Existing close deadline and correct ordering of exit/receipt acceptance |
| Incomplete identity resolves to same live birth, then exits; persistent incomplete identity | Transient waiting versus unsafe success or indefinite waiting |
| Query permission/error, wrong size/PID, changed birth, replaced source/mount, nonzero exit, missing/malformed/stale receipt | Fail-closed behavior; no signaling/unmounting a replacement and no false clean-close result |

Use deterministic userspace observation sequences for rare timing/error cases;
do not depend on forcing PID wraparound or reproducing every scheduler race.
Keep at least one real native-process integration test and the installed mounted
workflow. Existing kill-based zombie tests are supporting coverage; the failing
product scenario requires natural exit after ordinary unmount.

### Conditional repair paths

Preferred first candidate, **if the measurements support it**: represent the
specific incomplete observation distinctly and let NetBSD's close-time exit wait
re-query within the existing deadline. Do not retry every AppError or match its
human error string. Keep low-level incomplete identity unknown, never absent;
permission/ABI/identity violations must retain their existing refusal. Ensure a
successful later observation cannot authorize acting on a replacement PID.

Success still requires confirmed mount absence, accepted backend exit result,
completion of the original supervisor, and preserved source/session ownership.
Timeout retains the recoverable session. Apply the fix at the narrowest NetBSD
wait boundary, including whichever of backend/monitor waits is implicated.
Measure actual duration before choosing any timing constants; avoid stacking a
new per-query wait on every iteration of a 15-second deadline.

If evidence instead shows incorrect use of LWP/process state or ABI, repair only
the demonstrated interpretation, with native tests of all affected states. An
exiting or SDEAD label alone must not substitute for successful backend closure.
If existing wait/receipt mechanics cannot safely express the transition,
evaluate a small change to the existing supervisor, not a new service/protocol
framework. Session format/capability changes require explicit compatibility tests.

Do not choose kqueue merely because it offers NOTE_EXIT. An official June 2026
NetBSD report describes a registration race for already-exited children. Its
applicability and current fix status must be checked before proposing that route.
The existing parent's `Child::wait()` remains the first reference for true exit.

## 5. NTFS: reduce the native EBUSY and distinguish causes

First reproduce the original three-cycle workload through installed CLI and
direct NTFS-3G/CryFS. Then reduce it serially, changing one factor at a time.
Use three trials per screening cell and expand only discriminating cells to 30.
Balance test order and reset fixtures/state, so warmed caches or advanced CryFS
state are not mistaken for causal effects. Do not run the Cartesian product.

| Test | Contrast / decision |
| --- | --- |
| Native NTFS mount then idle close; NTFS direct file I/O/deletion without CryFS | Is CryFS required at all? |
| CryFS idle cycle; read-only workload within the ordinary writable mount; write/sync; full rename/unlink/rmdir/reopen workload | Which operation first creates the failure? No read-only product mode is added. |
| One versus three CryFS cycles; shallow versus nested directories | Repetition/reference-graph sensitivity |
| Equal file counts/bytes at directory depths 0, 1, 2, 4, 8; reverse traversal/creation order when discriminating | Parent-reference/iteration-order hypothesis versus data-volume effects |
| After verified inner exit, delay 0, 50 ms, 200 ms, 1 s, 5 s **before the first unmount**; compare an immediate first attempt plus second attempt at matched elapsed time | Does time alone help, or does the failed unmount perform needed reclamation? |
| Traced versus untraced workload; all observer FDs/cwd outside the mount | Instrumentation or test worker as the busy consumer |
| Deliberately held outer file FD, cwd and descendant mount on disposable fixtures, separately | True busy controls remain refused; no CGD/vnd detach while mounted |

All successful data trials must preserve pinned payload hashes, synced deletion
and absence after ordinary reopen; append/create a file and reopen to verify the
changed hashes when qualifying a repair. Keep engine/daemon stdout/stderr and
actual exit status distinct from the frontend result. Reconcile all inner
processes, mounts, cwd and FDs before attributing an outer refusal. A header-only
fstat report does not prove there are no kernel references.

Ordinary evidence first: bounded ktrace/kdump metadata, fstat, native mount and
process identities, provider diagnostics and installed-source review. If a
documented userspace diagnostic can show whether the provider received its
unmount request, use it in a separate traced control. Do not infer a particular
`vflush` branch from the syscall's errno alone.

Review official NetBSD stable pullups, NTFS-3G and relevant native-library
history for a matching established fix/configuration. The preliminary web/source
review did not identify a verified matching repair. Pin revision/patch hash,
affected cohort and rollback procedure before any update trial; no blind host
upgrade or unrelated library patch bundle. Compare baseline and one changed
component/coherent cohort with the reduced reproducer.

### Conditional repair paths

| Finding | Eligible next step | Claim allowed after validation |
| --- | --- | --- |
| Product/harness retains a consumer or advances before true inner completion | Fix that demonstrated ownership/order bug; test actual daemon exit and FD release | Product ordering repaired within tested scope |
| Matching established upstream driver/library/kernel repair or documented configuration exists | Test an isolated candidate with exact provenance and matching prerequisites | Native condition repaired for that cohort only |
| Native first attempt is needed for reclamation, no eligible native fix | Evaluate a tightly bounded, identity-checked ordinary retry in the existing NetBSD NTFS close path | Product mitigation; native first-syscall EBUSY remains unfixed |
| Evidence remains ambiguous, or only an invented kernel change could fix it | Preserve reproducer and failure; report unknown cause/upstream dependency and unfulfilled repair goal | Assessed or unresolved, never fixed |

A retry candidate is an experiment, not the assumed solution. It must be scoped
to the proved native route/condition, have a fixed total deadline and attempt
limit, retain the first native error, revalidate source/session/mount/CGD/vnd
identities before another attempt, and detach encryption only after confirmed
successful native unmount. Check replacements and true-busy controls between
attempts. If the native wrapper only exposes exit status/text, evaluate reliable
error classification before retrying; do not treat all exit-1 results as EBUSY.
Persistent busy/error, missing exit confirmation, identity change or I/O failure
must remain a reported failure with resources retained. Do not add force flags,
kill providers, use repair tools, or return success merely because a mount vanished.

## 6. Final diagnostic stage, only if ordinary evidence is insufficient

Complete both issues' ordinary reproductions and independent candidate checks,
then checkpoint before any deep-memory inspection or kernel debugging. Queue
only the operation needing that technique; userspace/syscall tracing stays in
the ordinary stage. Reuse the previous pstat results where sufficient.

For NTFS, repeat read-only `pstat -vn` on the minimized, owned fixture before
first unmount, after EBUSY and before retry, with matched observer/no-observer
controls. Record vnode counts/types/reference counts and how the observations
constrain competing explanations. Do not walk the mounted tree between samples.
Snapshots identify state, not every reference holder or executed kernel branch.

If a particular branch still must be distinguished, first inventory the exact
kernel's existing supported diagnostic facilities and symbols. Specify the
probe, expected outputs, timing effects and recovery procedure before using it;
record unavailable probes as unavailable. No invented kernel hooks, kernel
writes, locally authored kernel fix, cut LKL experiment or new debugger campaign
is implied. If existing eligible facilities cannot establish the cause, retain
that uncertainty explicitly instead of declaring the hypothesis proved.

Any candidate selected after this stage gets its dependent functional and safety
validation afterward; "debugging last" does not permit skipping post-fix tests.

## 7. Candidate validation and acceptance

Commit and freeze compatible eligible userspace changes, build one candidate on
NetBSD, and retain a separate unchanged baseline. Use the existing remote runner
and reviewed recipes. Run `cargo check --workspace`, `cargo test --workspace`
and targeted process/lifecycle tests on NetBSD for changed product Rust. Record
actual pass/fail/ignored/blocked counts. Harness changes need native checks and
real affected workflows. Do not count an ignored native case as executed.

Reproduce with the old artifact, then run the same causal workload on the
candidate. Validate each baseline/candidate on equivalent fresh clones with the
same prerequisites; preserve every failed attempt. For a claimed fix, use at
least 30 installed cycles per repaired reproducer, split between ordinary and
bounded load, plus deterministic tests for the observed race/error sequence.
Record limits if the baseline race cannot be reproduced or a trial is blocked.

Exercise packaged CLI and actual desktop-to-helper close/reopen on UFS1/CryFS
and NTFS/CryFS, with the outer CGD close where affected. Desktop must invoke the
helper, never the CLI. Require retained failure visibility, current active-volume
state, hashes, append/new-file persistence and no premature outer detach. Include
Auto versus explicit selection only where the changed dispatch is involved.
Keep old schema/session compatibility covered if it changes. New configuration
cohorts that require reboot need their own scoped persistence qualification;
unchanged original ZFS qualification is not rerun.

Rerun true busy, slow/nonzero exit, missing/malformed receipt, persistent query
error, replaced source/mount and changed-process-identity cases appropriate to
the selected repair. A synthetic success is not a mounted-storage pass. A
NetBSD-gated change needs NetBSD runtime coverage; shared algorithm changes also
identify affected OS regressions before broader integration. This plan starts
no work on another host and makes no cross-platform release claim.

| Outcome | Required evidence / reporting |
| --- | --- |
| Fixed in tested scope | Old reproducer fails, candidate passes single user close without external retry; required exit/identity/persistence and negative controls pass. A claimed NTFS native fix requires the first native unmount syscall to succeed; internal unmount retry is mitigation. A CryFS identity-wait fix must still prove natural successful exit. |
| Mitigated | User close succeeds through disclosed bounded ordinary internal retry; native first-attempt failure remains; true-busy/unknown conditions still fail safely |
| Assessed, unresolved upstream | Matched reproducer, evidence-supported cause boundary, eligible remedies considered, exact missing upstream capability/fix and safe retained behavior recorded |
| Inconclusive or blocked | Missing observation/test or access/resource dependency named; no completion-by-documentation or inference-as-fix claim |

Track investigation completion, causal confidence, repair/mitigation status and
qualification separately for **each** issue. Do not automatically copy run 03's
all-task-complete label into this follow-up. Do not change settled filesystem
support ratings as a side effect of this investigation.

## 8. Deliverables, cleanup and execution order

Execution order: freeze/preflight -> original-workload baseline rates -> ordinary
UFS1 identity and NTFS reduction tests -> eligible candidate experiments and
validation -> only necessary late diagnostics -> any dependent final validation
-> inventory reconciliation and factual handback. Each experiment has a bounded
timeout/size; inconclusive tests trigger the next discriminating measurement,
not indefinite repetition. Review the ledger after each phase before expanding.

Deliver a two-issue ledger, reduced committed recipes, exact baseline/candidate
and prerequisite manifests, raw timelines/exit statuses, cause-versus-hypothesis
analysis, tested repair diff or explicit unresolved disposition, and final
CLI/helper/desktop results. Preserve observed failures separately from retries.
Write checkpoints with owner, current jobs, fixture identities, next action and
all queued late work. Commit ready atomic changes; no merge, push or release.

Before ending a host window, reconcile owned CGD/vnd units, pools, mounts,
providers, supervisors, controllers, session records, hooks, authorization,
putter policy and locks against preflight. Keep failed fixtures closed when
normal cleanup succeeds; if not, name the exact retained live resources and next
action. Record intentional closed fixture custody and storage use. Do not force
cleanup to manufacture a successful lifecycle result.

## Primary references reviewed for this plan

These URLs support the source/API leads above, not a claim of host reproduction
or an available matching fix. Branch URLs and unversioned manuals are mutable;
pin and hash the exact host/candidate source before testing a change.

- NetBSD process-query fields and population:
  https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/sys/sysctl.h
  https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/kern/kern_proc.c
- NetBSD exit state ordering and owned-child waits:
  https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/kern/kern_exit.c
  https://man.netbsd.org/wait.2
- Native vnode flush, PUFFS unmount/reclaim and perfuse mount flags; previous
  exact hashes are in `E/manifests/official-source.json`:
  https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/kern/vfs_mount.c
  https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/fs/puffs/puffs_vfsops.c
  https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/fs/puffs/puffs_vnops.c
  https://raw.githubusercontent.com/NetBSD/src/netbsd-11/lib/libperfuse/perfuse.c
- Native unmount semantics and supported diagnostic tools:
  https://man.netbsd.org/NetBSD-11.0/unmount.2
  https://man.netbsd.org/ktrace.1
  https://man.netbsd.org/pstat.8
- Kqueue API and the June 23 report of an already-exited-child registration
  race; the report does not prove this host is affected or a repair is available:
  https://man.netbsd.org/kqueue.2
  https://mail-index.netbsd.org/netbsd-bugs/2026/06/23/msg093325.html
