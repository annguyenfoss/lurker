# DragonFly BSD host finish execution

Branch: `host-finish-20261128-dragonflybsd`. Handoff:
`c8148ab2010aad831da7984e3ccf965fa08d32ae` (all eleven host plans present).
Worktree: `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-dragonflybsd`.
This is an active execution checkpoint, not a completion claim.

Current checkpoint: gocryptfs and CryFS passed representative staged native pilots,
including full payload close/reopen/append and retained busy/signal controls.
CryFS also passed locked-memory/key-owner, namespace, transport and nine close
authority controls. Both engines also passed the eleven-mutation namespace
workload. Cryptomator now has a compiled native provider and actual mounted
file-I/O/normal-close evidence, but its mandatory directory-fsync gate failed.
The ext4-backed gocryptfs pilot passed; ext4-backed CryFS failed with missing
blocks and its attempted normal close remains unconfirmed. UFS1/HAMMER2 backing
cases are running separately. All filesystem task tags remain incomplete.
FUSE is now loaded as an accounted native prerequisite. Actual current jobs and
the pending protected-product-target decision are in the shared DragonFly status.

## Already done

The native LUKS1/VeraCrypt container/device, caller, installed frontend and
representative reboot results remain closed for ext4, UFS1, HAMMER2, NTFS and
exFAT under `8ca1a4e26d5f3701c379bb256382a72b388e2078`. The five pair reports
linked by the host plan retain their original evidence identities. No new native
disk campaign or cut LKL experiment is included here.

## Initial preflight and work begun (historical snapshot)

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
| ext4 | GOCRYPTFS-PORT; CRYFS-BROKER; CRYPTOMATOR-PROVIDER; EXT4-DIRECTORY-QUALIFICATION | Remaining gocryptfs security/product gates; mounted CryFS and native JVM provider; ext4 directory payload/namespace/privacy, close/reopen/append/reboot, installed CLI/helper/desktop |
| UFS1 | DFLY-GOCRYPTFS-PORT; DFLY-DIRECTORY-BROKER; DFLY-CRYFS-CALLER; DFLY-CRYPTOMATOR-PROVIDER; DFLY-UFS1-DIRECTORY-QUALIFICATION | Remaining source/target/startup/failure gates and product admission after gocryptfs ABI/build/pilot pass; mounted CryFS; native JVM/provider; UFS1 product backing cases |
| HAMMER2 | DF-GOCRYPTFS-PORT; DF-CRYFS-CALLER; DF-CRYPTOMATOR-PROVIDER; DF-DIRECTORY-PRODUCT | Remaining gocryptfs security/product cases; mounted CryFS/JVM pilot gates; core/build/package admission; HAMMER2 product backing cases |
| NTFS | NTFS-GOCRYPTFS-PORT; NTFS-CRYFS-BROKER; NTFS-CRYPTOMATOR-PROVIDER; NTFS-DIRECTORY-QUALIFICATION | Remaining engine/broker/provider and product gates; NTFS caller I/O, persistence and installed frontend cases |
| exFAT | GOC-PORT; DIR-BROKER-CLOSE; DIR-EXFAT-QUALIFY | Remaining startup/security/failure gates after gocryptfs native pilot; mounted CryFS/JVM provider; exFAT payload/namespace/privacy/durability and package/frontend cases |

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


## Inherited-FD broker and native persistence pilot

Implemented a DragonFly userspace broker and gocryptfs adopted-FD route, with
held caller-owned source, duplicate flock, permanently dropped worker UID/GID
and groups, foreground relative source I/O, two-phase authentication/INIT
readiness, native process birth and root-protected source/target/FSID correlation.
The broker alone performs native mount and normal unmount. It retains busy or
uncertain sessions and confirms actual owned-worker wait status zero before
close success. A protected native root-peer/caller-authenticated socket supports
close after the original frontend disconnects. These changes are in private
DragonFly sources; no kernel/module code or crypto profile changed.

The initial build at `b23b8d5d8080a17f87a5a58e07c3582df00a4793`, run
`20261128T074949Z-4668e838`, compiled the broker with `-Wall -Wextra -Werror`
and passed five native primitive controls. Staged pilot
`20261128T075436Z-17e8f030`, harness `2e64709b89a5797f60d6ec2934d7a9d104ec408e`,
mounted actual caller UID1300 storage, verified original payload, refused busy
close with EBUSY, served fresh I/O after SIGTERM and closed its first worker with
zero exit. The second mount revealed extra zero padding to 4096-byte boundaries.
The failed receipt/source remain preserved, not relabeled as passing.

The exact original fixture is
`/home/adjutant/.cache/lurker/host-finish-20261128-dragonflybsd/gocryptfs-pilot-805930cf446dee54/`.
A read-only inspection found original byte prefixes intact and lengths
184320/598016/2215936/4096 instead of 184292/597589/2215244/1674. Normal native
unmount returned zero, then native public process metadata proved the owned
worker's zombie status and exit0. Only then was its disconnected paused
supervisor terminated by verified PID/birth. That manual cleanup is not a broker
clean-close pass. Ciphertext hashes and a verified diagnostic copy were retained.
The first metadata diagnostic exposed that native KERN_PROC_PID omits zombies;
the corrected normal KERN_PROC_ALL query uses three MIB components and verifies
the zombie's original parent, UID and microsecond birth. This is public process
metadata, not deep-memory inspection or kernel debugging.

Stock `fuse_vnops.c::fuse_io_callback` sends its full buffer payload but sets
`fuse_write_in.size` to actual EOF bytes. The pinned upstream Go-FUSE parser
forwarded all transport bytes. Commit `f879c97` fixes only DragonFly userspace
marshalling: honor the declared count for contiguous/vectored data and reject
short payloads. The equivalent native protocol control reproduces the failure
against the exact unmodified pinned upstream opcode parser SHA-256
`cd4cb6d8c8d8e4b53aba0ca4137056b10c780744139be7889a546dfe245a27ac`.
Its intentional failed test reports captured4096 versus declared1674. This is
not an upstream native-engine pass: pristine gocryptfs cannot compile here;
the actual baseline is the same native platform adapters with the unchanged
upstream parser, plus the preserved live mounted failure. No kernel change or
new direct-I/O behavior was introduced; stock FOPEN_DIRECT_IO is ignored here.

Run `20261128T080623Z-5cdc2438`, source
`25f814d765b1abd4f57e980eccb8de13a517b650`, reproduced that upstream-parser
failure and then passed **six native controls, zero failures/skips**, and broker
compilation. Engine SHA-256:
`ea62435618061fbfc7058d214846b37cedeea112e1019e4f38af838a750b70cb`;
broker SHA-256:
`6766e11839dab16fde4b89a2dea44acea74d3b7f6ed538c1937558739dd7e2dc`.
The immutable administrator-controlled candidate is
`/usr/local/libexec/lurker-dfly-pilot/gocbroker02/`, with source/hash manifest.
Its first pilot, `20261128T080833Z-f83e1a41`, stopped because the harness assumed
EACCES/EPERM for every foreign operation. Native exclusive create returned EEXIST
with no entry created. The retained fixture was normally closed through the
new authenticated reconnect socket; its worker and broker exited zero.
The next harness proves absence before/after refusal and caller success using
the same name and flags, preserving the actual native errno.

**Representative native engine/broker pilot passed:** run
`20261128T081127Z-dec806e7`, same product source/artifacts, harness
`5e270f96ed4adc5b0366290ce949f681f968eb66`. Actual UID/EUID/GID1300 wrote/synced
all four pinned inputs; normal close/reopen verified their exact bytes before
append and new-file creation; another close/reopen verified all five final
hashes. Busy cwd produced EBUSY without loss of mount/process identity. SIGTERM
retained a serving engine with fresh write/read I/O. Actual UID/EUID/GID65534,
groups[65534], with traversable ancestors, failed list/read/write/create and
control-socket access. Create errno17 had no side effect, while the caller's
identical exclusive create succeeded. The final controller disconnected;
a new root-authenticated connection normally unmounted and confirmed exit0.
All three owned workers and brokers exited zero; no live fixture remains.

Successful fixture:
`/home/adjutant/.cache/lurker/host-finish-20261128-dragonflybsd/gocryptfs-pilot-3238e895598eee32/`.
Final page.txt SHA-256:
`d75cfddb44bc2b7d10676e25e1ff75556e3e81eda9a9543bf838224a0b14a705`;
second.txt:
`762925d808ef8158e2ed9a3a059558dc9aa51a43bd03bc813301de17ff4bbb6f`.
The three PDF hashes remain the pinned originals in the receipt. Private run
results/logs are under `build/20261128T080623Z-5cdc2438/` and
`cases/{20261128T075436Z-17e8f030,20261128T080833Z-f83e1a41,20261128T081127Z-dec806e7}/`.
FUSE was loaded as the existing native prerequisite; the kernel/driver cohort
is unchanged. The old failed candidate and fixtures remain identifiable.

This is HAMMER2-backed staged engine/broker evidence. Remaining gocryptfs gates
include namespace/source/target-swap and relevant startup/failure cases, safe
product mount-target integration, core/CLI/helper/desktop admission, private
packaging/closure/notices, all five actual backing workflows and persistence.
CryFS still needs implemented/proved locked-memory caller confinement and broker
integration. Cryptomator still needs its native provider after the proven JDK/FFM
prerequisite. No assigned tag or host assignment is marked complete.

FreeBSD's shared behavior owner has explicitly approved DragonFly-only admission
and cfg dispatch hunks after the native pilot, preserving FreeBSD managed
lifecycle/provider contracts. The agreement is in its shared status file's
`dependency_responses`; no uncommitted peer overlay was consumed.

## Native pathname-close and CryFS allocator controls

The public native unmount interface accepts a pathname, with no MNT_BYFSID or
descriptor-based equivalent in the matching native headers/source. The ordinary
held-cwd control (`c88ac7db2a7dfddc5a1f23877ab6090dac539192`) opens the mounted
root, checks its native FSID, forks a native helper, closes the parent's duplicate
before a pipe barrier releases the child, then tries `fchdir`, close, and
`unmount(".", 0)`. Build run `20261128T081959Z-d0abd3f9` passed with Werror;
pilot `20261128T082036Z-277c9ef1`, harness
`d4ca63088c40d372a3bd8984bfbe4e554e53969f`, reproduced EBUSY even without an
external busy worker. Its protected-path fallback completed all three normal
closes with worker/broker exit0 and all payload hashes intact. No forced close,
kernel modification or debugger was used. This is a failed alternative close
primitive, not arbitrary user-path safety proof. The receipt is preserved at
`cases/20261128T082036Z-277c9ef1/receipt.json` in private evidence. The user was
asked whether app-managed protected targets are acceptable for the DragonFly
product; that decision remains pending. Independent engine work continues.

CryFS native dummy-key arena source
`1526f1b615fe501e5e2c5b5a1388e7417420e307` passed run
`20261128T083527Z-e3c3a82c` on the unchanged stock host cohort. The control
binary SHA-256 is
`7f3553fad68af26d2d5ad3a13c3c3aba56b4679ca4134962bf5c83c095171b8b`;
only its verified administrator-controlled installed copy was elevated.
Native caller UID/EUID1300 still reproduces `mlock` EPERM1. The candidate
locks/touches an empty guarded, non-core, non-inherited 1MiB arena as root,
permanently drops real/effective/saved UID/GID and supplementary groups to1300,
refuses root regain and permits key allocation only after that drop. Dummy-key
controls prove full-page wipe before reuse, bad-size/double-free refusal,
hard exhaustion without heap fallback, 800 concurrent allocation/release cycles,
live-allocation close refusal, fork refusal before child creation (exit78),
and final unmapping after a locked wipe. All checks passed; the runner's generic
Rust test counter is0 because these are native C assertions, not Rust tests.
Full command identities/logs and control JSON are retained under
`cases/20261128T083527Z-e3c3a82c/`.

This does not yet prove actual CryFS key lifetimes, its complete no-fork path,
confinement or caller-owned mounted I/O. Source review identifies the upstream
`UnswappableAllocator` as the key-storage seam and public libfuse2 channel
construction plus non-unmounting `fuse_destroy` as eligible transport interfaces.
Actual engine integration and live native qualification remain open. No
filesystem task tag or host assignment is marked complete.

The actual pinned CryFS1.0.3 `EncryptionKey`/`Data` classes then passed through
the replacement `UnswappableAllocator` at source
`1023fbd5a4` (full source SHA in receipt), run `20261128T084544Z-c53a0393`.
The native key-control binary SHA-256 is
`c40f9c442c1c4048a3b70fc0be06eb00bf9bba2fd83b59f98f33f88d39fd86f0`.
All key operations occurred after permanent UID/GID1300 drop. Actual upstream
hex decode/encode, shared-copy lifetime, independent take/drop allocations,
wipe after the final owner, actual key-object exhaustion without fallback and
complete release before unmapping passed. The test reuses hash-verified native
cpp-utils/Crypto++ archives from the retained build and links the new allocator
object ahead of the archive. Administrator-controlled native libraries and the
native compiler's `/usr/lib/gcc120` runtime directory were verified and recorded
before executing the installed control.

Earlier run `20261128T083950Z-b4647b18` failed before execution because a harness
include directory shadowed system `time.h`; `-iquote` fixes that lookup. Run
`20261128T084011Z-6ec38bc1` compiled/linked the same final binary but stopped at
the harness's overly strict no-RUNPATH gate. The final gate permits only the
verified native compiler runtime directory. All three receipts and logs remain
under their original `cases/RUN_ID/` paths. These controls establish the actual
key-class seam, not the full CryFS foreground/no-fork, authorized native mount,
confinement or persistent caller-I/O workflow.

## Native CryFS namespace and managed candidate

Stock native null mounts supply stable source/state aliases under protected
session ancestors; no kernel, filesystem driver or encryption primitive was
added. Native control `20261128T085234Z-95ed7966` passed as actual caller1300 and
foreign65534. A mount established from the held source as cwd preserved its
accepted device/inode after the caller renamed/replaced an ancestor. Renaming
the mounted source itself is natively refused with EINVAL22. Caller read/create/
sync passed, foreign directory access failed EACCES, busy cwd refused normal
unmount with EBUSY and retained FSID, then released-worker wait0 and normal
unmount0 completed. Control binary SHA-256:
`8761c31fb60c840ef8c202165ba52675a3eaf942eff9fc8d12888622ac1d1616`.
The first control `20261128T085104Z-f02e5beb` incorrectly expected the mounted
source rename to succeed; its native EINVAL and child exit1 were preserved.
After exact protected-target metadata/process/mount reconciliation, that alias
was normally unmounted0. Failed state `/var/run/ldn-dbPwcoAt` and dummy fixture
remain; manual reconciliation is separate from the corrected control pass.
Both receipts and cleanup evidence are in their original private `cases/` paths.

The CryFS candidate uses the tested prelocked arena and public libfuse2 channel
construction with inherited native FUSE FD. An exact administrator-installed
engine path is embedded in the root broker. Its root bootstrap validates held
source/state and protected zero-permission target metadata, locks empty pages,
permanently drops every UID/GID/group before entering original CryFS main, and
rejects direct unprivileged bootstrap execution (actual exit81). Native null
aliases retain accepted source/state paths. SIGTERM/SIGINT retain the engine;
public `fuse_destroy` disposes the channel without unmounting. Authentication
and actual delivered INIT reply have separate acknowledgements; the broker
correlates native FSID and performs only normal unmount, actual worker wait0
and normal alias teardown. Engine-requested close goes through that same broker.
The existing AES-256-GCM/16384-byte/scrypt profile remains unchanged. The native
regular-file MKNOD adapter uses upstream create/release; other special nodes
are refused. These are source/build statements pending mounted proof.

Build `20261128T090141Z-fc038473` stopped at an incorrect native ABI include name;
the frozen native public source header is `fuse_abi.h`. Build
`20261128T090310Z-51e19dc5` completed the engine link but stopped at broker header
ordering: public process metadata enables kernel structure declarations after
`mount.h` was read. Moving the native null argument header before `sys/user.h`
fixed the userspace compile. Build `20261128T090550Z-1fcb5f89` passed, reusing
that exact engine link after input/archive/header/log/hash verification; the
earlier failed receipt remains unchanged. Default gocryptfs broker compilation
also passed; its earlier qualified staged artifacts were not replaced.

Its first staged mounted attempt `20261128T090641Z-1dcf1646` stopped before FUSE
mount because upstream CLI writes a probe into its mount directory. The
broker-owned target is intentionally root mode0000. Actual worker4574, birth
`1795856802.968128`, exited17 (wait status4352); both native aliases were normally
removed and worker/supervisor were subsequently absent. The raw harness's
earlier live/unknown observation is retained alongside that later reconciliation.
The failed fixture is `cryfs-pilot-3cb573ed13680a6d`, root state
`/var/run/ldf-07feccfc6bf9ed28`, original immutable image `cryfsmanaged01`.

The corrected candidate explicitly verifies the exact root-owned mode0000 target
and omits only its caller write/read probe. Source accessibility and source/target
containment checks remain. Source review also caught an upstream identity-history
hazard: a new session alias must not become the key in `BasedirMetadata`. The
accepted original absolute source is used only as that metadata label; all vault
and local-state I/O still uses held aliases. The pilot verifies one stable
identity-history entry across reopen and complete native alias cleanup.

Final candidate build `20261128T091100Z-53b8d38e`, source
`9e76211d3cff03539496148861d347845e6b5719`, passed native C/C++ Werror compilation,
linking, default-broker compilation and direct-bootstrap refusal. Engine SHA-256
`a3f132ccee91c3bba1b15d2ba29df96d39b8ba3bdb470fc82603dd5f97df2ce6`;
broker `fc11cf844645f5cddc8c9cc9977028d6290391de9b43d4c00b98950ced855333`.
Image `/usr/local/libexec/lurker-dfly-pilot/cryfsmanaged02` was staged with its
source/dependency/hash manifest by `20261128T091212Z-7f43c972`. Its pilot command
then failed argparse before launching an engine; the corrected harness reuses
that same image. `20261128T091236Z-5efe57bf` stopped at the runner's 256MiB tmp
floor before execution. Current mounted retry is `20261128T091531Z-b969e0bf`.
Build/failed-stage receipts remain under their original private run paths.

To preserve resource floors, seven older and ten newly terminal source snapshots
were compressed into persistent native `terminal-run-sources/`, with terminal
state, archive hashes, full restore file inventories and archive/live-content
equality verified before removing only their `/tmp` source copies. Logs,
manifests, native cache artifacts, credentials and fixtures were retained.
Both archival receipts/scripts are in `preflight/terminal-source-archive*.{py,json}`.
The second operation restored `/tmp` free space to579760128 bytes. This is storage
housekeeping, not a lowered gate or an engineering test on the workstation.

CryFS mounted support is not yet claimed here. Cryptomator provider work,
gocryptfs remaining gates, all five backing/product qualifications and installed
package/frontends/persistence remain outstanding, as does the user's protected
product-target decision. No capability score or filesystem tag is marked done.

## CryFS native transport repairs and representative pilot pass

Attempt `20261128T091531Z-b969e0bf` authenticated and created a vault, but native
mount timed out60 before any payload write. The exact previous callback source
from `9e76211d3cff03539496148861d347845e6b5719` then reproduced rejection of the
stock first INIT request: unique0 returned `-EPROTO92`. Matching stock source
zero-initializes its counter and uses fetch-add. The correction tracks INIT
observation separately from its valid zero ID. This is a userspace adapter fix.
The first corrected control also caught the installed FUSE2 protocol19's original
24-byte INIT body versus native protocol28's 64-byte body. The adapter now
preserves those24 bytes and zero-extends the remaining40, delivering an80-byte
reply including the header. Library/kernel bytes were not changed. Native run
`20261128T092500Z-9a9af491` passed exact historical refusal reproduction, delivered
zero-ID/full-body reply/reserved-zero/once-only readiness, duplicate/short/bad
frame refusal and ordinary-reply controls, then compiled the candidate.

Mounted attempt `20261128T092649Z-f3d6f496` actually mounted and passed original
payload write/fsync, foreign65534 denial, identical-name caller creation, busy
EBUSY retention and post-SIGTERM fresh I/O. Normal native unmount returned0,
but worker5519 exited86 (durable wait status22016), correctly preventing clean
close. Its fixture `cryfs-pilot-ec98e6c6c3443825` and state
`/var/run/ldf-02757b45ffa5154f` remain failures. A later public `ps` reconciliation
found the old broker absent and sudo5517 a zombie; disappearance is not a clean
close proof. Root records/raw logs are collected in the original case directory.

The corrected close keeps actual C++ filesystem/key owners through native
DESTROY notification and through natural loop end. A separate inherited private
broker endpoint carries prepare/ack, busy-cancel/ack and post-unmount commit.
The broker sends commit only after its own normal unmount returns0. Missing,
malformed, premature or lost authority retains owners; other loop errors remain
sticky. Native ENOTCONN is recognized as endpoint end, with disposal requiring
that explicit commit. Actual destruction follows once, before final arena wipe/
unmapping and worker exit. Nine real native pipe/thread dummy-authority cases
passed, including cancel/reprepare/commit, no disposal before commit, unexpected
error, missing commit, authority EOF, early channel end, duplicate begin,
cancel without begin, bad token and commit without begin.

Build `20261128T093840Z-49cbd7a1` passed those controls and compilation. Attempt
`20261128T094117Z-14cb6829` then exposed a native descriptor assumption and fast
exit identity race before authentication: native pipe endpoints report O_RDWR2,
not O_RDONLY0. The bounded public metadata probe and actual pipe flags are in
`preflight/native-descriptor-facts.json`. The bootstrap now accepts a readable
FIFO, including native duplex endpoints; the same check is exercised by the
nine authority cases. A pre-exec pipe barrier captures the live child's native
birth/parent before release; bounded KERN_PROC_ALL handles native PID-query zombie
omission. No process memory, debugger or kernel alteration was used.

**Representative CryFS native pilot passed:** build
`20261128T094904Z-d70f264f`, source
`83673cab0411e7eac1469d0b255013e2d7813f84`, and pilot
`20261128T095040Z-ffd8d011`, harness
`8e7666501fe32602e99e3370935f080219dedd84`. Immutable administrator image:
`/usr/local/libexec/lurker-dfly-pilot/cryfsmanaged05`.
Engine SHA-256:
`944aefb7061eadd555b45ac32e45e1d5c2ed77819b9c05d0ce75e2ab8f4b415d`;
broker SHA-256:
`d249a4423cad38e2b538833e6885ede54528252b4a9fc9ea8373578866135b0b`.
All three actual mounts completed with caller1300 I/O and workers5960/5996/6014,
captured native births and zero supervisor/worker exits. Original four hashes
survived normal close/reopen, append/new-file creation survived another normal
close/reopen, and all five final hashes matched the common payload. Actual
foreign65534 list/read/write/create/control refusals and same-name caller success
passed. Busy close canceled its prepare and retained FSID/process; SIGTERM
retained fresh serving I/O. Disconnected stdin followed by authenticated
reconnected close passed. All six successful source/state aliases were normally
removed. Native ENOTCONN57 was observed after prepare; each engine log records
commit before the actual C++ filesystem-stop event. Final arena destruction and
process exit0 prove the ordinary key owners had been released, rather than
ignoring an outstanding-key error. Stable original-source identity metadata
remained one unchanged entry across all three sessions.

Successful fixture:
`/home/adjutant/.cache/lurker/host-finish-20261128-dragonflybsd/cryfs-pilot-a6a560deab12eae2/`.
The page.txt and second.txt final hashes are the same common final hashes recorded
for gocryptfs above; all three PDF hashes are unchanged. Full native build/control
and case receipts are in their original private `build/RUN_ID/` and `cases/RUN_ID/`
directories. Credentials are retained only in their private native fixtures.
Failed image02/03/04 states preserve six accounted null source/state aliases;
there is no plaintext FUSE mount left from those failures. Their unknown/nonzero
exit outcomes are not relabeled as successful closes.

This qualifies a HAMMER2-backed staged engine/broker pilot, not installed Lurker
support. Remaining work includes startup/security/failure cases, all five actual
backing/product workflows, package/closure/notices, CLI/helper/desktop and affected
persistence. Cryptomator still needs its genuine native provider. Product target
policy remains pending with the user. Every filesystem tag remains incomplete.

## Cryptomator native FUSE3 prerequisite and JVM ABI gates

Installed FUSE3 3.18.3 originally refused its public custom-I/O API with
`ENOTSUP45`. Run `20261128T100145Z-831c4415` compiled the native probe and
captured that structured negative plus the library diagnostic. Its initial
collector failed to parse diagnostic-prefixed JSON; source `9d82100` preserves
both and parses exactly one structured record. No mount occurred.

The official DPorts input is pinned at
`40ee064a7f3a03b897130a8193a16feb67684934`, with no local source patches.
Upstream source is
https://github.com/libfuse/libfuse/releases/download/fuse-3.18.3/fuse-3.18.3.tar.gz
(SHA-256 `bcd19582c5e30f7fe45dd86a5540e998590aa01903afc7ebcbeea6c8ac5421ee`,
2579900 bytes). A recorded maintenance operation installed only Meson1.12.0,1;
FUSE2/FUSE3 bytes remained unchanged. Source
`7c9ca95997c17d2f6e72a9ef68fd9f006d420e0e`, build
`20261128T102203Z-84676c10`, built the same upstream3.18.3 with documented
`enable-custom-io=true`, release/shared, examples/tests disabled, two Ninja jobs,
all as UID1300. The original probe then failed its raw-EOF loop-zero assumption;
that failure and its original incomplete receipt are retained.

Without rebuilding that library, corrected controls at source
`6751c43533861dc53c64173d60a8e0315661a22d`, run
`20261128T102838Z-9196a2b5`, verified archive/library/build-log hashes and passed
both EOF cases as UID/EUID1300. Native INIT unique0/minor28 is accepted; delivered
reply has body64/minor45. All callback userdata/FD checks, once-only destroy and
owned-FD closure passed. Raw EOF yields `-EIO5`; mapping to the library's device
end indication `ENODEV` yields0, even with no mount. Zero loop exit therefore
remains insufficient authority to dispose an actual mounted session.
Library SHA-256:
`a30396db0245531d84f34cef681fb670f9cdb628a029bf00b227e2eba27b2a71`.

Package preparation first encountered pkg's unavailable builtin zstd compressor,
then an unexpanded port `%%VERSION%%` token. Both failed receipts are retained;
using documented xz and expanding the pinned version corrected those harness
issues. Successful source `f1bbf01e43853667bce7ff4d00d886eb511ad047`, run
`20261128T103119Z-927445ad`, produced the external host package
`fusefs-libs3-3.18.3_1.pkg`, SHA-256
`8ac258a02610e712db2a9a29fdbbddc7a568c8a7324dfda5544f4e567b82dfe7`.
It contains the eleven official payload paths plus three upstream license texts,
root/wheel ownership, and no scripts. The unchanged installed package was archived
for rollback, SHA-256
`161318f2695e4374306b5224cdc7ddc645801effa02137730a00ee1ac71e02ed`.

Maintenance source `7c0de9037f2a38c06c274940dabed5d68367cfc0`, run
`20261128T103429Z-20311278`, installed only that external package revision under
the exclusive runner lock. Candidate and rollback data were copied and rehashed
under root-controlled
`/usr/local/share/lurker-dragonfly-host-finish-20261128-fuse3/` before the trusted
system pkg tool ran with old/new scripts suppressed. Native ldconfig followed;
package checksums, every payload hash/owner/ancestry and the sole inventory delta
were verified. The ordinary login-user installed public-API control then passed.
FUSE2 SHA-256 remains
`3e792a8ccbc99e7722b79a98fd9076b8745cccb4d544ca496ba8d0a562a84eb5`;
stock kernel/module and existing CryFS/gocryptfs artifacts were not rebuilt.
FUSE3 remains an external prerequisite, outside the private app runtime.

Native jFUSE memory gates at source
`6a1a0e39a820715d5142ba662e4906d9ca690cb4`, run
`20261128T103321Z-d03d792f`, passed **92 fields, 30 callbacks, three native
strings, three errno cases, zero failures** using actual native JDK25. The schema
omits absent DragonFly birth-time/FreeBSD mount-owner/BYFSID interfaces. Its C
compiler derives all consumed dimensions, offsets, widths and signatures, with
native sixteen-bit mode_t. Java requires actual OS name DragonFlyBSD, with no OS
spoof. Native DSYNC maps to the stronger existing O_SYNC flag. Prior attempts
stopped before compilation at the /var/tmp2GiB floor, then at absent O_DSYNC;
both are preserved. Work moved to spacious owned home storage without lowering
any floor. ABI profile SHA-256:
`1fa9ad591ea88e85fe2dfc81cf5b8b5360146efef613bd28dd352dab221d4027`.

Collected receipts and referenced logs are in private `build/RUN_ID/` directories;
original host paths are retained in each receipt. These are native prerequisite,
ABI and callback passes only. Actual Cryptomator provider/lifecycle/mounted pilot,
all five backing/product qualifications, private closure/notices, CLI/helper/
desktop, relevant failure and persistence gates remain incomplete. The protected
product-target user decision is still pending; no filesystem task or score is
marked complete.

## Actual native Cryptomator platform and first mounted result

The caller-only public FUSE3 bridge at source
`6616a78fa261020c2656a18b3c4480c36e0cc3e8`, run
`20261128T104334Z-1f6f119a`, passed actual native socket callbacks and ten real
pipe/thread authority cases. It verifies native INIT unique0/full64 delivery
before readiness, rejects duplicate/short/bad frames and malformed replies, and
refuses disposal on raw EOF, unexpected errors, missing/early/invalid authority
and premature destroy. Busy cancel/reprepare/commit passed. Bridge SHA-256:
`4912b187150acae82354c4389e425c2281d39c9cc2f053fc979e6308f77195e8`.
An earlier collector stopped after the successful callbacks because it counted
the native endpoint diagnostic as a second result; correction retains that event
separately. Its retry stopped at the /tmp floor before execution. Operation004
archived ten terminal snapshots with verified restore inventories and restored
/tmp free space to576991232 bytes. The successful retry reused the source;
all artifacts/logs/fixtures remain. Thirty-seven terminal snapshots are archived
across operations001–004; exact historical9e source is still retained.

Source `3ce7eb5693987179907557aeb42da7ea5b905a6d`, run
`20261128T104608Z-fa4cdbf8`, passed eleven native Java/Maven/jlink stages. It builds
a genuine DragonFly jFUSE module from verified0.7.3 wrappers and native generated
layouts, registers the native FUSE-NIO5.1.0 provider, and reuses unchanged locked
CryptoFS2.8.0/dependency jars. Native builder selection, actual plain-filesystem
FileStore factory, unmounted callback-arena close and private runtime/version
controls passed. FSYNC is registered; upstream FSYNCDIR is absent. The provider
retains startup attempts, FUSE handles and callback arenas; ordinary adapter
DESTROY merely records notification. Actual adapter/CryptoFS disposal follows
explicit native broker close proof and natural loop completion. There is no
fuse_exit, native unmount call, finally-close on failure or JVM shutdown hook in
the DragonFly pilot. Original platform-independent product entry points have
not been admitted or changed by this source.

Staging source `d5c28210f217d9dd4d739a9797329a29667313d5`, run
`20261128T104927Z-7c986325`, compiled all three DragonFly broker variants and
staged the exact Java image under
`/usr/local/libexec/lurker-dfly-pilot/cryptomator01`. The Cryptomator variant
permanently drops real/effective/saved credentials and supplementary groups
before executing the JVM launcher. It shares the checked native null aliases,
FD ownership, native INIT/FSID readiness and prepare/cancel/post-unmount commit
with the CryFS broker. Existing qualified Go/CryFS images were not replaced.
The63068160-byte image archive is root-controlled before extraction; all
installed member bytes, ownership and ancestry were verified. Archive SHA-256:
`ec04b0886e018d5f54434d989fa62cc0382b6649ac572a3e4e95887f47eb17b2`.
Broker SHA-256:
`5e84cebe26b8a9c6aade8e230597bbb56c66464b259c1455632ab25066e2f946`;
launcher SHA-256:
`e0b6b382ec338456c1c5d29a3e449c6a8e13c8fb491278d02c2233a0d2440766`.
The complete Java/runtime/source inventories remain in the platform receipt and
installed manifest; no host FUSE library is bundled in the image.

**The strict mounted pilot failed and remains failed.** Harness
`90a2b91e14f9b6d53aeeb9623c668bb21d3eeec9`, run `20261128T105105Z-859e1d93`, created an
actual CryptoFS vault and mounted through the native broker. Worker7869 had
captured birth1795863069.253813, parent7868, actual UID1300; native FSID was
[480116622,12], with nonce source
`/var/run/ldf-1fcf1e3a72c3a0d9/fuse`. The four original payload files were written
and file-fsynced, then the reviewed harness failed directory fsync with native
ENOSYS78. The original failed fixture/receipt is preserved at
`/home/adjutant/.cache/lurker/host-finish-20261128-dragonflybsd/cryptomator-pilot-7ff5c61af9314cee/`.

Separate diagnosis source `bc978f80352a87892aa082d4f6478c37791af863`, run
`20261128T105418Z-c0db6fa1`, proved all four original hashes intact and repeated
file fsync0 as UID1300. Plaintext payload/root directory fsync both return78;
the actual native HAMMER2 source directory fsync returns0. The ordinary unchanged
ReadWriteAdapter/ReadOnlyAdapter sources and registered-operation probe identify
the missing upstream FSYNCDIR callback; no success stub was added. Pinned source:
https://github.com/cryptomator/fuse-nio-adapter/blob/5.1.0/src/main/java/org/cryptomator/frontend/fuse/ReadWriteAdapter.java

The diagnosis then authenticated a reconnected close to the same original broker.
Its normal native unmount returned0; engine log records native ENOTCONN57 with
prepare1, then explicit close-authority commit, then CryptoFS closed. Durable
`worker-exit.json` records PID7869/wait_status0. Plaintext mount and both native
aliases are absent. Original failed receipt hash was verified unchanged. This
is a partial file-payload and normal-close control, not the required complete
reopen/append pilot, installed Lurker product pass or directory-durability pass.

A second async user decision is pending: retain the mandatory directory-fsync
gate, or allow this documented upstream limitation. No requirement has been
relaxed while awaiting an answer. The earlier protected product-target decision
also remains pending. Independent gocryptfs/CryFS backing qualification continues;
all filesystem tasks and Cryptomator full qualification remain incomplete.

## Namespace and backing-container checkpoint

Source `3008a84b8f1d9dd0cb76796958a166ba1691af2e`, native run
`20261128T110936Z-068bd3a5`, passed both complete namespace-enabled staged pilots.
Fixtures are `gocryptfs-pilot-5a099b0574c75bef` and
`cryfs-pilot-511fd4ce9c2a276e`. Each performed the unchanged reviewed namespace
harness's eleven mutations, verified protected payload hashes, and proved the
mutation directory absent after both inner reopens. Full payload write/reopen/
append/final-five verification, real caller/foreign controls, busy refusal,
SIGTERM serving, reconnected normal close and three worker/broker exit0 results
passed for each engine. These reused the exact qualified gocbroker02 and
cryfsmanaged05 images; this is not Lurker product admission.

Native namespace identity uses held FD/path inode and device, source/type, plus
the full signed native FSID from cached getfsstat(MNT_NOWAIT). Stock DragonFly
vfs_syscalls.c deliberately redacts statfs/fstatfs FSIDs for the login user;
zero FSID was not a filesystem reply. The first source3f5f18a attempt failed
before engine launch due to a harness stream variable, then source5c678c4 failed
argparse on a negative FSID. Source108c8a9's recovery refused the redacted FSID
before mutations. Sourcec2626dd corrected that guard; recovery run
`20261128T110536Z-b5f28a66` passed eleven mutations and normal close0 on the exact
original failed gocryptfs fixture. Original failed receipts remain failed.

The backing controller uses unchanged administrator-installed disk candidate
`8ca1a4e26d5f3701c379bb256382a72b388e2078`, CLI SHA-256
`9d6fb4e4a24ab192ec7dfcb8a3720035969517276c312354f4b0f622d6e3e93b`,
only to provision directory backing storage. It verifies the exact filesystem
superblock, native provider, root-private registry and caller-owned mode0700
backing root without changing its permissions to manufacture a pass. Native disk
qualification remains closed. Inner engine and outer backing reopen are separate
required cases.

First backing run `20261128T111138Z-51f54a33` created/mounted ext4 successfully,
then failed before engine launch when the test credential's chmod returned
EPERM1. Direct metadata showed UID/GID1300, not root ownership. Source
`8e5738d04d62224be1abd523e3790a6288e9de7b` creates private credentials and backing
keys atomically with O_EXCL/mode0600 plus fsync; it does not chmod existing files.
Resume run `20261128T112310Z-9ab34900` authenticated the exact retained disk
session and completed the ext4-backed gocryptfs three-mount pilot with all
payload/namespace/privacy/busy/signal/close checks. Fixture:
`/tmp/lhfb-o8wfh45l/gocryptfs-pilot-08e9aea29fc18f7a`.
Its successful receipt is preserved separately. Outer backing close/reopen is
still outstanding, so this is not a full ext4 backing qualification.

The same run's CryFS fixture
`/tmp/lhfb-o8wfh45l/cryfs-pilot-b84f689615dc4e05` authenticated and mounted as
UID1300, then failed bitcoin.pdf verification with repeated LeafHandle.cpp:29
`loaded != none` / `Leaf not found` errors. No namespace or reopen pass is
claimed for it. Root state `/var/run/ldf-e85f559514ea0de1`, worker9026
birth1795865008.008975, parent broker9025 and sudo9024 remain accounted. The outer
ext4 target is `/tmp/lhfb-o8wfh45l`, session8803-1795864399985867254-0,
/dev/vn4 plus metadata /dev/vn5 and mapped
`/dev/mapper/lurker_luks1_8803_1795864399985867254_0`. Original source image/key
remain under the first backing run's private ext4 directory.

Diagnosis run `20261128T113543Z-c0274e9e` failed copying the cipher store because
readdir/lstat listed a block whose open returned ENOENT. Revised source
`ebb21d914846f48f7f1c85a20326eec8a125e970`, run
`20261128T113815Z-996d0159`, preserved a321912832-byte encrypted backing copy;
before/copied/after SHA-256 all equal
`82c450788bc8708066514fbb6ce2cbe281186fcef378f54fa4b71fea4612ff04`.
This proves an observed stable byte copy, not a clean filesystem or quiescent
engine. Cipher-store traversal failed again; local-state copy verified equal.
The actual frozen CryFS OnDiskBlockStore2.cpp contains storeDurably's temporary
file fsync, new-block hard link/unlink, replacement rename and parent fsync.
An independent dummy publication comparison as real UID1300 passed all128
operations on HAMMER2 but failed the first new-block link/unlink/fsync/read on
ext4. Follow-up read-only observation found destination block-00 still listed,
lstat inode237/nlink2/size16414, while open returned ENOENT. The external
fuse-ext2 source already requests single-threaded operation; adding -s would not
explain or fix this observation. No kernel or filesystem-driver patch was made,
and a specific upstream cause is not yet demonstrated.

The original CryFS broker's ordinary close RPC timed out with EAGAIN35. At the
last process inventory broker9025 was waiting in native unmount (trwait, later
vinvalbu); engine9026 was alive, and no worker-exit.json was recorded. The
plaintext mount disappearing from mount output is insufficient proof of completed
unmount. Both source/state null aliases and the outer ext4 mount remain. Two
read-only ls probes9277/9283 also waited in vfs_busy and are accounted; no force
cleanup, repair or arbitrary signal was used. This failed fixture must remain
separate from future successful tests.

An additional original-underlay-FD close control compiled at source
`1f607450a9a75825e91452eac9a06aadaeb8f678`, run
`20261128T114912Z-f9cb9434`, with unchanged qualified gocryptfs bytes. Broker
SHA-256 `721ca1eed2e29b31563f766c72b3c0f3ce3fa64e6458e3837faa65fcede212b0`.
Exact staging/harness source `6657fd6b25204e6f83eba33c9e5be8945afe41ab`, run
`20261128T114952Z-913a4aab`, passed the full pilot only through its explicitly
protected pathname fallback. Every underlay-fchdir/unmount-dot attempt returned
EBUSY16, including nonbusy closes. Stock sys_fchdir traverses an existing mount
when the held directory became a mountpoint. This control therefore does not
resolve the pending product-target policy decision.

Source `3417e2a736e6b84d0f09b38e1ee135083bd95c24` permits a separately verified
retained registry baseline, leaving the failed ext4 case untouched while testing
new containers. Native Python syntax passed. An initial dispatch
`20261128T115222Z-f886acbf` correctly refused the still-owned source-archive lock;
no case ran. After verified archive completion and lock release, run
`20261128T115239Z-1b28439c` started UFS1 then HAMMER2 backing cases. Results are
pending; neither is claimed passed here. Operation006 archived seven more
terminal source snapshots with full restore-inventory equality, bringing the
total to53; artifacts/logs/fixtures remain and the historical zero-INIT regression
snapshot is still retained. Floors were not lowered.

New collected metadata/logs and their hashes are indexed at private
`manifests/directory-backing-namespace-checkpoint.json`; original host paths are
included. Every filesystem still needs installed CLI/helper/Slint validation,
private closure/notices, remaining startup/security/failure cases, applicable
device backing, affected persistence/reboot and truthful product admission.
Cryptomator directory fsync and protected-target decisions remain unanswered.
No deep-memory/kernel-injection debugging is queued at this checkpoint.
