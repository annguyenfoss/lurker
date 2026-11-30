# Fedora and openSUSE execution audit — 2026-11-28

Audit prepared at 2026-11-28T08:19:24.681321+00:00. This answers whether the two host instances completed
or partially completed their assigned plans. It does not restart engineering,
change host state, alter fixed capability findings, or infer a safeguard trigger.

The active plans are fedora.md and opensuse.md in this directory. Separate host
worktree histories, committed controllers/reports, runner manifests and results,
raw local/remote receipts/logs and fresh read-only SSH observations were inspected.
No new build, storage test, mount, repair, process signal or cleanup was performed.

## Finding

openSUSE completed nine assigned filesystem work packages and the UFS2
applicability investigation. Its UFS2 repair and subsequent namespace/permission
qualification remain. Fedora made substantial partial progress on both assigned
filesystems, but neither filesystem's full remaining task set is complete.
Neither host branch contains a new product or filesystem-driver repair: changes
are handoff test/package controllers and evidence reports. The NTFS product fix
already existed as 4cdd3e6. Both branches and their results remain separate from
main; this audit does not integrate or relabel their artifacts.

## Fedora

Branch: `host-finish-20261128-fedora`; inspected head:
`17d82b71066b2721822a7cbba9d1e01d1078d548`.
Report in that worktree: DIRECTIVES/PLAN/HOST_FINISH_20261128/results/fedora.md.
The report and coordination record are stale; decisive later receipts supersede
statements that maintenance/reproduction/upstream comparison are still unstarted.

### Actual work completed

- Preflight verified SSH/passwordless sudo, resources, exact driver/formatter and
  frozen product inputs. Canonical unrelated WIP was preserved.
- Maintenance run 20261128T072552Z-b8d6c95b passed. DNF applied updates, including
  installation of kernel-core 7.3.6; the qualified 7.3.4 boot/default cohort was
  deliberately retained. No reboot occurred; the running kernel is still 7.3.4.
- Installed-driver UFS2 reproduction, run 20261128T072751Z-50e19858, captured the
  exact failing syscall and actual daemon exit on a disposable 512MiB fixture:
  seven namespace actions passed, then unlinkat(child.bin) returned EIO before
  parent fsync; the filesystem daemon panicked at rufs/src/ufs/balloc.rs:125 and
  exited 101. The namespace worker exited 1. These are distinct process outcomes.
- Unmodified-upstream comparison, run 20261128T073210Z-eafb50c2, built source pin
  ee5c4a447da98220a11edb69a225d51379afc4fb and reproduced the same failure.
  Its 44 source files still match their original manifest. The native binary
  hash is 237e0467fa4da053c721dd171b71243aee4c7e056a9b66054d6e4ed938c70f30.
  The daemon records blk_free(bno=4176,size=32768) and the same fragment-boundary
  assertion. This isolates a reproducible upstream-driver failure; it does not
  demonstrate the exact semantic repair or establish a successful product route.
- NTFS candidate run 20261128T072927Z-5625b883 passed native workspace build,
  workspace check and 199 unit tests, with 0 failures and 15 ignored/skipped.
- Fedora-specific permission, old-metadata and namespace controllers were
  committed. The packaging correction 17d82b7 was also committed after the failed
  packaging attempt; execution of that corrected package-v2 recipe was not found.

### Exact task disposition

| Assigned task | Evidence-backed disposition | Still required |
| --- | --- | --- |
| UFS2-UNLINK-CAUSE | Partial: actual unlink failure, daemon assertion/exit and equivalent unmodified-upstream reproduction established | Complete causal disposition sufficient to select a confirmed eligible repair or precise limitation |
| UFS2-ROUTE-RESOLUTION | Partial: upstream comparison done; no repair committed | Implement/qualify an eligible confirmed remedy, or reconcile an evidenced limitation with the assigned requirement |
| UFS2-NAMESPACE-REQUALIFICATION | Not executed after any repair | Native and three directory-backing scopes, affected normal lifecycle and protected-data checks |
| NTFS-CANDIDATE | Partial: build/check/tests passed; packaging failed | Complete corrected package/stage/install and actual fresh-root privacy plus old-root preservation acceptance |
| NTFS-NAMESPACE | Controller prepared; no corrected installed candidate execution located | Four actual installed namespace scopes and final evidence closeout |

The package stage failed with `native artifact envelope identity differs`, exit 1.
It is a provenance/staging failure, not a Rust build/test failure or an NTFS
runtime failure. No successful RPM delivery/install evidence for this candidate was located.
Fresh SSH confirms no
system RPM named lurker is installed. Historical private prefixes/results are
not evidence for the new candidate; no conclusion about their removal is implied.
The new package-v2 directory was absent in the inspected named cache location.

Fedora commits attributable to this run:
c4898d9 (ledger/reproduction),76309d7 (packaging recipe),7417abc (NTFS controllers),
a9d1ef9 (old-root preservation controller),6f4f247 (upstream build),17d82b7
(packaging/provenance correction). None changes crates/, apps/, native/ or scripts/.

## openSUSE

Branch: `host-finish-20261128-opensuse`; inspected head:
`05c1647bee390fb543bc3572916febea9718e106`.
Report in that worktree: DIRECTIVES/PLAN/HOST_FINISH_20261128/results/opensuse.md.

### Assigned filesystem outcomes

| Filesystem | Assigned work completed | Remaining |
| --- | --- | --- |
| NTFS | NTFS-RELEASE: native RPM installation, affected fresh-root/old-root checks, namespace acceptance, desktop-window and integrity proof | None in assigned scope |
| ext4 | EXT4-NAMESPACE: four scopes and protected-data/reopen proof | None |
| Btrfs | BTRFS-NAMESPACE: four scopes and protected-data/reopen proof | None |
| XFS | XFS-NAMESPACE and XFS-PERMISSIONS | None |
| APFS | APFS-NAMESPACE and APFS-PERMISSIONS | None |
| UFS1 | UFS1-NAMESPACE and UFS1-PERMISSIONS | None |
| HAMMER2 | HAMMER2-SUPPLEMENT | None |
| exFAT | EXFAT-NAMESPACE | None |
| ZFS | ZFS-NAMESPACE | None |
| UFS2 | UFS2-APPLICABILITY completed: same driver failure reproduced locally; remaining controllers prepared and statically checked | Eligible repair, UFS2-NAMESPACE and UFS2-PERMISSIONS actual execution |

Thirteen of the fifteen named task tags have terminal evidence. The two remaining
tags depend on a working driver; the independent instance is authorized to diagnose
and repair it itself under the current plan. The report's old wait-for-Fedora
condition is superseded and is not a current authorization/ownership requirement.

### Decisive runtime evidence

- Native delivery run 20261128T072626Z-85393a38 built/installed RPM
  lurker-0.1.0.20261128.1.ntfscandidate1-1.x86_64. RPM SHA256:
  1df61e84d815adb62cc83b6563f33c51af1fe29a48836dc53e98d0f0258ee3d0.
- Installed acceptance run 20261128T073104Z-07cd4672 passed four NTFS routes,
  28 product operations and 48 actual foreign-access denials. It also passed
  four namespace scopes/44 actions, old-root metadata preservation and an actual
  desktop X11/winit/software-window probe. This is not an NTFS GUI callback claim.
- Eight-filesystem supplement run 20261128T073414Z-d35e18e5 passed 32 scopes,
  352 namespace actions and 304 helper operations. Every scope records actual
  UID 1300, worker-zero exit, unchanged protected hashes/metadata, normal reopen,
  deleted-name absence and final normal close. XFS/APFS/UFS1/HAMMER2 additionally
  record 64 foreign-access denials in total; FUSE mount admission and selective
  filesystem DAC remain distinct. Reused permission evidence for other scopes
  was not falsely counted as newly executed.
- UFS2 applicability run 20261128T074855Z-fd412dfc captured unlinkat EIO, daemon
  exit 101 and the same balloc.rs:125 assertion using the retained openSUSE driver
  hash 6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63.
  The failed original was preserved; prefill continuation did not run. A runner
  stage marked passed here means the failure-capture controller completed,
  not that UFS2 passed deletion or normal close.
- OpenSUSE independently reviewed the Fedora unmodified-upstream comparison.
  Held UFS2 namespace and representative LUKS1 permission controllers were
  committed as 05c1647. Static preparation is not their actual product execution.

The product binaries deliberately retain native source base
e71db1bd6b2d76567fbf0e61cb826a88fa6df817 plus overlay
4e9d1aa3704ca341e7c92e002b9bbaa04cce3ed8156bd80a7a6777c6f2e59f6e.
This is identified reuse, not a new whole-tree build or a later main qualification.
Fresh SSH revalidated the installed CLI/helper/desktop hashes and clean rpm -V.
The earlier 199-test source result remains earlier evidence, not a new test run.

Primary result commits: 30d1533 (NTFS release),680ebcf (ext4/Btrfs/XFS),248dc83
(APFS),dc999e7 (UFS1),1769002 (HAMMER2),07fbe3f (exFAT),5567ab6 (ZFS/batch),
ccfd939 (consolidated findings),87ab62b (old dependency reconciliation),05c1647
(held UFS2 controller preparation). All branch changes are handoff recipes/reports.

## Independent verification and current host state

Fresh read-only SSH observations began 2026-11-28T08:15:15Z. Both hosts were
reachable; neither had a scoped product/backend/build process, mounted test
filesystem, loop device, encryption mapping or active runner lock in the inspected
state. Retained ordinary work-disk binds and failed/closed fixtures remain intact.
Fedora still boots 7.3.4-300.fc45; openSUSE boots 7.3.6-lp160.4.gf857b30-default.

Independent checks matched 716 local openSUSE command stdout/stderr hashes with
no missing or mismatching files, plus actual per-scope namespace/protected/reopen
predicates. All eight supplement top receipts and five delivery/installed/UFS2
receipts matched fresh remote hashes. Fedora remote runner/results, raw assertion/
syscall logs, maintenance log and current 44-file upstream source identity were
read directly; its old coordination running label was not trusted.

Limitations: this is evidence review, not a functional retest or a claim every
historical project file was requalified. Old checkpoint timestamps do not prove
when an instance was restricted. The user reports cybersecurity restrictions;
these records establish completed/partial work, not the classifier's exact trigger
or whether it caused any particular job to stop. No discarded/missing content was
reconstructed. No deep-memory inspection or kernel injection/debugging was needed
for the inspected new UFS2 receipts: controllers used ordinary FUSE file operations,
RUST_BACKTRACE and syscall tracing. This does not promise future diagnostic needs.

Private audit evidence:
`target/goal-validation/fedora-opensuse-audit-20261128/`.
Key raw entries: fedora-host.txt,opensuse-host.txt,package-run.json,package-log.log,
rust-tests-log.log,maintenance-run.json,maintenance-log.log,upstream-run.json,
upstream-result.json,upstream-source.json,upstream-build.json,installed-daemon.log,
installed-syscalls.log,upstream-daemon.log,upstream-syscalls.log,
fedora-upstream-current-source-check.json,opensuse-raw-evidence-audit.json,
opensuse-installed-receipt-hashes.json,summary.json.
