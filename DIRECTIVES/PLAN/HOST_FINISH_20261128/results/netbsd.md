# NetBSD host-finish results — 2026-11-28

ZFS real alias/identity controls and configured encrypted-CGD shutdown/reboot
have passed. The eleven namespace cases are running serially; ledger outcome
consolidation and final terminal inventory remain pending. This is an interim
checkpoint, not a completed assignment.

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

## Retained original and explicit fixture substitution

The intervening reboot before run 01 removed the historical mounted session.
The original image inode 203920 and mandatory parameters inode 203921 were
preserved, with SHA-256 respectively
`8190f3dd10d3e5bf7f14fffd685c604c02259aa779eef6b54d0926921057a690` and
`c9f50d67a748c4c53815caf723fe63cbb4b277e7241ca168eb0e7feeaefad8b8`.
A byte-identical diagnostic clone refused normal import with “pool may be in
use from other system”; its receipt and the original historical alias/reboot
failures remain visible in run 01 and the historical evidence.

After reviewing those facts, the user instructed: “finish those remaining works”.
Run 02 preserves the original and failed clone and qualifies the assigned
controls on a separately created 512 MiB replacement. It does not claim to have
replayed the lost historical live session. Fresh source inode 249223:
`/srv/lurker-lkl-native-20261127/host-finish-20261128-zfs-02/vault.img`;
pool `lurker_1925-1795875603433407970-5`, GUID `9578132705828268603`;
mount `/tmp/lurker-zfs-host-finish-20261128-02`. The same replacement was used
for phase A and the configured reboot. No force import/export/unmount, repair,
original overwrite or host-ID/kernel workaround was used.

## Completed ZFS validation

`ZFS-ALIAS-CONTINUATION`: passed on the explicitly frozen replacement.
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

`ZFS-CGD-REBOOT`: passed. `cases/zfs/reboot-arm.json`,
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

## Task ledger and remaining work

| Filesystem | Established work reused | Current-run validation | Still remaining |
| --- | --- | --- | --- |
| ext4 | Installed8e CGD/CryFS payload, permissions, persistence | Two namespace cases running in serial batch | NETBSD-EXT4-DELETE completion; NETBSD-EXT4-LEDGER outcome integration |
| UFS1 | Installed8e CGD/CryFS payload, permissions, persistence | Two namespace cases running in serial batch | UFS1-NAMESPACE completion; UFS1-LEDGER outcome integration |
| UFS2 | Installed8e native CGD/CryFS payload, permissions, persistence | Two namespace cases running in serial batch | UFS2-DELETE completion; UFS2-LEDGER outcome integration |
| HAMMER2 | Existing write-enabled cohort and installed8e workflows | Two namespace cases pending in serial batch | HAMMER2-NAMESPACE; HAMMER2-LEDGER outcome integration |
| NTFS | Installed8e CGD continuation/CryFS; socket prerequisite | Two clone cases pending in serial batch | NTFS-DELETE; NTFS-LEDGER outcome integration |
| exFAT | Installed8e CGD continuation/device; settled CryFS restriction | One CGD clone case pending in serial batch | NETBSD-EXFAT-NAMESPACE; NETBSD-EXFAT-LEDGER outcome integration |
| ZFS | Installed8e lifecycle, standalone hook, mock controls | Real controls and configured encrypted-CGD reboot passed on replacement | Final aggregate/report inventory only |

Run 01 corrected twelve finite source/package/CLI/engine/receipt cells while
preserving historical dispositions and failures. The six ledger tasks still
need the current namespace outcomes. CryFS/exFAT remains excluded under its
settled atomic-publication limit. Support findings/ratings remain unchanged.

Namespace controller `badbf151` (full SHA in source manifest) requires both real
phase-A and configured-reboot success before dispatch. It preserves original
NTFS/exFAT inputs and reclaims only fully passed new 128 MiB fixtures to retain
the 512 MiB space reserve. Failure fixtures are never automatically deleted.
Temporary usermount/putter permissions must be restored and recorded before the
assignment can be declared complete. No deep-memory/kernel debugging is queued.

## Source commits and checks

- `98e73b3`: reviewed-v4 fresh-fixture adaptation (full SHA in manifest).
- `00f9c822c9c096e787e2e9385a7374e8e2fec011`: mounted block-node identity capture and retained creation resume.
- `e4b60377521713411156d7ab07502b6f2fc95d73`: configured CGD reboot controller.
- `badbf156f80ecb3e0b40e4e7b205f86fd5dde12e`: namespace release from exact replacement and reboot receipts.
- `ea7a470b39e282f9b0217e1baccb7ea7f8808838`: cross-boot GPT/FFS identity reconciliation.

Each recipe change passed native NetBSD Python syntax checks and diff review
before its committed source was deployed. Actual phase-A, hook and preimport/
reopen processes exited zero; expected busy/negative worker exits remain explicit.
Final namespace aggregate, ledger receipts and terminal cleanup will supersede
this interim checkpoint.
