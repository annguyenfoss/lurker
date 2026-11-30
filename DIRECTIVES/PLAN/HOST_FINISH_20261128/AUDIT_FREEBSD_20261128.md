# Fresh FreeBSD completion audit — 2026-11-28

Follow-up status: **F1 and F2 are completed. No assigned work remains.** The
findings and per-filesystem table below preserve the assessment at audit time;
the closure section records the subsequent fixes and validation.

Reviewed branch `host-finish-20261128-freebsd` at
`bd1924a8e17fdd64e31dc08392277d936f1483e0`. This is a fresh assessment requested
after the damaged-image purge. It supersedes the unqualified assertion that all
implementation, qualification, delivery and reporting work is complete.

## Assessment at audit time

The assigned functional implementation and native qualification are supported
by the evidence. Two documentation/delivery items remain: the qualified package
does not contain the shutdown-watchdog instructions added after it was frozen,
and the current codebase guide still describes physical guardian admission as
pending. No additional filesystem implementation, original-image repair, reboot
campaign or deep-memory/kernel-debugging operation was identified as required.

The remaining work is concrete and small, with no observed access, resource or
technical blocker. This audit records it; it does not repackage, install, change
host configuration or run new engineering tests.

## Review method and evidence

- Reread the complete assignment, including its 29 task tags, track C's precise
  reconciliation alternative, validation benchmark and definition of done.
  Read the project qualification/development/kernel-scope directives and the
  complete 1,311-line result report as it stood before this audit.
- Compared all 29 tags with the final ledger: no missing or extra tag. A ledger
  entry by itself was not treated as proof.
- Recomputed the hashes of all 23 local receipt archives and every one of their
  4,346 regular-file entries. Every archive matches the report, and every full
  file map matches its corresponding index. Earlier index schemas use either
  hash strings, hash/size objects, or an `entries` array; all were normalized
  before comparison. No content discrepancy was found.
- Inspected the native pilot/guardian/core/product/package/frontend receipts and
  the shutdown controller. Independently checked every row of both reboot
  receipts: initial/preboot/postboot five-file hash sets agree; mounts are
  writable; actual UID/EUID are 1300; every postboot row records a new write;
  boot identity changes and configuration restoration are recorded.
- Compared the old 33-fixture cohort with the new 43-mount cohort by filesystem,
  backend and file/device/directory-backing role. All 32 distinct old route
  combinations are represented. The old cohort contained a repeated GELI/UFS2
  device role; a separate duplicate fixture is not a missing route. Its three
  blocked ext4 directory methods were on physical GELI/ext4 and are represented
  in the new cohort. The additional 18-mount cohort covers the newly affected
  XFS/Btrfs files and Cryptomator encrypted-file backings.
- Read the actual package archive and the installed setup guide. Verified the
  archive hash `661d30f5b82d1046b66116144ebca6cd176068c01645326120fd7dee96843103`.
  Compared the package's guide with the later repository instructions.
- Retrieved the frozen candidate's remote runner result and raw workspace logs:
  run `20261128T124320Z-ee9b6778`, source
  `7c919a7ea6f3641449c204e33f4c5baabc08cbaf`. Both check/test exit zero; raw test
  totals are 181 passed, zero failed, 19 ignored, and the logs match their runner
  hashes. The later desktop receipt independently records 47/0/1 ignored.
- Reviewed the production-source difference after that candidate: the only
  crates/apps/Cargo difference is fixture retention inside the desktop's
  `cfg(test)` module. Cryptomator's folder/model/native-runtime inputs are
  unchanged between its earlier backing qualification and the frozen product;
  the canonical helper/desktop and both reboot cohorts additionally exercise
  its current package integration.
- Refreshed the host read-only at 15:28:23 UTC: same final boot and qualified
  CLI/helper/desktop hashes, root ownership/0755; no MD, GELI mapping, native
  session JSON, matching build/engine/GUI worker or runner lock; only accounted
  base/storage mounts. Original rc.conf hash still matches. Owned service and
  targets are absent, and all three explicitly purged image files are absent.

New private audit evidence is under the canonical repository:
`target/goal-validation/host-finish-20261128/freebsd/audit-20261128/`:
`evidence-review.json`, `host-observation-summary.json`, `result.json`,
`workspace-check.log` and `workspace-test.log`. Existing archive/run identities
remain in `results/freebsd.md`; no original receipt was rewritten.

## Items remaining at audit time

### F1 — Package delivery omits the qualified shutdown prerequisite

The package and installed
`/usr/local/share/lurker/host-setup/freebsd/README.md` contain the earlier setup
guide, SHA256
`4f4ae25139972708961fc60234981c8cdc38761a95caca5e0da36a6894048182`.
It instructs enabling the service but contains no `rcshutdown_timeout` guidance.
Commit `117f82f46c04bde498e0c0bf12bd0691d4081e40` added that guidance to
`native/freebsd/README.md` after the immutable package was made.

This matters to the assigned delivery: the qualified 43-mount list took
110.96794182 seconds to close explicitly and used a 251-second configured
watchdog; the stock 90-second watchdog does not cover that measured duration.
The 18-mount cohort used its separately measured 121-second setting. The
successful configured tests are valid, but users of the installed guide do not
receive this prerequisite. Repository documentation alone does not finish the
package-delivery part of the requirement.

Remaining action: stage a replacement native package containing the current
setup instructions, preserve/verify the qualified product and runtime bytes,
record the new package/manifest identities, and verify package install/remove/
reinstall and the actual installed guide. Update the result/handoff identities.
If production inputs remain identical, this documentation-only packaging change
does not itself justify rerunning the storage or reboot campaigns.

This is one shared delivery item, affecting the delivery portions of
`EXT4-DELIVERY`, `BTRFS-RELEASE-FRONTENDS`, `XFS-PACKAGE-FRONTENDS`,
`UFS1-CRYPTOMATOR-PRODUCT`, `UFS2-PRODUCT`, `HAMMER2-CANDIDATE`, `NTFS-DELIVERY`,
`EXFAT-CANDIDATE` and `ZFS-CRYPTOMATOR`. Their functional receipts still pass.

### F2 — Current architecture wording still says device admission is pending

`DIRECTIVES/LLM/CODEBASE.md`, in its current workspace map entry for
`src/bsd/freebsd/guardian.rs`, says physical providers remain guarded pending
native qualification. The implemented branch admits inspected GELI/VeraCrypt
XFS/Btrfs partitions at `7c919a7`, after twelve native/core device cycles, and
then qualifies the installed product and frontends. The current README and
native guardian route instructions describe that admitted behavior.

Remaining action: reconcile that current architecture entry with the qualified
conditional route and link its exact results. Do not remove the source/provider/
live-completion safety checks or rewrite chronological prototype findings as
current passes. This is unfinished wording reconciliation under
`BTRFS-RELEASE-FRONTENDS` and `XFS-PACKAGE-FRONTENDS`, not missing device code.

## Per-filesystem disposition

The original 29-tag ledger remains the tag/evidence index. This table preserves
the assessment before the follow-up; all F1/F2 entries are now closed below.

| Filesystem | Functional work supported by the review | Still remaining |
| --- | --- | --- |
| ext4 | Real Cryptomator file/device backing, caller/privacy/namespace/persistence, installed frontends; native damaged-copy diagnosis; configured native and eligible directory-chain reboots | F1 delivery; no historical-image repair assigned |
| btrfs | Service composition and eleven dummy cases; real guardian/custody/sticky completion, persisted core/recovery/fence; GELI/VeraCrypt file/device product and frontend/reboot cases | F1 package guide; F2 current architecture wording |
| xfs | Shared guardian and persisted core/recovery; GELI/VeraCrypt file/device product, caller/privacy/namespace/failure controls, installed frontends and reboots | F1 package guide; F2 current architecture wording |
| ufs1 | Genuine shared pilot and actual encrypted Cryptomator file/device backings, installed frontends, broader and file-stack configured reboots | F1 delivery |
| ufs2 | Cryptomator file/device backings, helper-created native file, installed frontends and both configured reboot cohorts | F1 delivery |
| hammer2 | Cryptomator file/device backings and installed frontends; native/directory/file-stack reboots; same-HAMMER2 PEFS placement retained | F1 delivery |
| ntfs | Cryptomator file/device backings, installed frontends, eligible native/directory/file-stack reboots | F1 delivery; existing PEFS/CryFS restrictions unchanged |
| exfat | Cryptomator file/device backings with explicit format identity, installed frontends and configured reboots | F1 delivery; existing PEFS/CryFS restrictions unchanged |
| zfs | Cryptomator file/device backings, installed frontends, broader native/directory and file-stack reboots with pre-import observations | F1 delivery |

## Historical failure and scope boundaries

The old ext4 image was never repaired or successfully reopened writable. Native
and product copies reproduced the same unclean-filesystem refusal with unchanged
ciphertext, and the matching native policy explains that refusal. The initiating
suspension in the old stock shutdown is still not conclusively explained.

Track C expressly permits precise reconciliation using eligible configuration.
The fresh configured cohorts provide the required normal writable-reopen and
payload evidence for current workflows, including the affected ext4 directory
chains; they do not transform the historical stock failure into a pass. Under
that stated alternative, the old image's manual repair is not an unfinished
implementation requirement. The user's later purge instruction also expressly
supersedes retaining the three image files. No physical partition or snapshot
wipe is implied or performed.

The successful shutdown scope remains conditional on administrator setup,
dependency order, measured watchdog and normally closable mounts. It is not a
stock-unconfigured-shutdown pass, an abrupt-power-loss result, or a claim that
busy-close refusal can veto OS shutdown. Historical busy/service controls retain
their original artifacts and scope; the passing ordinary reboots used closable
mounts. No additional crash/busy-reboot campaign is assigned by this audit.

The historical shutdown recipe hard-checks the now-purged image. It cannot be
replayed unchanged after the authorized deletion. Existing receipts remain
verifiable; any future replay would need an explicit update for its new fixture
and preservation scope. That is a replay limitation, not evidence that the
recorded tests did not run.

No required late-stage deep-memory/kernel-debugging work was found. Cross-host
integration, main merge, external push and public release are explicitly later
work under the assignment. Retained closed fixtures/datasets/backups and old
journals are accounted evidence, not uncompleted active jobs. Support scores and
settled unavailable combinations remain unchanged.

## Follow-up closure

F2 was corrected in `6175118`: CODEBASE.md now describes the qualified
file-container and inspected data-partition route with its required checks and
exact-result reference.

F1 passed remote run `20261128T153622Z-803415ce`, harness/documentation source
`c098b12e96816cab27879bfa2222e2abdef223bb`. The existing verified staging archive
was reused without recompiling any product or runtime. Its only changed payload
file is the shutdown guide; the package manifest records the separate
documentation source. All 1,218 other payload entries retain their contents,
modes and symlink targets. Product source remains
`7c919a7ea6f3641449c204e33f4c5baabc08cbaf` and all three qualified ELF hashes
are unchanged.

Replacement package SHA256:
`fdb290e9876cd1397b36025f3da9345085c88e5b83149a770c9bd6dbf3473104`.
Native package verification and install/remove/reinstall passed. Both installed
inventories verify all 1,219 manifested entries, product hashes and helper
capabilities; the package also contains the manifest itself (1,220 payload
entries total). The actual installed guide is root-owned0644, hashes to
`5daf71f2e92dd705b5051986dc041dc3058fa7cbce058eb4d200d5935bea5278`, and includes
the measured `rcshutdown_timeout` instructions. The prior qualified package is
retained in protected backup; the refreshed package remains installed.

Final read-only inventory confirms the same boot, original rc.conf hash, no
runner locks, MD/GELI mappings, native session JSON or matching engine/build/GUI
worker, no owned shutdown hook/targets, and continued absence of the three purged
images. No new storage test, reboot, production change or host-policy change was
needed. See `results/freebsd.md`, final delivery addendum, for archive/manifest
hashes, package paths and evidence. F1/F2 and their delivery portions across all
nine filesystem rows are complete; no blocker remains.

## Second review: failed, blocked, ignored and historical crashed work

The further user-requested review reread the complete current canonical plan,
SHA256 `9848c4dfa1bae4f7a1a18ebdcd6980e5833ea51cec592508737404be32acf130`,
against branch HEAD `2efae15e3c4a9b7a1fbafc8b19178ed0984d4f58`. Canonical
commit `5990d2f` removes peer-approval dependencies from this branch's older plan;
the 29 tags, filesystem scope and acceptance requirements are unchanged. No
peer approval or cross-host integration is being treated as pending work.

**No additional unfinished assigned task was identified.** This does not mean
every historical attempt passed or every historical cause is known. The stock
shutdown and damaged-image refusal remain failed results, as explained below.

All 24 receipt archives and their 4,392 regular-file entries were independently
rehashed: every archive matches the report and every full file map matches its
original index. All 78 FreeBSD runner manifests have terminal results: 54 passed,
22 failed and two blocked. None lacks a result or is running/queued/incomplete.
The table accounts for every unsuccessful dispatch. Original full run IDs resolve
under this worktree's `target/remote-test/`; safe native receipts and their exact
archive identities remain in the main result report.

| Unsuccessful run | Failure and disposition | Later completion run(s) |
| --- | --- | --- |
| `20261128T072701Z-89ad43bb` | Pilot parent mode0755; explicit0700 creation fixed | `20261128T073628Z-4e39e25c` |
| `20261128T072908Z-8c05e962` | Disk preflight blocked; verified owned storage relocation, unchanged floor | `20261128T073118Z-4561fa2b`, `20261128T073158Z-89f54cee` |
| `20261128T073118Z-4561fa2b` | Spawn link lacked pthread; targeted spawn regression then passed | `20261128T073158Z-89f54cee` |
| `20261128T073417Z-35155b0a` | Second startup observation failed; endpoint publication ordering corrected, exact retained session normally recovered; original timing cause unproven | `20261128T073628Z-4e39e25c` |
| `20261128T075220Z-2e780ed0` | mail/lurker repository collision; origin-checked temporary local-package lock, no pending upgrade, prior lock restored | `20261128T075331Z-5d8d4fce` |
| `20261128T075812Z-6d4d5f5f` | Stale desktop format count; expectation corrected, workspace and real CLI pass | `20261128T075953Z-0687de85` |
| `20261128T082012Z-b4c9e691` | Harness execv relative sudo; absolute path corrected | `20261128T082241Z-4c2a76b1` |
| `20261128T082049Z-95121d35` | Harness extents/extent token; exact retained outer mount normally closed, new complete backing passes | `20261128T082241Z-4c2a76b1` |
| `20261128T083001Z-1419bc00` | Immediate ZFS reclamation delta assumption; all 956 entries/aliases and actual headroom reverified, no second reclamation | `20261128T083057Z-60d23a27` |
| `20261128T094739Z-f7b2a723` | Harness rejected expected log descriptors; exact live session normally recovered, corrected custody check and new encrypted pilots pass | `20261128T094859Z-bedbc704` |
| `20261128T101205Z-b1ce888f` | Unmounted core target0755; explicit private leaf creation, later complete new-format pilot passes | `20261128T105208Z-731f3b13` |
| `20261128T101330Z-25572494` | Real root opendir EPERM; saved-binding normal recovery, documented root mount helper fixes FUSE policy boundary | `20261128T102058Z-7c4f5232`, `20261128T105208Z-731f3b13` |
| `20261128T110532Z-9450c63b` | Rust numeric/boolean compile error; corrected, workspace and native cleanup/recovery pass | `20261128T110602Z-22244b38`, `20261128T110810Z-b453cd69` |
| `20261128T112502Z-92a9ca37` | Path.open opener unsupported; exclusive0600 descriptor creation corrected | `20261128T113103Z-a12eb062` |
| `20261128T112712Z-d7a1a219` | Harness omitted explicit sudo; invocation corrected | `20261128T113103Z-a12eb062` |
| `20261128T112839Z-9de31732` | Harness confused helper JSON failure with transport exit; assertion corrected, completed CLI row retained, remaining helper/Btrfs pass | `20261128T113103Z-a12eb062` |
| `20261128T121025Z-be3d5bb9` | Pinned VeraCrypt patch context mismatch; exact include context corrected | `20261128T121627Z-835062a8` |
| `20261128T121500Z-d4a06a1b` | Cache alias/resolved-path comparison; same verified prepared inputs resumed with fresh output | `20261128T121627Z-835062a8` |
| `20261128T122750Z-b0082184` | Test used format-target API for partitioned whole-disk inspection; read-only diskinfo/GEOM inspection used, product safety guard retained | `20261128T123330Z-86f923a9` |
| `20261128T135738Z-32e24564` | Combined Cargo feature graph changed qualified CLI/helper bytes; separate product graphs restore exact qualified bytes | `20261128T135914Z-d41aeffa` |
| `20261128T140514Z-141e298e` | Wrong Cargo target spelling; lookup corrected, real callback cases complete across later attempts | `20261128T142645Z-fd6c2037` |
| `20261128T140759Z-8f185cce` | GUI VeraCrypt/Btrfs system/tmp capacity; same request passes on owned buildpool fixture storage, final callback aggregate completes | `20261128T142645Z-fd6c2037` |
| `20261128T141411Z-d1202179` | Test-only NTFS recursive deletion after successful lifecycle; exact outer backing normally closed, retain-fixture test option, NTFS/exFAT/ZFS freshly pass | `20261128T142645Z-fd6c2037` |
| `20261128T142926Z-a0f135f0` | Uppercase runner stage rejected before mutation; valid lowercase recipe and actual reboot pass | `20261128T142946Z-49eb15db`, `20261128T145220Z-ac1a73e6` |

Some subordinate receipts still say running, preflight or rust-build because
an exception preceded a terminal update. Their original bytes remain unchanged;
the authoritative runner failures, later recoveries and fresh host inventory
reconcile their resources. They are not counted as live jobs or original passes.

### The 19 default-suite ignores

Six new operational entries ran explicitly outside the default workspace suite:
the real Cryptomator pilot, its bounded payload worker, retained Cryptomator
recovery, guardian core bootstrap, retained guardian recovery and actual GUI
callbacks. Pilot 03 includes three successful payload-worker invocations; core
recovery 03 and device 11/12 stdout show the designated tests passing; the GUI
archive contains all 15 successful callback outputs across attempts 02/03/04.
They were not abandoned because cargo test ignores them by default.

One earlier Java/Rust managed-close interoperability control passed explicitly
in historical native-v3, with four fake-resource cases and separately labeled
manual test cleanup. New real mounts/persistence/busy retry supply product proof.

The other 12 are pre-existing native physical identity, generic detach recovery,
Auto/alias/coexistence/initialization and VeraCrypt runtime/trust/recovery
controls. They are not claimed as freshly executed by the 181-pass workspace
receipt. The assignment does not request rerunning every unchanged opt-in test;
directly affected behavior has separate real guardian/container/device/installed
product recovery and refusal evidence. Comparing those cases with the assigned
changes found no omitted required check. The external builder's three conditional
policy-test skips likewise do not supply mount proof; actual native image builds,
installed guardian and encrypted product cases ran separately.

### Older blocked/crashed work and technical limits

The obsolete v5 asynchronous FUSE-startup failure left an uninitialized mount
and kernel-blocked recovery operations, also blocking the old Java FileStore
factory. Its forced recovery never became a normal-close pass. The earlier round
preserved RAM/disks and performed a separately recorded cold operational recovery;
all six old process identities disappeared. The later client completes constructors/
startup before mount publication and native INIT before READY. Final external
prerequisite, genuine Cryptomator and guardian/product runs validate the replacement
paths. The v5 state is historical evidence, not a pending mount, factory or debugger
job. Earlier provider compilation, Maven-origin/dependency and Rust fixture-compile
failures also have later successful native build/control receipts in
`NATIVE_FRESH_20261127/FREEBSD_RESULTS.md`; they are not remaining source work.

Two boundaries must remain explicit:

- Stock shutdown is still a failed historical result, and its initiating ZFS
  suspension is not conclusively explained. Track C expressly allows precise
  reconciliation through eligible application/configuration work. Configured 43+18
  ordinary reboots satisfy that alternative across the affected route/source-kind
  rows, with nonforced writable reopen, five hashes and new caller writes. This
  requires the delivered administrator service/order/watchdog setup. It does not
  promise stock shutdown safety or protection when mounts cannot normally close.
- The historical damaged ext4 image was never repaired. Native/product copies
  reproduced the unclean-filesystem refusal without changing ciphertext. Fresh
  ext4 native, directory and file-backed workflows passed the required configured
  reboots. Repairing the historical image is not needed to establish that accepted
  route, and the user subsequently ordered its three image files purged. No failed
  image is counted as successful writable recovery.

Settled PEFS/CryFS NTFS/exFAT exclusions and cut kernel experiments remain outside
the assigned repairs. No required deep-memory/kernel-debugging operation is queued.
Main integration, push and public release are explicitly later work.

Read-only SSH observation at 15:47:27 UTC confirms the same qualified CLI/helper/
desktop, guardian, installed manifest and revised guide hashes; both helper keys
are 1. Boot and original rc.conf hash are unchanged. MD/GELI/native sessions and
both runner locks are absent; no test worker or fixture mount remains. Owned
service/targets and the three purged files are absent. This review changed no
host configuration, package, storage or process and ran no new engineering test.

Private evidence: canonical
`target/goal-validation/host-finish-20261128/freebsd/audit-failures-20261128/`
contains `evidence-review.json`, `failure-dispositions.json` and
`host-observation.json`. The result report retains the nine-filesystem/29-tag
ledger and exact implementation, frontend, package and reboot artifact identities.
