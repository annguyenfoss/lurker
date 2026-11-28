# NetBSD host-finish results — 2026-11-28

The host assignment is incomplete. The earlier all-fourteen-complete claim was
incorrect. Replacement-fixture ZFS controls/reboot passed, but do not satisfy
the required original-fixture continuation or its dependent reboot sequence.
All eleven namespace scopes passed and six ledger corrections have evidence;
the NTFS final backing close failed once with Device busy, then passed on a
normal retry. Its cause remains unresolved. Historical raw receipts are retained.
The original ZFS fixture and failed diagnostic clone remain preserved.

Branch: `host-finish-20261128-netbsd`, dedicated worktree
`/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-netbsd`.
Original handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae`.
The current canonical plan's independent implementation authority was also read;
no peer approval, main merge or external push is part of this run.
Canonical unrelated work was preserved. No Rust/product code changed.

## Evidence and frozen candidate

Current run: `20261128-netbsd-finish-02`, evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/netbsd/20261128-netbsd-finish-02/`.
Relative evidence paths below resolve there unless another run is named.
Earlier diagnostic/ledger evidence remains in sibling run
`20261128-netbsd-finish-01`; historical native qualification remains under
`target/goal-validation/native-fresh-20261127/hosts/netbsd/` in the canonical checkout.

Installed product source: `8e09ac8779bfd022bff05a8753d351db5611a552`.
Prefix: `/opt/lurker-native-fresh-20261127-netbsd/installed-8e09ac8`.
Current SHA-256 identities were reread from the host:

| Artifact | SHA-256 |
| --- | --- |
| Native package | `b5b886763cdd8edcc44e20db0332963e6c9be3e3568a9899da6f3ef8cb8803c0` |
| CLI | `29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7` |
| Helper | `6b95679559a70cc9accab82adaa3db5c98e441a66331ac438e1f6fefd1f3d8f2` |
| Desktop | `6b9832cd907889d8c51e6c6cf313ed5c7eb6b87d19d3b6d517aa69a6edda12d4` |
| CryFS | `e1b3f3c9663acdf3c933e0d40dbb352ccd279ac28b7b8cd135ee2413a8b5c7e8` |

All four installed binary hashes were rechecked during the assessment before
this execution and still match. The prior installed8e native workflows,
package/helper/desktop qualification and settled provider limits retain their
original identities. This harness-only batch needs native Python checks and
actual installed workflows, not a repeated Rust build/full matrix.
NetBSD 11.1 GENERIC/amd64, Python 3.14.7, two CPUs, 4 GiB RAM, no swap;
existing HAMMER2_WRITE=1 cohort and NTFS kern.sbmax=4194304 are retained.
No package, provider, kernel, sudoers or product change was made.

`manifests/source.json` records exact local recipe commits/hashes;
`manifests/zfs-collected.json` authenticates collected ZFS receipts and logs.
Privileged code/harness/probes run from administrator-controlled
`/opt/lurker-host-finish-20261128-netbsd/finish-02b/`, with safe ancestors.
Data directories are private under the identified work FFS.

## Retained original and unapproved fixture substitution

The intervening reboot before run 01 removed the historical mounted session.
The original image inode 203920 and mandatory parameters inode 203921 were
preserved, with SHA-256 respectively
`8190f3dd10d3e5bf7f14fffd685c604c02259aa779eef6b54d0926921057a690` and
`c9f50d67a748c4c53815caf723fe63cbb4b277e7241ca168eb0e7feeaefad8b8`.
A byte-identical diagnostic clone refused normal import with “pool may be in
use from other system”; its receipt and the original historical alias/reboot
failures remain visible in run 01 and the historical evidence.

The instruction “finish those remaining works” did not approve changing the
original-fixture requirement. Run 02 preserved the original and failed clone
and exercised the controls on a separately created 512 MiB replacement. It does not claim to have
replayed the lost historical live session. Fresh source inode 249223:
`/srv/lurker-lkl-native-20261127/host-finish-20261128-zfs-02/vault.img`;
pool `lurker_1925-1795875603433407970-5`, GUID `9578132705828268603`;
mount `/tmp/lurker-zfs-host-finish-20261128-02`. The same replacement was used
for phase A and the configured reboot. No force import/export/unmount, repair,
original overwrite or host-ID/kernel workaround was used.

## Replacement ZFS validation; original requirements remain unmet

`ZFS-ALIAS-CONTINUATION`: incomplete. The following controls passed on the
replacement only; original-fixture continuation has not executed.
`cases/zfs/phase-A.json` and `phase-a-exit.json` prove real core-registry flock
coupling, actual UID/EUID/GID 1300 namespace/payload operations, all four rename
variants, synced deletion/absence after reopen, five payload hashes after
append/reopen, busy-export refusal, fourteen distinct identity mismatch controls,
authenticated export, terminal worker exits and ordinary installed-CLI mapping
cleanup. All CGD/vnd units were idle afterward.

The first creation/capture stopped with EBUSY when the old unexecuted harness
opened an already mounted block vdev. `create-exit.json`/`create.log` preserve
that attempt. The revised harness authenticates repeated nofollow block-node
metadata, held alias-directory metadata and the independent raw-device CGD/vnd
ioctl chain under the same core flock. `freeze-created.json` binds the existing
fresh fixture to its original successful create/mount and native-chain receipts;
it was not recreated. The original fourteen controls still run against the real
valid base identity; no guard was removed to manufacture an export pass.

`ZFS-CGD-REBOOT`: partial. The following reboot passed on the replacement,
not after the required original-fixture phase A. `cases/zfs/reboot-arm.json`,
`reboot-preimport.json`, `reboot-finish.json` and their actual exit receipts
record one ordinary `shutdown -r now`, exact identity-bound temporary hook export,
four EXPORTED labels with matching GUID before any import, inspection-only maps
closed normally, installed CLI reopen without force, all five existing hashes,
a second append plus a distinct new file, close/reopen verification of six hashes,
and exact hook inode/hash removal with restored absence.
Preboot epoch `1795847047`; postboot epoch `1795875879`.

The work wedge changed from dk3 to dk2 across this reboot. The same disk GUID
`b704b412-4c7a-4af9-a6ee-c2a6c25296a6`, partition GUID
`866861f7-c850-4cd7-9b3e-5468c5a5db97`, geometry, FFS ID
`6b08efda 127a281d` and source inode were verified before remount/inspection.
Only the authenticated filesystem device number was rebased in postboot
comparison; original preboot receipts remain unchanged.
`logs/postboot-disk-reconcile.json` preserves the initial literal-wedge guard
stop; `postboot-disk-reconcile-resolved.json` and
`cases/zfs/postboot-workdisk.json` record the corrected identity reconciliation.
No second shutdown was issued.

## Task ledger and completed namespace validation

The observations below retain their actual fixture and run identities. The
required original-ZFS-before-supplements sequence was not fulfilled. Passing
namespace scopes do not erase that deviation. No deep-memory/kernel debugging
operation has been identified as necessary.

| Filesystem | Established work reused | Work completed in this run | Completed tags / remaining |
| --- | --- | --- | --- |
| ext4 | Installed8e CGD/CryFS payload, permissions, persistence | Both namespace scopes passed; ledger corrected and consolidated | NETBSD-EXT4-DELETE; NETBSD-EXT4-LEDGER. None remaining. |
| UFS1 | Installed8e CGD/CryFS payload, permissions, persistence | Both namespace scopes passed; ledger corrected and consolidated | UFS1-NAMESPACE; UFS1-LEDGER. None remaining. |
| UFS2 | Installed8e native CGD/CryFS payload, permissions, persistence | Both namespace scopes passed; ledger corrected and consolidated | UFS2-DELETE; UFS2-LEDGER. None remaining. |
| HAMMER2 | Existing write-enabled cohort and installed8e workflows | Both namespace scopes passed on fresh 1.25 GiB container; ledger consolidated | HAMMER2-NAMESPACE; HAMMER2-LEDGER. None remaining. |
| NTFS | Installed8e CGD continuation/CryFS; socket prerequisite | Both namespace scopes passed on clone; one busy backing close, normal retry passed; ledger consolidated | NTFS-DELETE partial: close-failure cause unresolved. NTFS-LEDGER corrections complete. |
| exFAT | Installed8e CGD continuation/device; settled CryFS restriction | CGD clone namespace scope passed; ledger consolidated | NETBSD-EXFAT-NAMESPACE; NETBSD-EXFAT-LEDGER. None remaining. |
| ZFS | Installed8e lifecycle, standalone hook, mock controls | Real alias/identity controls and configured encrypted-CGD reboot passed on replacement | ZFS-ALIAS-CONTINUATION incomplete; ZFS-CGD-REBOOT partial. Original-fixture requirements remain unmet. |

`cases/namespace/result.json` records six CGD/native inner-filesystem cases and
five CryFS directory-encryption cases over those named native backings.
`cases/namespace/controller-exit.json` records actual successful final controller
exit. All eleven cases prove UID/EUID/GID/EGID 1300 and groups [1300], stable native
mount identity across each worker, file and nonempty-directory rename within and
between parents, synced unlink/rmdir, normal reopen absence and protected hashes.
The pinned private harness's bounded worker checks native waitpid normal exit 0
and successful child JSON before returning; CLI process exits are also recorded.

The first aggregate stopped at NTFS's final backing close with native Device busy,
after both namespace scopes and their reopen proofs had passed. Its unchanged
receipt is `cases/namespace/result-first-attempt.json`, with failed controller
exit in `controller-first-exit.json` and decisive `ntfs/unmount-*.log`.
The exact mounted source/session/FSID and protected hashes were revalidated;
`fstat -f` listed no consumers. One ordinary installed-CLI close retry then exited
zero, leaving all mappings idle. The continuation ran only the remaining exFAT
case, preserved prior passes/failure, and restored scoped policy. No force,
provider signal, automatic product retry feature or claim of a diagnosed provider
root cause was introduced. The retry proves eventual normal cleanup, not the cause of the initial failure.
No matched upstream control has yet explained this occurrence; it remains
unresolved work under NTFS-DELETE, not an accepted upstream limitation.

`results/netbsd-ledger-corrections.json` contains the twelve corrected before/after
cells and eleven integrated namespace outcomes, with selectors/hashes into actual
receipts. Its complete corrected 130-cell ledger is `cases/applicability-final.json`.
Run 02 `validation/task-results.json`, `validation/final-audit.json` and
`checkpoints/current.json` incorrectly claim overall completion. Their original
bytes remain historical evidence; a superseding run 03 checkpoint/assessment
records the actual incomplete state. They must not be used as completion proof.
Historical dispositions/counts remain 12 passed, 2 blocked, 56 unavailable and
60 not applicable; these are applicability cells, not this batch's test counts.
The settled CryFS/exFAT atomic-publication and ReFUSE writable-mmap/SQLite WAL
limits and all finalized support findings/ratings remain unchanged.

## Terminal host inventory and retained evidence

`validation/terminal-inventory.json`, extracted from successful raw
`logs/final-inventory-and-restore.json`, records all eight CGD/four vnode units
idle, no imported pool, no product/test/provider controller process, both shutdown
hooks absent, usermount restored to 0, /dev/putter restored root:wheel 0600 with
its original inode/rdev, and kern.sbmax unchanged at 4194304.
Only the three original base mounts remain; the identified work FFS was normally
unmounted. The owned runner lock was released. Empty owned plaintext mountpoint
directories and the empty core registry were removed after identity/flock checks.
No sudoers or package authorization change was made.

Final hashing reconfirmed the original ZFS image/parameters unchanged and the
original NTFS/exFAT images/parameters byte-identical to their clone inputs.
Only fully passed new 128 MiB UFS1/UFS2/ext4 fixtures were reclaimed. Closed
HAMMER2/NTFS/exFAT test images and the successful ZFS replacement remain on the
unmounted work FFS with their mandatory metadata and private credentials;
run 01's original failed image and diagnostic clone remain untouched.
The test data directories and namespace-user logs remain for evidence review;
administrator-controlled scripts/probes and prior source variants remain under
the recorded /opt prefix. Their custodian is this report, with future removal
only as deliberate evidence retention cleanup after integration; no test depends
on keeping a mount or mapping live. Final free space before normal unmount was
2,586,766 KiB on work FFS and 1,962,428 KiB on root.

No deep-memory inspection or kernel injection/debugging was needed or queued.
There is no main merge, external push or release in this handback.

## Source commits and checks

- `98e73b3ff8d66c605dbc64cf41980f36d5cc2d84`: reviewed-v4 fresh-fixture adaptation.
- `00f9c822c9c096e787e2e9385a7374e8e2fec011`: mounted block-node identity capture and retained creation resume.
- `e4b60377521713411156d7ab07502b6f2fc95d73`: configured CGD reboot controller.
- `badbf156f80ecb3e0b40e4e7b205f86fd5dde12e`: namespace release from exact replacement and reboot receipts.
- `ea7a470b39e282f9b0217e1baccb7ea7f8808838`: cross-boot GPT/FFS identity reconciliation.
- `7cc58b244596412d8bdf5c24705a9becd829fa5a`: normal NTFS close continuation and remaining exFAT case.
- `ddfe8a2b20d2d6ebd1aa75ea7bd20598f00122b5`: all six ledger outcome consolidations.

Each recipe change passed native NetBSD Python syntax checks and diff review
before its committed source was deployed. Actual phase-A, configured shutdown
hook, preimport/reopen and final namespace continuation processes exited zero;
expected busy/negative worker exits and the first failed namespace controller
exit remain explicit. Exact harness sources, executed variants and hashes are
recorded in `manifests/source.json`; collected file hashes are in the three
collection manifests and the final `manifests/evidence-files.json`.
No product Rust code changed, so existing installed package/helper/desktop and
workspace results retain their original identities without unnecessary reruns.

## Reopened work — 2026-11-28

Run `20261128-netbsd-finish-03` is investigating nonforced original ZFS recovery
and the NTFS busy close. Required original continuation and dependent configured
reboot remain unexecuted. No fixture substitution is approved. Run 02 raw passes,
failures and manifests remain unchanged. See the sibling run 03 evidence and
checkpoint for current execution state.
