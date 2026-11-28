# DragonFly BSD host finish execution

Branch: `host-finish-20261128-dragonflybsd`. Handoff:
`c8148ab2010aad831da7984e3ccf965fa08d32ae` (all eleven host plans present).
Worktree: `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-dragonflybsd`.
This is an active execution checkpoint, not a completion claim.

## Already done

The native LUKS1/VeraCrypt container/device, caller, installed frontend and
representative reboot results remain closed for ext4, UFS1, HAMMER2, NTFS and
exFAT under `8ca1a4e26d5f3701c379bb256382a72b388e2078`. The five pair reports
linked by the host plan retain their original evidence identities. No new native
disk campaign or cut LKL experiment is included here.

## Work completed in this run

Claimed the host through the shared atomic claim and inspected the canonical
index before creating the isolated worktree. Canonical unrelated WIP is preserved.
SSH as UID 1300 and `sudo -n` both work. Current kernel is stock
`e17b9176-DEVELOPMENT`, DragonFly 6.5, boot `1795847076.868399450`.
There are no active engine/compiler/controller jobs, encrypted mappings or vnode
attachments. `/var/run/lurker-bsd` is empty; FUSE is not loaded.

The ordinary work disk was unmounted after reboot. Reconciled the libvirt domain
attachment, serial `lurker-fresh-dragonfly-lkl-work`, 8 GiB geometry, HAMMER2
partition and prior preparation record, then mounted existing
`/dev/vbd1s1@LKLWORK` at its original path. No formatting or partition change.
The second partition and existing failed fixtures are preserved.
RAM is 4 GiB, swap about 5 GiB unused; free storage is about 11.5 GiB on `/`,
1.5 GiB on `/build`, 1.4 GiB on the work disk and 974 MiB on `/tmp`.
Existing Go 1.26.11, Rust 1.98.1 and Python 3.12.16 are available.

Imported the exact retained 22-file Go-FUSE and five-file gocryptfs draft into
tracked build-only patches. Added a native recipe that verifies original source
manifests, copies sources, applies/formats adapters and compiles without mounting.
Native execution and repairs follow this committed checkpoint.

First build dispatch `20261128T072813Z-d9033205`, source
`3f7b382e0bf65744acab37a3d1224f3924c762cb`, stopped at the resource gate before
copying/compiling: runner `/tmp` had 987,148,288 bytes, below the 1 GiB floor.
Moved adapter build outputs to the existing persistent native cache (about
11.5 GiB free); the safety floor remains unchanged. Failed result is retained
under `build/20261128T072813Z-d9033205/` in the private evidence root.

Private evidence root (canonical repository):
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/dragonflybsd/`.
Preflight logs: `preflight/read-only-inventory.log`, `inventory-followup.log`,
`disk-toolchain.log`, `work-storage-restored.log`. The first inventory used an
incorrect dmsetup path; the follow-up resolved it through root's normal PATH.
The unsupported `diskinfo -v` observation is retained; GPT/native header and
libvirt geometry supplied the disk check instead.

## Task-to-case ledger and still remaining

All directory cases use caller UID 1300 and actual unrelated-user denial. Backing
filesystems are not inner filesystems. Container backing precedes any applicable
disposable device backing. Every route requires an engine pilot before the five
backing cases; ABI or compilation evidence does not qualify mounted I/O.

| Filesystem | Assigned tags | Required evidence still outstanding |
| --- | --- | --- |
| ext4 | GOCRYPTFS-PORT; CRYFS-BROKER; CRYPTOMATOR-PROVIDER; EXT4-DIRECTORY-QUALIFICATION | Three safe engine pilots; ext4 directory payload/namespace/privacy, close/reopen/append/reboot, installed CLI/helper/desktop |
| UFS1 | DFLY-GOCRYPTFS-PORT; DFLY-DIRECTORY-BROKER; DFLY-CRYFS-CALLER; DFLY-CRYPTOMATOR-PROVIDER; DFLY-UFS1-DIRECTORY-QUALIFICATION | Native userspace compilation/ABI, trusted broker and checked lifecycle; caller-safe CryFS; native JVM/provider; UFS1 product backing cases |
| HAMMER2 | DF-GOCRYPTFS-PORT; DF-CRYFS-CALLER; DF-CRYPTOMATOR-PROVIDER; DF-DIRECTORY-PRODUCT | Engine and broker implementations/pilots; core/build/package admission; HAMMER2 product backing cases |
| NTFS | NTFS-GOCRYPTFS-PORT; NTFS-CRYFS-BROKER; NTFS-CRYPTOMATOR-PROVIDER; NTFS-DIRECTORY-QUALIFICATION | Native userspace engine/broker/provider; NTFS caller I/O, persistence and installed frontend cases |
| exFAT | GOC-PORT; DIR-BROKER-CLOSE; DIR-EXFAT-QUALIFY | Compile/ABI, authorized FD transport and checked lifecycle; exFAT payload/namespace/privacy/durability and package/frontend cases |

Shared pilot cases: native ABI/syscall semantics; held source/target/state and
caller ownership; FUSE FD ownership and INIT/native-FSID readiness; actual
process birth; normal/busy/signal/failed-close retention; wrong credentials,
duplicate/alias and overwrite protection. CryFS additionally requires native
locked-memory lifetime/wipe/exhaustion and permanent caller drop without fork.
Cryptomator requires native FUSE/JVM ABI, suitable runtime and managed close.

Each admitted engine then needs pinned payload write/sync, namespace operations,
normal close/reopen/verify, append/new file, another normal close/reopen and all
five final hashes on each assigned backing filesystem. Freeze exact package,
closure/notices/trusted paths, installed CLI/helper/desktop and relevant remote
workspace/native checks before claiming delivery.

No required item is marked done by the imported draft. No capability finding or
score changes. No deep-memory/kernel-injection operation is currently queued.
The host claim and preparation runner lock remain owned by this execution;
the work disk is intentional storage with the next action being native build.

Native compile attempt `20261128T072847Z-3e8c3d1c`, source
`e380faa1413c06040c568a303e312dbddcb99c00`, failed after applying and formatting
all draft files. Native errors identified missing seek/futimens/readlinkat/stat
adapters and xattr wrappers. The follow-up uses standard seek origin, x/sys's
native syscall constants, native signed Mknod argument and explicit stat fields.
Unavailable xattrs return EOPNOTSUPP; listxattr now propagates that failure rather
than silently reporting an empty supported list. No transport is enabled.
Exact failure and result are retained under `build/20261128T072847Z-3e8c3d1c/`.

## Native userspace compile milestone

Run `20261128T073502Z-012728c3`, full source
`dfd33f62e0f6abcab3787484f04f93f20bc80cb6`, passed native gocryptfs compilation,
version execution, an exact repeat of ABI002's C result and **4 native controls
passed, 0 failed, 0 skipped**. The runner's Rust count remains zero because this
recipe executes Go controls, not Rust tests. Engine SHA-256:
`9128388b42c5616579553ca1f31f6930f0330a6fba66c9f9aeb139f46d636105`.
Native cache result:
`/home/adjutant/.cache/lurker/remote-test/native/16cdb3750552fcc59f96/adapters-20261128T073502Z-012728c3-dragonflybsd/result.json`
(the collected private result records the authoritative command paths).
Collected result and all command logs are under the same run ID in the private
`build/` evidence directory. Published patches are formatted from those effective
native source bytes; this changes whitespace only after native gofmt.

Earlier attempts remain recorded: `20261128T073138Z-b370e309` exposed the legacy
Go stat block-size width; `20261128T073305Z-964645b3` exposed another missing
seek-origin constant; `20261128T073353Z-dde99bff` compiled the engine and passed
three controls but failed its timestamp expectation. Equivalent native libc
subsequently reproduced HAMMER2's shared atime/mtime and microsecond precision:
`[1700000002,987654000,1700000002,987654000]`. This is a native backing limitation,
not evidence of distinct nanosecond timestamps. UTIME_OMIT and the Go stat
conversion match native libc. Native fixtures were cleaned by the Go/C controls.

This advances all five gocryptfs port tags through compilation/native primitive
controls only. Trusted broker/transport, INIT/FSID readiness, mounted engine
lifecycle, all five backing matrices and installed product/package/frontend
validation remain outstanding. No directory engine is admitted.

The official configured package catalog now lists JDK 25+ and Maven; the older
JDK prerequisite gap is being tested in an owned maintenance window. Only the
JDK/Maven dependency closure is selected, preserving the qualified native
FUSE/kernel/filesystem tools. The initial dry-run selected both headless/full
JDKs, so actual installation selects only `openjdk25` plus `maven39`.
The 1 GiB build/cache safety floor was preserved throughout.

The subsequent parser control also passed. Run
`20261128T073951Z-eafa68b8`, source
`03ab67133f6dec3d794d6cc83da34557d27f32c7`, compiled the formatted patch inputs
and passed **5 native controls, 0 failed, 0 skipped**, including the real Go-FUSE
request parser with a 16-byte native INIT body and exactly 64 reply bytes with
zero native reserved fields. Engine SHA-256:
`0d24c5665ccae9413ca38d48ac3d0ea4e95c15055ddf18b1f196f3eae746bfcc`.
Result and every command log are collected under `build/20261128T073951Z-eafa68b8/`.
Its remote result is under native cache key `1cf71995d3bcdc82051a`, directory
`adapters-20261128T073951Z-eafa68b8-dragonflybsd`. This remains memory/syscall
and protocol parsing evidence; no FUSE device was opened or mount created.

JDK maintenance finished with exit zero: official
`openjdk25-25.0.5.1+2.f.1`, `maven39-3.9.16` and 23 prerequisites installed;
no existing package was upgraded. Native kernel and FUSE2 hashes still match
the qualified cohort. No reboot was needed. The first final inventory assumed
the wrong FUSE3 soname `.3`; the package actually installs `.4`. That failed
inventory left its owned lock intact; runner `20261128T073920Z-323a2850`
correctly refused to run. Follow-up reconciled/released only our maintenance
lock and retained both observations.

Run `20261128T073933Z-991527c4`, same source `03ab67133f6dec3d794d6cc83da34557d27f32c7`,
then passed native Java execution, `jlink`, Java-25 source compilation and the
FFM native libc `getuid()` downcall as UID 1300. The JVM identifies its actual
OS as `DragonFlyBSD`, architecture `amd64`, runtime `25.0.5.1+2-freebsd-1`.
No OS property override or loader override was used. The JDK package's version
suffix reflects its Ports lineage. This proves runtime/build/FFM feasibility,
not a Cryptomator provider or mounted product. Collected result/logs:
`validation/20261128T073933Z-991527c4/`; remote native cache key
`df2b58793fb8c31d9654`, `jdk-prerequisites/result.json`.

All dispatched runners are terminal and their locks released. The exclusive
shared host claim remains with this execution. Only the restored work-storage
mount is added; there are still no directory-engine mounts or product sessions.
The next retained engineering gates are the trusted broker, safe CryFS locked
memory/caller lifecycle and native Cryptomator FUSE provider, followed by their
representative pilots and the five backing/product/package matrices.
