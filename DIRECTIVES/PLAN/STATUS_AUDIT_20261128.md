# Current code and eleven-host status audit — 2026-11-28

Later independent pair reassessment:
[PAIR_PROGRESS_20261128/REPORT.md](PAIR_PROGRESS_20261128/REPORT.md).
That report supersedes this audit's Completion counts and remaining-work list;
the historical observations and finalized support scores below remain recorded.

This report compares the current codebase, retained coordinator/host evidence and
live SSH observations with `LAST_STATUS_BEFORE_GOL_CRASH.md`. Eleven host agents
were assigned, one per build host. All eleven hosts were reached. The coordinator
also independently checked shared code, current worktree changes, libvirt state
and the raw records behind all 720 previously indexed Linux primary lifecycles.

Source observed: `863dee8474f8f4a83d0477886edd83bfdb36c083`, plus the explicitly
uncommitted work described below. Observations were collected on 2026-11-27 UTC,
approximately 18:04–18:16, which is 2026-11-28 in Asia/Saigon. This is an evidence
and source audit, not fresh runtime qualification of current HEAD. No product
tests, builds, host updates, mounts, cleanup, reboots or source fixes were run.

## Corrected result and scoring

**Reporting correction after the user's clarification:** every filesystem support
score in `LAST_STATUS_BEFORE_GOL_CRASH.md` is final and concrete. Those scores
record the carefully researched highest capability attainable for each pair;
they cannot progress or regress. Support 5/5 means all desired features are
attainable. Completion alone tracks implementation, tests and documentation.
A finalized support 4/5 pair can reach FINISHED while staying at support 4/5.

The initial audit incorrectly treated unlocated verification records as grounds
to lower support and reopen finished assessments. Those score changes are
withdrawn. Its factual observations and evidence-search limitations are retained,
but they do not establish a capability regression or invalidate prior closeout.
No demonstrated functional regression was established in the previously
FINISHED pairs. The original agent assessment files preserve their initial audit
opinions; this corrected coordinator report supersedes their scoring conclusions.

The corrected comparison covers all 110 OS/filesystem pairs:

- **62 are FINISHED:** the 54 previously finished pairs remain closed, and Fedora's
  eight documentation-only pairs completed closeout in `4a74501`.
- **48 remain unfinished:** 29 at Completion 4/5, 17 at 3/5 and two at 2/5.
- **Filesystem support: unchanged for all 110 pairs.** No support score progressed
  or regressed. The support column below is copied from the last snapshot.
- **Completion: eight progressed, 102 unchanged, none regressed.** Technical
  milestones within an unchanged Completion score remain described separately.

Completion and filesystem support use separate columns. Every numeric score is
out of 5; FINISHED applies only to work completion. Pairs are grouped only where
their current scores match.

| OS | Filesystems | Completion | Filesystem support |
| --- | --- | --- | --- |
| Arch Linux | ext4, Btrfs, XFS, APFS, UFS1, UFS2, HAMMER2, exFAT, ZFS | FINISHED | 5/5 |
| Arch Linux | NTFS | 4/5 | 4/5 |
| Debian | ext4, Btrfs, XFS, APFS, UFS1, exFAT, ZFS | FINISHED | 5/5 |
| Debian | UFS2 | 3/5 | 3/5 |
| Debian | HAMMER2 | 4/5 | 5/5 |
| Debian | NTFS | 4/5 | 4/5 |
| Ubuntu | ext4, Btrfs, XFS, APFS, UFS1, HAMMER2, exFAT, ZFS | FINISHED | 5/5 |
| Ubuntu | UFS2 | 3/5 | 3/5 |
| Ubuntu | NTFS | 4/5 | 4/5 |
| Fedora | ext4, Btrfs, XFS, APFS, UFS1, HAMMER2, exFAT, ZFS | FINISHED | 5/5 |
| Fedora | UFS2 | 3/5 | 3/5 |
| Fedora | NTFS | 4/5 | 4/5 |
| openSUSE | ext4, Btrfs, XFS, APFS, UFS1, UFS2, HAMMER2, NTFS, exFAT, ZFS | 4/5 | 4/5 |
| Gentoo | ext4, Btrfs, XFS, APFS, UFS1, UFS2, HAMMER2, exFAT, ZFS | FINISHED | 5/5 |
| Gentoo | NTFS | 4/5 | 4/5 |
| FreeBSD | ext4, UFS1, UFS2, HAMMER2, NTFS, exFAT, ZFS | 3/5 | 4/5 |
| FreeBSD | Btrfs, XFS | 3/5 | 2/5 |
| FreeBSD | APFS | FINISHED | 1/5 |
| OpenBSD | ext4, XFS, APFS | FINISHED | 1/5 |
| OpenBSD | Btrfs, HAMMER2, ZFS | FINISHED | 0/5 |
| OpenBSD | UFS1, UFS2, NTFS | FINISHED | 5/5 |
| OpenBSD | exFAT | FINISHED | 4/5 |
| NetBSD | ext4, UFS1, UFS2, HAMMER2, NTFS, exFAT | 4/5 | 4/5 |
| NetBSD | Btrfs, XFS, APFS | FINISHED | 0/5 |
| NetBSD | ZFS | 4/5 | 3/5 |
| DragonFly BSD | ext4, UFS1, HAMMER2, NTFS, exFAT | 3/5 | 5/5 |
| DragonFly BSD | Btrfs, UFS2, ZFS | FINISHED | 0/5 |
| DragonFly BSD | XFS, APFS | FINISHED | 1/5 |
| macOS | ext4, APFS, UFS2, NTFS, exFAT, ZFS | 4/5 | 4/5 |
| macOS | Btrfs, XFS | 2/5 | 2/5 |
| macOS | UFS1, HAMMER2 | FINISHED | 0/5 |

## Evidence standard and independent checks

The audit did not accept reports, indexes, agent conclusions, compiler success or
matching hashes as functional proof by themselves. Agents inspected actual local
and remote receipt bodies, executed harness sources, raw operation/failure logs,
artifact identities, relevant process handles and current storage state. Missing
evidence remains missing; a bounded unsuccessful search does not prove no receipt
could exist elsewhere. Exact search/retention limits are in each host report.

The coordinator independently re-read **720 selected primary Linux lifecycles
across 122 JSON files**. All 720 match their recorded source/artifact provenance
and file hashes, seven successful create/open/normal-close operations, pinned
four-file starting payload, five-file append/reopen hashes, unchanged PDFs,
changed text and recorded absent final mounts. Ancestor batch metadata was used
explicitly where source or helper identity was recorded at batch level. The
initial parser's schema mismatches were preserved separately; they were verifier
adaptation issues, not product failures. This check does not invent privacy,
namespace, reboot or current-HEAD coverage absent from those records.

Actual namespace supplements separately establish rename/unlink/rmdir for the
scopes they executed. `scripts/test-mounted-payload.py` alone never performs
those actions. In `scripts/test-backends.py`, the check named
`rename-directory-fsync` merely fsyncs a directory; it does not rename one.
Deleting a closed outer image on the host is not mounted plaintext deletion.
An owner/mode/ACL readback or preserved protected sentinel is not an executed
unrelated-user denial test. A private parent directory can deny access before
the tested filesystem's own permissions are reached.

The full private audit is `target/goal-validation/status-audit-20261128/`:

- `coordinator-primary-check.json` and its script: independently recomputed 720-row
  Linux receipt checks, with original references and exact checked predicates.
- `reconciled-matrix.json`: all 110 unique pairs, both baseline/current scores,
  remaining-work references and hashes of the eleven host assessment files.
- `coordinator-source-audit.md`: shared dispatch, admission, lifecycle, test-harness
  and source-versus-evidence findings.
- `hosts/HOST/report.md`, `assessment.json` and bounded remote observation/log
  records: detailed per-host evidence and limitations. Host keys match the matrix.
- `baseline.json`, `recent-commits.txt`, `worktree-status.txt`,
  `worktree-diff-stat.txt` and `libvirt-domains.txt`: audit starting identities.

Raw evidence remains excluded from Git. Historical evidence and user source
changes were preserved.

Selected direct primary references, relative to the old round's `hosts/` root:

- Arch UFS1 denial: `archlinux/build/ufs1-config-20261127/receipts/permissions.json`.
- Ubuntu UFS1 denial: `ubuntu/build/ufs1-config-20261127/final-receipts/final-audit.json`,
  specifically its `native_permission_proof`, not a permissions-metadata inference.
- openSUSE candidate: `opensuse/build/ntfs-root-candidate-1/first4-result.json`;
  final component/namespace pointers are in that host's new audit report.
- macOS successes/failures/foreign calls:
  `macos/validation/proof6-closeout-1/collected/proof6-closeout-{2,3,5,6}/run-result.json`.
- NetBSD alias stop:
  `netbsd/build/zfs-cgd-shutdown-config-proof/phaseA-first-collected/phase-A.json`.
- OpenBSD old closeout contradiction:
  `openbsd/validation/final-balanced-ten-filesystem-closeout.json`.

These are located under `target/goal-validation/native-fresh-20261127/hosts/`.
The new audit's remote observation files separately establish current host state;
the old receipt timestamps are not presented as new executions.

New observations must be interpreted against the finalized route capabilities
and the retained task scope. A settled filesystem/driver limitation is an accepted
endpoint, not a new feature to implement to reach 5/5. Actual errors below the
expected route capability remain implementation findings; they do not change the
support score. Recording an observation does not automatically add a repair task.

## Most important changes and contradictions

### Linux privacy evidence and the NTFS correction

Arch, Debian, Ubuntu, Fedora and Gentoo have extensive positive payload and
namespace evidence. This audit did not locate executed unrelated-user denial
records for several pairs. Owner 0700 metadata and caller I/O are not the same
observation; record that verification limit without changing finalized support
or reopening their prior FINISHED assessments. Arch and Ubuntu UFS1 have direct
UID 65534 denial observations using searchable ancestors and the mounted
filesystem's own private root. Other prior conclusions are carried forward under
their original scope rather than falsely claimed independently reverified here.

Arch Btrfs has a standalone older host-driver FUSE denial control, but it does
not identify a current encrypted-product chain. It is retained as useful partial
evidence, not silently promoted to complete current-route privacy qualification.

Commit `4cdd3e6` adds Linux NTFS initialization only after new formatting and
verifies UID/GID, mode 0700 and synchronization. Ordinary open preserves existing
metadata. The corrected openSUSE candidate passed four product cases, the six
applicable component scopes and four eleven-action namespace scopes. Its first
product gate records 48 foreign-access denials. Commit `863dee8` closes that
bounded qualification, not all Linux deployment or all openSUSE filesystem work.

All six Linux hosts still have the older installed e927 cohort; openSUSE's tested
correction is in a separate root-owned prefix. The other five hosts have no
completed correction qualification. Gentoo's actual older native feature record
shows an NTFS root owned 1300:1300 but mode 0777. No foreign-user operation was
executed in that Gentoo metadata check. The remaining work is correction release/
installation, affected native verification and held namespace scopes. It is not
a reason to alter existing filesystem permissions during ordinary open.

### Linux UFS2 remains unresolved

Debian, Fedora and Ubuntu retain real ordinary unlink EIO failures followed by
loss of the userspace FUSE-UFS daemon. The daemon's actual failing assertion or
exit/backtrace was not captured. The source-only block/fragment arithmetic
hypothesis in `FEDORA_UFS2_DIAGNOSIS.md` is not a confirmed diagnosis or a fix.
Current provider hashes still match the failing recorded cohort.

Arch and Gentoo have actual passing namespace sequences on their recorded UFS2
layouts. Their results do not resolve the failing distributions. openSUSE has
older passing basic lifecycles but has not run the held supplemental deletion
case; it must not be labeled newly broken or independently cleared. FreeBSD's
native UFS2 implementation is a separate route from this Linux FUSE driver.

### macOS now has observed defects and permission behavior

Newer proof6 records materially improve namespace evidence. Six inner samples
passed actual rename/unlink/rmdir, normal close/reopen, deleted-name absence and
canary hashes. Cryptomator on NTFS also passed its backing/plaintext namespace
sequence. One aggregate attempt failed later on a harness result-size limit;
the individual completed results remain scoped successes.

Two later product attempts failed:

- **gocryptfs on ext4:** empty plaintext directory removal returned ENOTEMPTY66.
  Inspection found a native AppleDouble `._gocryptfs.diriv` companion beside the
  IV in ciphertext. This correlation is not established upstream attribution.
- **CryFS on exFAT:** the first plaintext directory preparation returned EIO5
  at explicit chmod following mkdir. No payload files had yet been created.
  A matched unmodified-upstream control is still absent.

Normal closes and old-ciphertext preservation are recorded for both failures;
cleanup does not make the failed operations pass.

Under deliberately searchable test ancestry, actual foreign-user calls read
mode 0600 files and created entries inside mode 0700 directories on the tested
APFS/exFAT/ext4/TT-NTFS inner `noowners` mounts and Cryptomator plaintext mount.
Host DAC positive/negative controls passed. ZFS selectively denied access; UFS2
and some macFUSE backings denied at mount admission. These are different layers.
The private ancestor used by the harness is not a demonstrated product guarantee.

Current `macos.rs` attaches without an explicit `-owners` policy; Buran's native
hdiutil manual offers `-owners on|off`. APFS behavior therefore needs mounting-
policy assessment before being called an unavoidable OS limitation. No owners-
enabled correction has been tested. ZFS's selected inner route now has stronger
full namespace/permission proof, but broader directory-plaintext closeout remains
separate. The six existing pairs retain Completion 4/5 and Filesystem support 4/5
with these explicit scopes.

There is also an architecture mismatch: current Btrfs create/detection dispatch
still reaches `macos/vm_filesystem.rs`, whose availability check tests anylinuxfs,
SSHFS, rootfs and macFUSE prerequisites without a native-only eligibility fence.
Buran retains those prerequisite paths. This proves conditional source reachability,
not a new successful execution. The route remains ineligible. XFS is explicitly
refused. The new native Btrfs/XFS guardian candidate is still unadmitted;
describing its guard must not imply the legacy VM path is globally disabled.

### FreeBSD: RAM maintenance complete, real pilot absent

The guest now has 8 GiB RAM; its observed free+inactive memory exceeds the old pilot
floor. The old memoryblocked checkpoint is stale. Root/tmp had only about 40 MB
above the separate 2 GiB free-space floor, so that capacity must be checked again
before later execution.

The prepared Cryptomator image and compiled test binary exist. The real-pilot
evidence directory is absent and no actual mounted Cryptomator pilot ran.
`folder.rs`/`model.rs` still exclude FreeBSD Cryptomator from ordinary support.
The new FreeBSD guardian service composition remains uncommitted source with
no native compile/run result. Btrfs/XFS formatters and writable driver controls
do not establish encrypted product admission; current core gates remain.

One deliberately configured gocryptfs-on-VeraCrypt/ZFS ordinary reboot passed.
That does not replace the original broader 33-fixture shutdown failure. The opt-in
shutdown service is not currently activated. This review did not independently
locate explicit mounted namespace coverage across all seven usable filesystems;
that review limit does not change their finalized support or add a new task.

### NetBSD: a retained CGD/ZFS fixture, not a running job

The first fresh encrypted CGD/ZFS fixture was created and mounted successfully.
Before payload, deletion, export, hook or reboot, the verification worker rejected
the product's legitimate root-owned private import symlink because it expected
a literal device name. This is a guard compatibility stop, not a demonstrated
ZFS data-path regression.

The owned pool is still mounted ONLINE over cgd0/vnd0, with zero reported
read/write/checksum errors at observation. Its original controller PID is absent.
The corrected same-fixture worker/controller were source-reviewed in `69c38b8`
but are absent from the remote execution directory and have not run. The eleven-
scope ordinary deletion supplement is source-only and waits for maps to be idle.
The standalone configured unencrypted ZFS reboot remains separate from the
unqualified encrypted-CGD reboot chain.

### OpenBSD and DragonFly: namespace evidence-review limits

OpenBSD's old closeout explicitly bounded its representative namespace coverage.
This audit located UFS2 file rename/truncate and a plain exFAT native unlink
control, but did not independently locate every mounted product deletion
observation. That is a limit of this review, not proof of missing functionality
or a reason to reopen the agreed closeout. All ten OpenBSD assessments remain
FINISHED. Their support scores stay exactly as finalized: UFS1/UFS2/NTFS 5/5,
exFAT 4/5, the three reader assessments 1/5 and the three unavailable assessments 0/5.
The separate CryFS/exFAT publication restriction remains a closed limitation.

DragonFly's 36 native lifecycles, conformance and reboot results remain valid.
This audit did not locate direct mounted deletion/absence proof across all five
usable filesystems, or direct rename proof for ext4/NTFS/exFAT. Record that review
limit without lowering their finalized support 5/5. Completion remains 3/5 for the
already-retained directory-engine integration. The gocryptfs/Go-FUSE port has 27
uncompiled draft files; its latest native result is C ABI preparation. Operational
cold recovery and durable ABI/source proof do not complete that retained port.

## Host-by-host remaining work and observed state

All hosts were reachable; all ten KVM domains were running. No relevant active
build/test/backend job was identified in the process observations. This does
not mean every filesystem was unmounted: system/build mounts are expected,
and NetBSD has the explicitly retained encrypted fixture described above.
Recorded old job handles were checked rather than inferred from stale labels.

| Host | Observed OS / kernel | Remaining work |
| --- | --- | --- |
| Arch | Arch / 7.3.6-arch1-1 | Nine non-NTFS pairs remain FINISHED. NTFS candidate installation/qualification and four held scopes remain. Retained work disk mounted. |
| Debian | Debian 13.8 / 6.12.118 | Seven previously finished pairs stay closed. HAMMER2 retains four namespace scopes on its documented 7.3 cohort; NTFS correction and UFS2 diagnosis/requalification remain. |
| Ubuntu | Ubuntu 26.10 / 7.3.0-11 | Eight non-NTFS/non-UFS2 pairs remain FINISHED. NTFS correction and UFS2 diagnosis/requalification remain. |
| Fedora | Fedora 45 / 7.3.4 | Eight namespace/report closeouts are FINISHED. NTFS correction and UFS2 diagnosis/requalification remain. |
| openSUSE | Leap 16.1 / 7.3.6 | Release/integrate the qualified NTFS candidate; eight remaining namespace/permission supplements; determine UFS2 finding applicability and finish held checks. |
| Gentoo | Gentoo / 7.3.6-gentoo-dist-bin | Nine non-NTFS pairs remain FINISHED. NTFS correction and four held scopes remain. Recorded UFS2 success is separate from failing hosts. |
| FreeBSD | 15.1-RELEASE-p7 | Refresh resource check and run real Cryptomator pilot; retained method/package/frontend and broader shutdown checks; complete Btrfs/XFS service/core/product integration. |
| OpenBSD | 8.0 GENERIC.MP#14 | All ten assessments remain FINISHED. Package removed after qualification, sudoers restored, all observed vnd units idle. Evidence-review limits do not create new tasks. |
| NetBSD | 11.1 GENERIC | Resolve same-fixture alias continuation; encrypted CGD/ZFS payload/deletion/reboot qualification; eleven ordinary namespace scopes and ledger correction. Current retained pool prevents an all-maps-idle claim. |
| DragonFly | 6.4.2-RELEASE | Retained directory-engine port/broker/close qualification. Current mappings/vnodes/registry idle; retained LKL work filesystem mounted. |
| macOS | 27.2.1 build 26B131 / Darwin 27.2.0 | Attribute/resolve two engine failures and noowners behavior; native Btrfs/XFS lifecycle/core/provider/package qualification; reconcile legacy VM dispatch. No owned test mounts, unchanged boot; never reboot Buran. |

Detailed evidence counts and caveats from the host audits:

- **Arch:** 108 positive non-NTFS baseline rows and 36 namespace scopes / 396 actions,
  actual GUI physical-storage lifecycle, UFS1 privacy/reboot proof. The independent
  coordinator check additionally covers all 120 historically selected rows. Twenty-
  four historical physical folder console logs remain missing, with receipts retained.
- **Debian:** 120 primary rows; 29 namespace receipts, 28 passes/one retained failure,
  eleven unexecuted scopes; 3035 selected archived text/metadata members inspected.
- **Ubuntu:** 108 original plus 12 configured-UFS1 lifecycles; 36 namespace scopes,
  35 passes/one failure and 392 successful actions; two six-fixture UFS1 reboot cohorts.
  Old successful fixture paths were reclaimed; some remote physical logs are absent,
  while 381 indexed collected local operation/control logs remain hash-valid.
- **Fedora:** 120 primary rows / 840 operations; 66 reboot receipts; 32 successful
  namespace scopes / 352 actions; 312 namespace references match. Twenty text archives /
  2365 members did not supply the missing explicit privacy execution proof.
- **openSUSE:** 132 historical lifecycle rows, 130 applicability entries, 48 candidate
  references, four new namespace scopes / 44 actions. Of 88 sampled historical raw logs,
  44 were at original paths and 44 at documented relocated paths with matching hashes.
- **Gentoo:** 120 primary rows; 36 namespace scopes / 396 actions; 26 reboot fixtures;
  all 1085 installed manifest entries match. Missing historical failures/initial
  misidentified ext2 evidence remain disclosed, not reconstructed by this audit.
- **FreeBSD:** 41 container rows comprise 31 passes/six guards/four known backend
  gaps; 14 direct physical passes; 21 backing rows comprise 17 passes/four gaps.
  Thirty-three nonce/foreign-denial scopes exist. Some full PDFs were root-written;
  caller nonce access does not relabel those as caller-written full-payload tests.
- **OpenBSD:** 32 installed receipts, 30 passes/two known CryFS-exFAT failures;
  actual caller phases/five hashes/foreign denial checked; 23 indexed references
  match. Nine conformance suites contain 113 passing assertions; native workspace
  logs total 156 passed/zero failed / 23 ignored at their frozen revision.
- **NetBSD:** 14 CGD payload passes, 12/14 CryFS backing passes; 73 indexed local
  artifacts and 861 installed payload files match. All 13 retained inner CryFS
  receipts were read; the missing exFAT container inner receipt stays missing.
  Frozen workspace logs total 131 passed/zero failed/five ignored.
- **DragonFly:** 36 primary lifecycles, 78 conformance checks, six representative
  reboot fixtures and frontend evidence. Installed product/provider/kernel hashes
  match. Root SSH confirms vnodes idle, no mappings and empty session registry.
- **macOS:** 30 original lifecycle cells, six new inner namespace samples plus
  Cryptomator/NTFS; five remote proof6 records match local copies. Of 3590 indexed
  references, 3589 match; the one mismatch is later-edited shared BRIEF.md, not a
  tested binary or raw result. Toshiba samples remain at their original staged
  revisions; no new hardware or macOS reboot qualification is claimed.

## Source maturity, stale records and execution order

Installed/source identities differ. Linux hosts retain e927/older scoped
artifacts; FreeBSD retains d601bc5, NetBSD 8e09ac8, macOS 025f558. OpenBSD's package
was removed after its 8c qualification. None of those facts proves every later
shared-source change passed natively on every target. Current HEAD and the dirty
worktree have not received a fresh eleven-host check/test/build qualification.

The audit started with seven modified tracked files and nine untracked native
source/control files. FreeBSD guardian composition is unfinished source. The
NetBSD/OpenBSD LKL controls match preserved cut work; they do not imply active
or eligible new support. Existing kernel-scope exclusions remain exclusions.
The uncommitted FreeBSD usage/geometry prose also precedes actual Btrfs/XFS product
admission and must not become a claim of released support without that work.

The old coordinator checkpoint identifies f09025e and older resource/job gates.
Several host checkpoints and opening report sections also predate their latest
receipts. Use this audit's per-host exact evidence and observed handles as the
current assessment, preserving old records under their historical identities.
Do not infer running work from their nested running/status fields.

Recommended continuation order, not execution performed by this audit:

1. Preserve NetBSD's retained fixture and reconcile its exact same-fixture
   continuation/custody before any operation requiring all mappings idle.
2. Finish coordinated NTFS correction release and affected host verification;
   keep new-create initialization separate from existing-volume open behavior.
3. Diagnose Linux UFS2 against disposable copies with actual daemon exit/backtrace
   evidence; retain failing originals and keep independent passing routes scoped.
4. Triage the two macOS failures and observed ownership behavior against the
   finalized route limits and already-retained verification scope. Distinguish
   an implementation error from an accepted limitation; close work at its fixed
   support score rather than expanding scope to pursue unsupported features.
5. Finish only the verification work already retained in the agreed scope,
   including openSUSE supplements, Debian HAMMER2 and NetBSD deletion checks.
   Record other unlocated receipts as review limitations; do not reopen FINISHED
   pairs or invent tests solely to raise a finalized support score.
6. Execute FreeBSD's real pilot after fresh disk/RAM checks, then complete the
   retained service/core/port work on FreeBSD, macOS and DragonFly. Primitive
   controls remain distinct from actual encrypted mounted product qualification.
7. Freeze a candidate, perform required affected native/package/frontend checks,
   reconcile all retained requirements and publish an evidence-backed closeout.

This assessment is complete as an audit. The underlying development goal is not
complete. No successful result here proves arbitrary future versions, all backend
permutations, crash/power-loss behavior, or a filesystem feature not actually
observed. All previously FINISHED assessments remain closed. Evidence-review limits
stay separate from actual failures and explicitly retained actionable work.
