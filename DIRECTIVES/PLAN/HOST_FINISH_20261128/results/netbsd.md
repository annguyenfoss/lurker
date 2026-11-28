# NetBSD host-finish results — 2026-11-28

The remaining assigned work was executed in `20261128-netbsd-finish-03`.
The **original** ZFS fixture completed its alias continuation and dependent
configured encrypted-CGD reboot. All eleven namespace scopes were then executed
again in the prescribed order. The NTFS close failure was reproduced through
both installed Lurker and direct native engines, assessed with syscall traces,
last-stage vnode snapshots and official source, and retained as a native
close condition requiring an explicit ordinary retry. All mappings closed.

The earlier run 02 claim that replacement tests completed the original-fixture
requirement was wrong. Commit `422e927` retracts it. The previous report remains
in Git history; original derived completion records are preserved under run 03
`superseded/`, with correction/supersession notices in run 02. Replacement passes
remain valid observations of that replacement; they are not the original proof.

Branch: `host-finish-20261128-netbsd`.
Worktree: `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-netbsd`.
Original handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae`.
Unrelated canonical changes were preserved. No main merge, push or release.

## Task accounting

| Filesystem | Already done and reused | Work completed in run 03 | Still remaining in assigned scope |
| --- | --- | --- | --- |
| ext4 | Installed8e CGD/CryFS payload, permissions and persistence | Both namespace scopes repeated after original ZFS; NETBSD-EXT4-DELETE and NETBSD-EXT4-LEDGER delivered | None |
| UFS1 | Installed8e CGD/CryFS payload, permissions and persistence | Both ordered namespace scopes; UFS1-NAMESPACE and UFS1-LEDGER delivered; conservative process-exit close refusal retained and normally reconciled | None |
| UFS2 | Installed8e native CGD/CryFS payload, permissions and persistence | Both ordered namespace scopes; UFS2-DELETE and UFS2-LEDGER delivered | None |
| HAMMER2 | Existing HAMMER2_WRITE=1 cohort and installed8e workflows | Both ordered scopes on fresh 1.25 GiB image; HAMMER2-NAMESPACE and HAMMER2-LEDGER delivered | None |
| NTFS | Installed8e CGD/CryFS workflows and socket prerequisite | Both ordered scopes; matched native close diagnosis and explicit normal retry; NTFS-DELETE and NTFS-LEDGER delivered with the native close condition below | None; single-attempt native close reliability is not claimed |
| exFAT | Installed8e CGD lifecycle/device qualification; settled CryFS exclusion | Ordered CGD clone scope; NETBSD-EXFAT-NAMESPACE and NETBSD-EXFAT-LEDGER delivered | None |
| ZFS | Installed8e lifecycle, standalone hook and mock controls | Original inode 203920/GUID 4204438331015295971 recovered, then ZFS-ALIAS-CONTINUATION and ZFS-CGD-REBOOT executed on it | None; initial recovery import remains distinct from normal qualification |

## Evidence and candidate

Private evidence root, referenced below as `E`:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/netbsd/20261128-netbsd-finish-03/`.
Run 01 contains the initial original-fixture diagnosis; run 02 contains the
replacement tests and earlier namespace run. Their failures remain visible.
Historical qualification resolves against the canonical repository's
`target/goal-validation/native-fresh-20261127/hosts/netbsd/`.

Installed product source: `8e09ac8779bfd022bff05a8753d351db5611a552`.
Prefix: `/opt/lurker-native-fresh-20261127-netbsd/installed-8e09ac8`.

| Artifact | SHA-256 |
| --- | --- |
| Native package, carried with its original manifest | `b5b886763cdd8edcc44e20db0332963e6c9be3e3568a9899da6f3ef8cb8803c0` |
| CLI | `29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7` |
| Helper | `6b95679559a70cc9accab82adaa3db5c98e441a66331ac438e1f6fefd1f3d8f2` |
| Desktop | `6b9832cd907889d8c51e6c6cf313ed5c7eb6b87d19d3b6d517aa69a6edda12d4` |
| CryFS | `e1b3f3c9663acdf3c933e0d40dbb352ccd279ac28b7b8cd135ee2413a8b5c7e8` |

All four installed binaries were rehashed at terminal inventory. Earlier native
package/helper/desktop qualification retains its original identity. No Rust,
product, package, provider-library or kernel code changed in this run. Native
Python checks and actual installed workflows validate these harness changes;
no redundant Cargo build or full matrix was run.

Host: NetBSD 11.1 GENERIC/amd64, Python 3.14.7, two CPUs, 4 GiB RAM, no swap.
The existing access-library cohort, HAMMER2_WRITE=1 and kern.sbmax=4194304 remain.
Privileged scripts/probes have administrator-controlled ancestors under
`/opt/lurker-host-finish-20261128-netbsd/finish-03/`.

## Original ZFS continuation and reboot

The original's four labels were ACTIVE and lacked a host ID. Its image and
sidecar initially matched the historical hashes and inodes 203920/203921.
A byte-identical diagnostic clone reproduced the normal-import refusal with
native `/sbin/zpool`, independently of Lurker. This does not establish shared
storage between VMs. `E/logs/original-labels-reconciled.json` and
`upstream-import.json` preserve the labels and native refusal.

The user then explicitly authorized destructive test-host recovery in reply to
the controlled-import question. `recover-original.py` performed one recovery
`zpool import -f -N` on the diagnostic clone, normally exported it and checked
four EXPORTED labels, then repeated that recovery on the original. No dataset
was mounted during either recovery. Both mappings closed normally. These two
force imports are **recovery**, not normal-import passes. No rewind, filesystem
repair, force export/unmount or host-ID/kernel workaround was used.
`E/cases/zfs/recovery.json` records the exact commands and identity checks.

The normal CLI then reopened the original at its original mountpoint
`/tmp/lurker-zfs-cgd-sd-20261127`, pool
`lurker_1524-1795774893237520885-5`, GUID `4204438331015295971`.
Its image was continued, not reformatted or replaced. The controller re-bound
the changed live session after the documented recovery and authenticated the
same image inode, sidecar, alias and native chain.

`E/cases/zfs/phase-A.json` proves actual core-registry flock coupling,
UID/EUID/GID1300 payload and namespace operations, synced deletion/absence after
normal reopen, append and five hashes, real busy-export refusal, fourteen
identity-mismatch rejections, authenticated export and ordinary CLI cleanup.
Expected negative worker exits and early failed harness attempts remain recorded.

The dependent hook/reboot batch then ran on that same original. Before import,
all four labels were EXPORTED with the original GUID. Normal CLI reopen verified
five hashes, appended again, created a distinct sixth file, closed/reopened and
verified all six. The exact owned hook was removed, restoring absence.
Boot epochs: `1795875879` -> `1795878234`. Receipts:
`E/cases/zfs/reboot-arm.json`, `reboot-preimport.json`, `reboot-finish.json`;
actual dispatch exits are in `E/logs/original-*-exit.json`. The shutdown SSH
connection closed during reboot; postboot identity/receipts establish its result.

The original final image hash is
`a31c298798f69d38f738443815b0ea2112db6c26b3a707a8674cf2d353e499e9`.
It changed through the authorized recovery and required payload/append tests.
Its mandatory sidecar remains
`c9f50d67a748c4c53815caf723fe63cbb4b277e7241ca168eb0e7feeaefad8b8`.

## Ordered namespace proof and NTFS close assessment

`E/cases/namespace/result.json` records six CGD/native and five CryFS scopes,
released only by the original ZFS phase-A and reboot receipts.
`controller-exit.json` links the actual successful controller exit to its raw
SSH dispatch receipt. Every scope proves actual UID/EUID/GID/EGID1300, groups
[1300], stable native mount identity, four rename variants, two unlinks, four
rmdirs, synchronization, absence after normal reopen and protected hashes.

The NTFS final outer close again returned Device busy. The controller preserved
that failed operation, revalidated the same native/core/source identities and
protected hashes, recorded `fstat -f` with no listed consumers, then made one
explicit ordinary CLI retry, which succeeded. No force or provider signal.

The additional matched control used the official installed NTFS-3G 2026.2.25
binary directly, the same CGD partition/options/privilege and qualified native
libraries, and the same CryFS engine directly as UID1300. It required natural
CryFS exit after the same three-cycle namespace/reopen workload. Both the CLI
and direct native case reached `unmount(path, 0) -> EBUSY`; their next normal
closes succeeded. This attributes the refusal to the native close path.

After all ordinary supplements ended, one final read-only `pstat -vn` inspection
captured the native vnode state. Before close there were 42 vnodes, including
referenced directory/parent nodes. The failed unmount reclaimed every non-root
vnode; only the root remained, with USE=1. The next normal close succeeded.
The observed mechanism is native vnode reclamation across close attempts.
Official NetBSD 11 source enables dot-dot caching in perfuse, releases cached
parent references during PUFFS reclaim, and bounds `vflush` to three passes.
Parent-reference/retry exhaustion explains these observations; that last
function-level explanation is a source-based inference, not an injected kernel
trace. No novel kernel fix or automatic product retry was introduced.

The assigned failure assessment is closed under the plan's matched-upstream
benchmark. The native close condition remains explicit: a first ordinary close
can return EBUSY and require a subsequent ordinary close. Required namespace,
reopen-absence, hash and normal mapping-cleanup proofs passed. This does not
claim reliable single-attempt close or remove any prescribed namespace test.
Decisive evidence: `E/validation/ntfs-close-assessment.json`,
`E/cases/ntfs/{cli,native,native-vnodes}.json`, raw ktrace files, vnode snapshots,
and `E/logs/{ntfs-cli-trace,ntfs-native-trace,vflush-cause-source,puffs-root-references}.json`.
Official sources and hashes: `E/manifests/official-source.json`.

Source references:
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/kern/vfs_mount.c
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/fs/puffs/puffs_vfsops.c
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/fs/puffs/puffs_vnops.c
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/lib/libperfuse/perfuse.c
https://man.netbsd.org/pstat.8

The first ordered UFS1 attempt detached CryFS but conservatively rejected an
incomplete process birth identity during natural exit. The retained process-query
implementation explicitly treats that transition as an error. The continuation
verified native mount absence, made a normal CLI close retry, reopened and proved
the same deleted namespace absent and protected hashes unchanged. It then
continued the other five filesystems. Its first failed controller/log and later
successful controller remain separate.

Earlier diagnostic harness guard failures and the direct CryFS clone's
anti-rollback/integrity refusal are also retained. The latter followed reuse of
one filesystem ID with shared local integrity state; the matched direct control
used its own documented local-state directory for the independent clone. No
integrity check was disabled. These setup failures were not counted as passes.

## Ledgers, inventory and retained custody

The tracked `results/netbsd-ledger-corrections.json` now links all eleven ordered
namespace outcomes and the original ZFS receipts into the six corrected ledgers.
Its complete 130-cell ledger is `E/cases/applicability-final.json`. All twelve
original source/package/CLI/engine corrections are preserved. Historical status
counts remain 12 passed, 2 blocked, 56 unavailable, 60 not applicable; these are
applicability cells, not this run's test counts. Settled filesystem support,
CryFS/exFAT publication and ReFUSE writable-mmap/SQLite WAL findings are unchanged.

`E/validation/terminal-inventory.json` authenticates the successful raw
`E/logs/final-inventory-and-cleanup.json`: CGD8/vnd4 idle, no imported pool or
product/provider/test controller, both shutdown hooks absent, usermount=0,
/dev/putter root:wheel0600 with original inode/rdev, kern.sbmax=4194304, empty
core registry and owned plaintext mountpoint directories removed, runner lock
released, work FFS normally unmounted, three base mounts only. Final free space:
work FFS 1,600,444 KiB; root 1,961,956 KiB. No sudoers/package change.

Original NTFS/exFAT image and sidecar hashes remain unchanged. The original ZFS,
its recovered diagnostic clone and the run 02 replacement remain closed with
mandatory parameters/private recovery metadata. Run 03 NTFS/exFAT images and
both NTFS diagnostic clones, logs and per-clone integrity state remain closed
on the work FFS. Passed new UFS1/UFS2/ext4/HAMMER2 images were reclaimed after
identity/hash checks. The passed run 02 HAMMER2 image/sidecar were similarly
reclaimed to provide space; its receipts remain. No failed evidence was erased.
Administrator-controlled code and prior variants remain under the /opt prefix.
This report owns retained evidence; later deliberate evidence cleanup may remove
it. Nothing requires retaining a live mount, mapping, hook or job.

## Commits and checks

- `422e927`: completion-claim retraction.
- `83968a1`, `e346ed2`: original recovery, identity-bound continuation and resume.
- `963d55bb` through `8dbac10`: native NTFS comparisons, setup corrections and
  explicitly last-stage vnode capture; exact variants are in the source manifest.
- `7a59d64`, `f772692`: ordered original-gated supplements and recorded normal
  close continuations.
- `682612b`: six-ledger consolidation with original ZFS and ordered namespace evidence.

Each executable harness variant passed native NetBSD Python compilation before
its committed deployment. Local diff/reference/hash review checked the reports
and ledgers. `E/manifests/source.json` records full commits/hashes; collection
manifests and the final evidence manifest authenticate raw receipts. Original
negative/failed exits remain separate from final successful controller exits.
No kernel injection/debugger campaign was added. The only kernel-memory read
was the final-stage existing pstat vnode inspection described above.
