# DragonFly BSD host finish execution

## Main integration — 2026-11-29

The user authorized push, merge and branch/worktree retirement. Merge
`4f96a71689f22b5fbfe8a43eef23c66d1571d7f3` preserves all 242 host-branch
commits without squashing. Shared admission, helper capability and packaging
conflicts retain both main's FreeBSD/macOS behavior and DragonFly integration.

Native DragonFly run `20261129T123353Z-4c99c397` passed workspace check,
149 Rust tests with zero failures/five ignored, and 145 packaging/builder
controls. Validation commit `06c28038fc28c667c5aacb2407af92e46ce9320f` and the
merge have the identical tree `e1d4024d550e07dcb108b020d0b4523b33063323`.
The first recipe requested unavailable FreeBSD-only fixtures; the second caught
two stale desktop unit fixtures, corrected before the passing run. All attempts
and logs remain under the off-host evidence root's `git-handoff-20261129/`.
These are merged-source checks; installed qualification below retains its
original `932ef51` package identity.

Before worktree removal, all 686 untracked/ignored files (4,075,018,736 regular
bytes) were moved into the canonical checkout with hashes and modes verified.
The inventory is `target/worktree-handoffs/host-finish-20261128-dragonflybsd/preservation.json`
in the canonical repository. No destination collision occurred. Unrelated
Arch Linux, NetBSD and OpenBSD working changes were preserved separately.

## Final result — 2026-11-29

**FINISHED in the agreed CLI/helper scope.** Installed source `932ef51` passed
120 CLI checks, nine helper cycles, 69 failure/recovery assertions and ordinary
reboot with 15 matching payload hashes. Five-backing qualification reuses valid
earlier Go/Cryptomator results and final installed CryFS results; original
candidates and the successfully resumed exFAT panic case stay distinct. Scratch
umount passed; no FUSE mounts, backend workers, vnode leases or crypto mappings
remain. Package SHA-256:
`f0ba826af3601faf99ad50feeabc642fa5e1cfb3c87c3a8e30a695a4dfa2b6d3`.
Full audit/evidence index and unresolved OS risks:
`../DRAGONFLY_REMAINING_20261129.md`. Older checkpoints below are historical.

## Installed acceptance and recovered OS panic — 2026-11-29

The installed `932ef51` package passed **120 CLI checks** (20 explicit + 20 Auto
per directory engine), zero failed/skipped, plus three helper payload/normal-close
cycles per engine. Receipts include actual `/usr/local` package manifests and
engine hashes. Off-host summary: `final-acceptance-932ef51/checkpoint.json`.

The final static-Boost CryFS artifact then passed UFS1, ext4 and NTFS plain backing
helper cycles and outer detach/reattach verification. exFAT completed write, append
and two normal closes; its third mount was interrupted by an OS panic. The VM
console showed HAMMER2 I/O error 5 followed by assertion `dio->bp == NULL` in
`_hammer2_io_getblk`, `hammer2_io.c:254`. No storage-exhaustion test was active;
last root free space was 3,731 MiB. The hypervisor reported no block-device error.
The panic stack establishes the kernel failure, not an encryption-engine cause.

The four-disk state was preserved by an atomic external libvirt snapshot before
resetting the panicked VM. New boot seconds: `1795952254`. Disk serial/PCI/size
were rechecked; the same plain HAMMER2 scratch remounted and installed package
checksums passed again. No kernel/driver patch, sysctl workaround or filesystem
repair was applied. Panic image, XML/disk identities and incident facts are under
`vm-diagnosis/final-package-interruption-20261129/`. The original interrupted
exFAT receipts remain unpassed; a separate resume is verifying the retained
vault's five post-append hashes and normal/outer closes. This reset is recovery
from failure, not the outstanding ordinary reboot-persistence qualification.

## Final native package installed — 2026-11-29

Product source `932ef5111396a51d5471ea8d01df163eec006c5d` built all three
release binaries successfully. Full staging passed its source, notice and ELF
dependency audit. Native wrapper commit `420450c88e08587c4c245c34722078e451910d89`
created and verified the 1,209-entry package. SHA-256:
`f0ba826af3601faf99ad50feeabc642fa5e1cfb3c87c3a8e30a695a4dfa2b6d3`.
Selected backends are gocryptfs, CryFS, Cryptomator, LUKS1 and VeraCrypt.
Administrator-owned installation replaced the earlier Go-only directory package;
all 1,187 regular payload hashes and 21 legal symlinks, pkg checksum/dependency
checks, CLI help and helper capabilities passed. A verified package copy is
retained off-host at `final-package-932ef51/lurker-0.1.0.pkg`.

Packaging exposed host Boost DSOs with RPATH `.`. The audit was not relaxed and
OS libraries were not modified. The CryFS builder now uses FindBoost's documented
component-library cache overrides to select the installed static Boost archives,
recording their hashes and retaining the package license. Only three executables
were relinked; no source recompilation or crypto/allocator change was made.
The new engine is `6078d3e540d9f8c891112b994041121e378c9542a2682c8438ebe652f107f47d`.
Native component/source/ELF validation and all 23 builder tests passed. The native
wrapper also needed to accept literal `$` in four ordinary jextract-generated
Java source names; all seven wrapper tests and actual package byte verification
passed. Original preflight/provenance/staging/wrapper failures remain preserved.

Installed CLI/helper acceptance is running. The new CryFS linked artifact still
needs installed backing checks; interruption/recovery, representative device
reboot and final resource accounting remain open. Earlier development-prefix
passes retain their original engine identities. GUI and encrypted-outer tests
remain excluded. Evidence: `final-source-932ef51/`, `final-package-932ef51/`,
`cryfs-static-boost-20261129/`, and guest `final-package-932ef51-002/install-result.json`.

## Cryptomator UTF-8 CLI and five-backing checkpoint — 2026-11-29

Launcher commit `c18271d1d640543923cf850b05cc4866b5213c52` selects the
installed `en_US.UTF-8` locale. A matched Unicode-path initialization control
failed under C and passed under UTF-8. No JAR or crypto/key behavior changed.
Native builder tests passed 10/10. The trusted development prefix
`/usr/local/libexec/lurker-directory-all-utf8-20261129` passed **20 explicit +
20 Auto CLI checks**, zero failed/skipped. Rust inputs remain the tested
`8244bf4`; the wrapper and source README are the only changed component files.

Cryptomator also passed shared-helper create, write/append/verify and three
normal close cycles on each existing plain UFS1, ext4, NTFS and exFAT image.
Each then passed payload verification and normal close after outer unmount,
vnode detach, reattach and remount. Existing CryFS vaults were preserved.
Together with the HAMMER2 device CLI/helper evidence, normal lifecycle coverage
now includes all five backing filesystems. This is development-prefix evidence,
not final installed-package, interruption/recovery or reboot qualification.
All four outer image mounts/vnodes closed; checkpoint found zero FUSE mounts.
The plain HAMMER2 scratch remains intentionally mounted.

Exact-source component/runtime/notices validation passed against `c18271d`;
component manifest SHA-256 is
`9d906d0ce3fec5a334c137ded66835ec46f00a301242f5900799d259b77ecbdd`.
Receipts: `cryptomator-package-20261129/utf8-cli-four-backings-checkpoint.json`
and `final-source-c18271d/cryptomator-staging-result.json` under the existing
off-host DragonFly evidence root. Final native product build is in progress.
Root free space recovered to approximately 4 GiB after ordinary bulkfree.
Recovery/interruption, representative reboot and final installed acceptance stay
open; GUI and encrypted-outer tests stay excluded.

> Current disposition — the user resumed original work after VM recovery.
> The latest 2026-11-29 assessment at the beginning of
> `../DRAGONFLY_REMAINING_20261129.md` supersedes historical present-tense status
> below. The VM is healthy. The user excludes the observed OS full-disk stall
> and kernel repair from Lurker scope. The incident-only gocryptfs guard was
> reversed and validated in `45d99d8`; installed restoration is recorded in
> `d9538a3`. The final result at the beginning of this file records completion.
> CryFS fixes 1 and 2 remain; allocator/bootstrap 3 remains excluded.

Branch: `host-finish-20261128-dragonflybsd`. Handoff:
`c8148ab2010aad831da7984e3ccf965fa08d32ae` (all eleven host plans present).
Worktree: `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-dragonflybsd`.
This is an active execution checkpoint, not a completion claim.

Historical opening checkpoint follows. Its retained-fix source was
`9fdaf7e56f88347ab407f9c7460edc566e89c988`.
It keeps the ordinary CryFS exclusive-block publication patch and separate
180-second DragonFly startup allowance. The upstream allocator remains unchanged;
custom arena/bootstrap 3 and connected broker/provider framework remain archived.
Platform admission for all three directory engines is still off. The detailed
remaining-work plan separates partial integration from not-started installed,
device and reboot tests, and accounts for all 20 original tags.

The native disk assignment remains complete for all five filesystems. Previous
baseline workspace134/0/5 ignored and builder19/0 results remain historical unit
coverage. Retained-fix native validation is recorded in the latest section.
Old CryFS failures, two outer backing mounts, mappings and aliases remain retained
and accounted. No kernel patch was installed.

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

## Task-to-case ledger and still remaining (historical checkpoint)

This table records the earlier scope correction. Its partial statuses are
superseded by the final result and completion audit at the beginning of the
remaining-work plan.

Updated after the 2026-11-29 user OS-scope clarification. This table supersedes the original pilot-era tag
assessments. Full current evidence/constraints are at the beginning of the
remaining-work plan. Archived allocator/provider experiments do not qualify
active routes. Two narrowly scoped port tags are done; the other eighteen tags
remain partial. Device and directory reboot cases remain unstarted as accepted
qualification, even where their parent tag has earlier development passes.

All directory cases use caller UID 1300 and actual unrelated-user denial. Backing
filesystems are not inner filesystems. Container backing precedes any applicable
disposable device backing. Every route requires an engine pilot before the five
backing cases; ABI or compilation evidence does not qualify mounted I/O.

Assessment terms: **Done** means the exact bounded tag has its required work
and decisive native evidence; **Partial** means relevant implementation/evidence
exists but the tag's acceptance is unfinished; **Undone** means the named product
or filesystem qualification has not been exercised. A shared engine prototype
does not count as a filesystem-specific installed product pass.

| Filesystem | Exact assigned tag | Assessment | Completed evidence / unfinished acceptance |
| --- | --- | --- | --- |
| ext4 | GOCRYPTFS-PORT | Partial | Ordinary port, shared core/helper, target-identity retest and normal close passed for recorded builds. Remaining assigned product/recovery qualification is unfinished; the OS full-disk stall is outside Lurker scope. |
| ext4 | CRYFS-BROKER | Partial | Retained publication/startup fixes and clean engine build passed. UID1300 mlock fails EPERM; no proven eligible caller/mount/product route. Allocator-dependent pilots are excluded. |
| ext4 | CRYPTOMATOR-PROVIDER | Partial | Native SDK and isolated unmounted binding controls exist; experiment is dormant. Qualified mounting, fsync, safe disposal, integration and packaging remain. |
| ext4 | EXT4-DIRECTORY-QUALIFICATION | Partial | Go development backing passed 24 checks with normal close/reopen and final hashes. Installed candidate, eligible other engines, applicable device/reboot and remaining failure cases are unqualified. |
| UFS1 | DFLY-GOCRYPTFS-PORT | Done | Bounded native draft review, formatting/build and compile/marshalling repair completed. Product lifecycle/admission remains separate. |
| UFS1 | DFLY-DIRECTORY-BROKER | Partial | Identity/held-parent correction, owned recovery close, shared core/helper and ordinary lifecycle passed. Remaining worker/control-loss and installed-candidate cases are unfinished; the incident-only guard is being reversed. |
| UFS1 | DFLY-CRYFS-CALLER | Partial | Clean engine and retained fixes built; the caller mlock constraint remains. Eligible UFS1 startup, close, persistence and product qualification have not passed. |
| UFS1 | DFLY-CRYPTOMATOR-PROVIDER | Partial | JDK/native SDK and unmounted callbacks passed; no qualified active provider. Mounted fsync/lifecycle/persistence, integration and delivery remain. |
| UFS1 | DFLY-UFS1-DIRECTORY-QUALIFICATION | Partial | Go development backing passed 24 checks. The OS full-disk incident is excluded from Lurker scope; installed/device/reboot and eligible other-engine cases remain. |
| HAMMER2 | DF-GOCRYPTFS-PORT | Partial | Ordinary port and core/helper lifecycle integrated/tested under recorded identities. Final installed-candidate and retained Lurker failure/recovery qualification remain. |
| HAMMER2 | DF-CRYFS-CALLER | Partial | Publication/startup fixes retained; upstream allocator unchanged. No eligible caller-locking/mount route; old allocator-dependent passes remain historical only. |
| HAMMER2 | DF-CRYPTOMATOR-PROVIDER | Partial | SDK and dormant binding experiment supply bounded ABI evidence. Actual provider/lifecycle/fsync, product integration and runtime delivery remain unqualified. |
| HAMMER2 | DF-DIRECTORY-PRODUCT | Partial | Go development backing 24 checks, earlier installed CLI 40 checks/helper three cycles/recovery 32 assertions, packaging and real installed window passed in their recorded scopes. Final admitted candidate, desktop storage workflow, other engines, device/reboot and affected failures remain. |
| NTFS | NTFS-GOCRYPTFS-PORT | Partial | Shared ordinary port/core/helper and NTFS development backing passed. Final installed qualification remains unfinished; the incident-only guard is being reversed. |
| NTFS | NTFS-CRYFS-BROKER | Partial | Shared clean engine/fixes exist. Proven caller/mount route and eligible NTFS mounted/product qualification remain missing. |
| NTFS | NTFS-CRYPTOMATOR-PROVIDER | Partial | Shared SDK/native controls exist, with no admitted provider or installed DragonFly runtime. NTFS qualification remains unperformed. |
| NTFS | NTFS-DIRECTORY-QUALIFICATION | Partial | Go development backing passed 24 checks. Installed final candidate, eligible CryFS/Cryptomator, applicable devices/reboot and affected recovery remain unqualified. |
| exFAT | GOC-PORT | Done | Bounded native port review, formatting/build and pure ABI controls completed. Filesystem/product qualification remains separate. |
| exFAT | DIR-BROKER-CLOSE | Partial | Ordinary Go checked target/normal/busy/signal close and shared core/helper passed. Remaining product/recovery qualification stays open; OS full-disk repair is excluded. |
| exFAT | DIR-EXFAT-QUALIFY | Partial | Go development backing passed 24 checks with final hashes. Installed final candidate, eligible other engines, applicable devices/reboot and remaining failures are unqualified. |

Shared pilot cases: native ABI/syscall semantics; held source/target/state and
caller ownership; FUSE FD ownership and INIT/native-FSID readiness; actual
process birth; normal/busy/signal/failed-close retention; wrong credentials,
duplicate/alias and overwrite protection. CryFS additionally requires a proven
upstream/native caller route that preserves locked key material and caller-owned
I/O; the custom bootstrap remains excluded.
Cryptomator requires native FUSE/JVM ABI, suitable runtime and managed close.

Each admitted engine then needs pinned payload write/sync, namespace operations,
normal close/reopen/verify, append/new file, another normal close/reopen and all
five final hashes on each assigned backing filesystem. Freeze exact package,
closure/notices/trusted paths, installed CLI/helper/desktop and relevant remote
workspace/native checks before claiming delivery.

The imported draft alone marked nothing done; the completed native port/build
evidence now closes the two narrowly scoped port tags listed above. No capability
finding or score changes. No deep-memory/kernel-injection operation is queued.
The host claim remains owned; current runner/resource state is recorded in the
assessment below and shared coordination file.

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

## Task assessment against source a2b144b

This assessment reread the complete host assignment and qualification benchmark,
compared the branch against the handoff, inspected the admission/build/staging
code, and checked native receipts rather than relying on earlier running labels.
The audited engineering source is
`a2b144bc727f53cbd2309b64cccb6c71009c5221`. No engineering test was dispatched
for this assessment. Existing run `20261128T124949Z-54646409` had finished passed
when inspected; its earlier running label is superseded. The native boot remains
`1795847076.868399450`, stock6.5/e17b9176, with no kernel patch installed.

### Completed bounded work and evidence keys

- **E1 — Native Go port/build and representative transport:** the retained27
  source files were reviewed, pinned, adapted, formatted and built natively.
  Actual syscall/stat/time/dirent and wire controls pass. Build source
  `25f814d765b1abd4f57e980eccb8de13a517b650`, run
  `20261128T080623Z-5cdc2438`, passed six native controls after separately
  reproducing the pinned parser's WRITE-padding failure. Staged pilot
  `20261128T081127Z-dec806e7` passed original payload/reopen/append/final five
  hashes, caller/foreign controls, busy refusal, SIGTERM serving and reconnected
  normal close. Namespace run `20261128T110936Z-068bd3a5` additionally passed
  eleven actual mutations and worker exit0. The engine/source identities are
  frozen above. This completes the exact build-only DFLY-GOCRYPTFS-PORT and
  GOC-PORT tags, not the broader integration tags.
- **E2 — CryFS memory/caller and representative engine proof:** arena run
  `20261128T083527Z-e3c3a82c` and actual upstream key-owner run
  `20261128T084544Z-c53a0393` passed locking/wipe/lifetime/exhaustion/concurrency,
  permanent credential drop and no-fork controls. Actual engine build source
  `83673cab0411e7eac1469d0b255013e2d7813f84`, pilot
  `20261128T095040Z-ffd8d011`, passed three HAMMER2-backed mounts with payload,
  privacy, busy/cancel, signal, reconnect, key-owner disposal and real exit0.
  Namespace run110936 passed all eleven mutations and absence after reopen.
  These completed components must not be described as still source-only or
  root-only; the wider CryFS task remains incomplete for the failures below.
- **E3 — Native Cryptomator prerequisite/provider components:** actual JDK25,
  Maven and FFM execution passed. The external FUSE3 package was built from the
  unchanged pinned release with its documented custom-I/O option and installed
  with rollback metadata; FUSE remains external. Run
  `20261128T103321Z-d03d792f` passed92 field,30 callback,3 string and3 errno ABI
  checks. Runs `20261128T104334Z-1f6f119a` and
  `20261128T104608Z-fa4cdbf8` passed native transport/authority controls and eleven
  platform/provider/runtime build stages. Actual mounted run
  `20261128T105105Z-859e1d93` **failed** mandatory directory fsync ENOSYS78.
  Diagnosis `20261128T105418Z-c0db6fa1` verified four original hashes/file fsync,
  repeated the directory failure, and separately proved normal unmount, explicit
  commit, CryptoFS disposal and worker wait0. Full reopen/append, live busy,
  namespace, persistence and product qualification are not established.
- **E4 — Actual backing cases:** ext4 run
  `20261128T112310Z-9ab34900` passed the Go three-mount pilot on the exact
  encrypted backing and failed CryFS payload verification. UFS1 run
  `20261128T115239Z-1b28439c` passed Go fixture9e5f4b9d7ff0f8e8, including eleven
  mutations, both inner reopens, final five hashes and all three exits0. CryFS
  fixture44afd00855590607 exceeded the broker's45-second authentication window;
  it later remained alive waiting for native FUSE, while the broker retained the
  no-mount state. This establishes an observed startup failure, not yet its exact
  timing cause. The batch stopped there: it never created the HAMMER2 case.
  Neither ext4 nor UFS1 outer-backing close/reopen completed. No Cryptomator case
  ran on either, and no NTFS/exFAT directory backing case ran.
- **E5 — Held target/close remains partial:** native null-filesystem run
  `20261128T120316Z-8b178eda` passed held-cwd publication across prepublication
  ancestor replacement; actual caller mounted-root rename/overwrite/removal
  refusal; postpublication ancestor replacement; busy retention; and parent-
  relative normal unmount0. The prior two failed dummy controls were separately
  matched by source inode/exact FSIDs and normally unmounted in run
  `20261128T120540Z-9c63a073`; that does not relabel their failed receipts. Actual
  FUSE run `20261128T121100Z-6d4fa12c` passed payload/namespace/privacy, busy
  refusal and SIGTERM serving, then failed the identity guard after ancestor
  rename. Native cached mount names followed that rename. Correction
  `a2b144bc727f53cbd2309b64cccb6c71009c5221` binds the held parent's actual FSID
  to the cached source entry and updates the harness expectation, but it has
  **not been compiled or mounted-tested**. The original failed live fixture is
  still retained; its normal close remains outstanding. The earlier unmount-dot
  experiments returned EBUSY and only their protected-path fallbacks closed.
- **E6 — CryFS publication diagnosis and candidate class fix:** committed native
  comparison run `20261128T124949Z-54646409`, harness source
  `0cac16eb858b4a61b757740280682a7e1bebb9cf`, completed all six expected cases.
  The unchanged pinned upstream OnDiskBlockStore2.cpp passed on both HAMMER2 and
  ext4. The currently staged hard-link durability variant passed on HAMMER2 and
  reproduced an unreadable new block on ext4 (expected exit42). The candidate
  exclusive-create variant passed on both, including collision/no-clobber,
  replacement with old FD held, and short-write/EIO preservation/cleanup checks.
  Its effective unit SHA-256 is
  `67599a4204864d163a0863c83eb7fb537f2b4d50392fe7ad8aa81adfa2515368`;
  control executable SHA-256 is
  `5e390c9dcd8287c89f3880a12c2a580854450a0dc54003ea04e563cfa3e4c778`.
  This comparison isolates a failure in the current durability publication path
  under the recorded native transport. It is an actual class-level upstream
  comparison, **not** an unchanged complete upstream CryFS engine run or a full
  corrected engine pass. The exclusive-create patch is used only by
  blockstore-control.py; build-managed.py does not yet integrate it.
- **E7 — Product admission/delivery is undone:** branch diff from handoff changes
  only the report and native/folder DragonFly prototypes/recipes. There are no
  new changes in crates/, apps/, shared scripts/, README or LLM directives.
  folder.rs and model.rs still exclude DragonFly for these directory backends;
  stage-unix.py still excludes them in its ALLOW table; build-cryptomator.py
  still admits only Linux/Darwin, and shared folder builders lack the DragonFly
  port dispatch. Preliminary trusted images/private Java runtime and dependency
  inventories exist, but there is no final installed Lurker directory package,
  complete private closure/notices validation or CLI/helper/Slint pass. No new
  product workspace check/test result exists. Those checks become required with
  the pending shared Rust/product integration; old disk-package tests cannot
  substitute for them. The FreeBSD owner already agreed to the bounded future
  DragonFly-only admission/cfg hunks; lack of that agreement is not a blocker.

The completed preflight, isolation, ownership and maintenance work is also real:
exact boot/tool/source/package identities, native ABI inputs, host claim/runner
locks, approved JDK/Maven/Meson additions, external FUSE3 feature build and
administrator-controlled pilot staging. These are prerequisites and component
proofs, not product acceptance. Sixty terminal source snapshots have verified
restore archives across operations001–007; logs/artifacts/failed fixtures remain.

### Work not yet completed

1. Complete and natively retest the final target identity/normal-close route;
   reconcile and separately normally close the failed FUSE fixture where possible.
   Do not infer safe arbitrary-target support from the passing null-mount control.
2. Integrate the class-level CryFS publication correction into a complete native
   engine and repeat its affected representative/backing/lifecycle cases. Resolve
   UFS1 startup from measured evidence; increasing a timeout is not yet a proved fix.
   Preserve the original ext4 failure and its unconfirmed close.
3. Resolve Cryptomator's mandatory directory-fsync requirement and complete its
   real mounted lifecycle/payload/namespace/persistence pilot. No limitation waiver
   has been accepted. The protected-target question likewise has no accepted
   answer; a complete native held-parent route could remove that need, but has
   not yet been proved.
4. Finish all five backing-container qualifications, including outer close/reopen
   and verification, then applicable disposable device backing and affected
   orderly reboot persistence. Inner vault reopen alone does not close this item.
5. Complete affected startup, wrong-credential, duplicate/alias, overwrite and
   failure/recovery coverage. Existing nine/ten authority controls and busy/signal
   pilots are useful completed subsets, not blanket coverage of every scenario.
6. Implement shared core/helper capability and lifecycle integration, coordinated
   builders/stagers and product documentation, freeze one coherent package,
   qualify private dependencies/notices, and run installed CLI plus internal
   helper and Slint desktop paths. Run the required native workspace checks for
   that actual product source.
7. Finish evidence/report consolidation and final resource disposition. The old
   ext4/CryFS unmount remains blocked, the UFS1 startup state remains retained,
   and the failed parent-target FUSE engine remains live. Final jobs/mounts/
   mappings/aliases/workers inventory therefore is not a finished-state handback.

No added kernel/debugger campaign, new filesystem/backend, or native-disk
requalification is implied by these remaining items. The old native LUKS1/
VeraCrypt container/device/frontends/reboot work remains closed exactly as the
plan directs. No genuine deep-memory/kernel-injection operation is queued.

### Evidence consolidation for this assessment

The private index is
`target/goal-validation/host-finish-20261128/dragonflybsd/validation/task-assessment-a2b144b/manifest.json`
under the canonical checkout. It contains119 collected native metadata/log files
with original absolute host paths and SHA-256 values, including the latest
blockstore, UFS1, held-target controls and failed actual FUSE case. Older decisive
Go/CryFS/provider receipts remain in the report's original build/case directories;
`manifests/directory-backing-namespace-checkpoint.json` indexes the previously
collected namespace/ext4 metadata. The source assertions for E7 were checked
against this branch, not inferred from another host or from the pilot binaries.

## Resumed implementation: held-parent close and full-engine repairs

The explicit remaining-work request resumes implementation after the task
assessment. Preflight found the same stock kernel and boot1795847076.868399450,
no active runner, the exact two retained outer backing sessions and the recorded
failed workers/aliases. The stuck ext4 close was not forced or treated as clean.

- Go correction a2b144b compiled at source
  `13897050dbcf34c9d7c0927c0ed5dfe519946438`, native run
  `20261128T141834Z-2560cd3c`. Broker SHA256
  `ee12a6e059fe4dceb3e5bd235cf85855a3b242330a62025e409aa1eea5a61c5d`;
  unchanged qualified engine SHA256
  `ea62435618061fbfc7058d214846b37cedeea112e1019e4f38af838a750b70cb`.
- Recovery/pilot source `b0e4c14120f37bc0f3ce5ff4c5d0e221b36179fb`, run
  `20261128T142017Z-dbf4b801`, passed. Original fixture9fb48bad902972d9 was
  matched to its exact installed manifest, caller worker/parent and mounted-root
  identity. Only its two known empty caller-owned decoys were removed and its
  ancestor restored. The original broker then proved held-parent normal unmount,
  closed, and durably recorded worker10454 wait0. Its original failed receipt
  remains byte-identical. Separate recovery evidence is beneath that fixture's
  `recovery-20261128T142017Z-dbf4b801-dragonflybsd/result.json`.
- New immutable image `gocbrokerparent02` passed full native pilot
  fixture35c43f8e3fc1b2bb: payload, eleven namespace mutations, caller/foreign,
  busy refusal and signal serving, actual caller mounted-root rename/overwrite/
  removal refusal, ancestor replacement with decoy, both inner reopens/append,
  final five hashes and reconnect. All three normal closes used the held parent;
  one busy refusal was retained; there was no pathname fallback. This closes the
  prior target-identity regression and old failed Go session, while product
  integration and arbitrary product-target admission still remain separate work.
- CryFS source `c1dd7dcafc2b15c4eceb24710f8c1ef31d7e5850`, run
  `20261128T142107Z-47705f60`, built the complete engine with the exclusive-create
  translation unit linked ahead of the verified static archives. Effective unit
  hash67599a42 matches the passed class control. Engine SHA256
  `94579000afd30e9a88318dcf3583e127e164ca4fab52155bf4ca3428b1530a3a`;
  broker SHA256
  `c156db85277d3f890525a62837993cf3ea5bed643125617e945f9d4df3edd3de`.
  This is a complete build, not yet a mounted repair pass.
- Its frozen full-engine pilot run `20261128T142519Z-11369040`, harness971bccb,
  failed the existing45-second authentication deadline on representative HAMMER2,
  before the ext4 stage began. Fixturec483a904b49a3c6b, state
  `/var/run/ldf-502a8206f8f48c92`, worker11428 birth1795875929.012862 and
  broker11427 remain retained with two source/state aliases and no plaintext
  mount. The later log reached Mounting filesystem and worker waited for FUSE;
  that is not successful startup or close. No old failure receipt was relabeled.
- Commit56495a2 adds monotonic authentication timing and a bounded180-second
  CryFS startup phase; other lifecycle acknowledgment budgets remain45 seconds.
  The harness observes the full bounded startup. This is a measured candidate
  for the startup failure, not an asserted proved cause/fix. The unchanged full
  engine can be reused with a new immutable broker image07.
- Commit6463f9a implements a Cryptomator FSYNCDIR candidate with held native
  directory channels, public CryptoFS `getCiphertextPath`, and actual
  `FileChannel.force(true)`. Invalid/released handles and I/O failures are
  returned, and outstanding handles prevent disposal. CryptoFS remains unchanged.
  Native CryptoFS mapping/rename/force controls and mounted lifecycle/persistence
  are still required. No directory-fsync requirement was waived.

Seven more terminal source snapshots were archived and their complete restore
inventories verified in operation008 before deleting only those source trees.
Sixty-seven terminal snapshots are now archived. Logs, artifacts and fixtures
remain. `/tmp` free space recovered to538865664 bytes without lowering floors.
No kernel patch, deep-memory inspection or kernel injection was performed.

### Full corrected CryFS native/backing pilot passed

Source `f18a68a3660d97dc63e107a966fd555dbaadbf5f`, native run
`20261128T142823Z-92a3dc15`, passed all three mounted stages using immutable
`/usr/local/libexec/lurker-dfly-pilot/cryfsmanaged07`. The engine remains exactly
`94579000afd30e9a88318dcf3583e127e164ca4fab52155bf4ca3428b1530a3a`
from complete build c1dd7dc. Broker SHA256 is
`9c89bf3eaf9e9acf797a5c874c9faac3406f93f37e8a506fe6578f2de052c874`,
built at56495a2 in run `20261128T142723Z-5ce09e96` with verified reuse of all
unchanged engine inputs, logs, archive hashes and effective translation units.

| Actual backing | Fixture | Authentication milliseconds for three mounts | Result |
| --- | --- | --- | --- |
| Native HAMMER2 home | `cryfs-pilot-42b3fa34a1ded43b` | 37056,16287,54767 | Full pilot passed |
| Retained encrypted ext4 backing | `/tmp/lhfb-o8wfh45l/cryfs-pilot-2380d7764e90e796` | 43255,57225,53260 | Full pilot passed |
| Retained encrypted UFS1 backing | `/tmp/lhfb-3xwpqo2p/cryfs-pilot-d548de620c858d66` | 34700,50435,49148 | Full pilot passed |

Every case passed actual write/file and directory sync, eleven namespace
mutations, caller/foreign controls, busy-close cancellation, SIGTERM serving,
normal close, reopen/append/new file, final five hashes, reconnect and all three
owned-worker exits0. Successful plaintext and source/state alias mounts were
removed normally. The measured valid50–57-second authentication stages exceed
the former45-second deadline. The180-second startup budget resolves this observed
startup constraint on the qualified workload while preserving all short close
acknowledgment budgets and never publishing readiness without authentication,
actual INIT and native FSID. The initial failed UFS1 receipt remains failed;
these are new successful cases with new fixtures and exact artifact identities.

This completes integration of the class-level publication repair into the full
engine and requalifies representative, ext4 and UFS1 inner lifecycle/normal close.
Outer ext4/UFS1 backing close/reopen is still pending; these old outer sessions
also contain separately retained failed CryFS sessions, so no new outer-close
claim is made. Original ext4 and startup failures remain accounted, not forced
away. Shared product integration, packaging and installed frontends remain open.

The Go shared builder now has native DragonFly dispatch, the exact qualified
Go-FUSE pin/patch, the without_openssl profile and the existing dependency-notice
workflow (e04bc98). This new delivery build has not yet been executed. The native
Cryptomator directory-sync/provider build is the next dispatched validation;
there is no Cryptomator mounted repair pass at this checkpoint.

### Shared Go builder, caller-chosen targets and Cryptomator lifecycle

Shared Go build source `1d26850af9df18f4ac42d84defc5989f2168f522`, native run
`20261128T143754Z-f28e4907`, passed19 builder regression tests and produced
engine SHA256 `7ef5fbcaf0213e9c83f7866cd4eb4c136fd031dcda5bc6bb4036afb70e0fd072`
through scripts/build-folder-backends.py. Its manifest records the same exact
upstream engine/Go-FUSE pins and reviewed patches, native Go1.26.11 target,
module identities, Go-runtime and dependency notices. Output is under native
cache `b5de0a2bb8681c35dddd/shared-folder-output`. This is shared delivery-build
proof; the full Lurker package remains unbuilt.

Caller-target broker source938754b compiled all three engine variants in native
run `20261128T144316Z-2dc29333`. The Go broker SHA256 is
`fc08088a32e24daf961ca8b2835c6088b3e1889f948f1ed63fc42bc511f375c4`,
staged with that shared-builder engine as immutable `gocproducttarget01`.
It accepts an existing private caller-owned empty directory, holds its exact
parent/underlay without metadata changes, rejects a distinct underlying mount,
uses held-cwd native publication and held-parent normal close, and supplies no
pathname fallback. Managed variants also compile with busy-cancel behavior,
but their caller-target mounted qualification is still pending.

First run `20261128T144704Z-92efbbac` passed actual target refusal controls and
payload on `/tmp/ldfp-qsca5cyd/a/view`, then the namespace guard refused its new
path outside the old protected pilot namespace (exit77; zero namespace actions).
That harness failure is preserved in fixture11cad8c6ac4211f7. Correction ca44a73
admits only the additional owned `/tmp/ldfp-*` target family to the caller-only
native guard, retaining all held-root, native FSID/source/type checks. Run
`20261128T144949Z-8d082735` separately verified its original payload, normally
closed the exact old broker/worker13255 wait0, and proved its original target
underlay metadata unchanged. The original failed receipt remains unchanged.
The same run then passed full new fixturee46f802225aabf23: three caller-chosen
mounts, three pre-acquisition nonempty/symlink/source-as-target refusals, eleven
namespace actions, foreign denial through all traversable ancestors, busy/signal,
actual target/ancestor replacement, both reopens/append/final hashes, reconnect,
three held-parent normal closes and unchanged underlay identity/UID/GID/mode
for every mount. There was no fallback. This proves a caller-chosen native
broker target route; installed core/helper/CLI/Slint integration remains open.

Cryptomator native build `20261128T143618Z-a521d396` compiled its actual provider
and private runtime, then failed only compilation of the new named-module test
because of javac module flags. Fix0e78e6b supplies its compile-time annotation
module and explicit cryptolib read edge. Native build
`20261128T143925Z-5ec1a4c2` passed actual CryptoFS/native directory-force,
held-across-rename, invalid/released handle and live-handle-close controls.
Mounted run `20261128T144151Z-77f84b10` then passed actual payload+directory sync
and all eleven namespace actions, but **failed unrelated-user list denial**.
Fixturec9047958ccec3eb6/state750abcdec21a27b7 was retained. Recovery
`20261128T144631Z-f97ee804` proved the original four hashes, repeated directory
sync0, normal unmount/explicit commit/CryptoFS close and worker13035 wait0,
with plaintext/source/state aliases absent. Its privacy failure remains failed.
The first recovery dispatch144518 stopped at the unchanged256MiB `/tmp` floor;
no recovery action ran. Eight terminal snapshots were restore-verified and
archived in operation009, recovering537767936 bytes;75 source snapshots are
now archived, with logs/artifacts/fixtures retained.

Repair22ae06e uses libFUSE3's documented `umask=077` mount option. This masks
only group/other bits in served attributes, preserving stored metadata and owner
bits; there is no harness chmod of a vault or mounted root. Native build
`20261128T144756Z-4bec290b`, source2cb3706, passed. Full mounted run
`20261128T145043Z-f0ff2884`, source
`955a4cb1510a199a5273a445d8e51429168c979b`, passed immutable `cryptomator03`,
fixture0d75be9e7c890526: real directory sync, payload, eleven namespace mutations,
actual caller/foreign controls, busy/cancel, SIGTERM serving, normal close,
reopen/append, final five hashes, reconnect and all three exits0. Original
ciphertext entry UID/GID/modes were compared before/after and remain unchanged.
No fsync/privacy requirement was waived. Platform source is
`2cb3706a6ac32c2876e342acd820bc5b008ced1a`; broker SHA256
`027194d5811769cef6acd11cd733fa4c6cc5b7422f5309e3783a79446f5a115a`,
launcher SHA256
`1503c92dfb9f4670019cfecb2980aeae9feffcb6424908897b73975d24083bdc`,
unchanged native bridge SHA256
`4912b187150acae82354c4389e425c2281d39c9cc2f053fc979e6308f77195e8`.

All three shared engines now have passing full representative pilots. Frozen
source b7be5ca dispatches run `20261128T145357Z-662c23fb` for new encrypted
ext4/UFS1/HAMMER2/NTFS/exFAT backing containers, all three engines and outer
close/reopen. It explicitly accounts for both old retained backing sessions
without closing or modifying them. This run is in progress; no backing batch
pass is claimed yet. Devices, affected reboot, shared Rust/helper integration,
complete private package/notices, installed CLI/Slint and remaining failure/
recovery coverage are still open.

Collected resumed-repair receipts are indexed under canonical ignored evidence
`validation/resumed-native-repairs/manifest.json` (33 files at this checkpoint),
with exact native paths and per-file hashes. No kernel change or queued deep
inspection/debugger operation was introduced.

### Four encrypted backings passed; exFAT harness correction and native core validation

Run `20261128T145357Z-662c23fb`, source
`b7be5ca04ffdafdad8cba6a537f43e7307d0965e`, completed ext4, UFS1, HAMMER2
and NTFS. For each backing all three exact staged engines passed create,
caller/foreign checks, payload and eleven namespace operations, busy/signal,
three normal closes, reopen/append/final hashes and authenticated reconnect.
The encrypted outer backing then closed, reopened with its actual requested
superblock/native identity, all three vaults verified again, and finally closed.
These are twelve engine/backing container cases; they remain staged native
workflow proof, not installed Lurker product, device or reboot qualification.
The two older failed encrypted outer sessions were unchanged throughout.

The same run failed before the first exFAT engine worker: Go initialization
returned0, then the harness attempted a symlink on exFAT and got native ENOSYS78.
There was no plaintext worker/session in failed fixture9e433d0a92533bc5.
Its receipt and the still-mounted outer exFAT backing at `/tmp/lhfb-dv93b92g`
are preserved. Source b505338 moves only the symlink-refusal control to owned
native `/tmp` storage. It also adds exact retained-cell resume with strict
original session comparison and unchanged accounted baseline, so no reformat
or rerun of the four passed backings is needed.

Frozen source `02e93eaa4f` dispatches `20261128T154204Z-67c5a577`: native
`cargo check --workspace --locked`, `cargo test --workspace --locked`, caller-target
broker compilation and the exact exFAT retry. It is in progress. One Cargo worker
and debug information disabled bound memory/storage; no workstation tests run.

Source changes after the qualified native pilots are candidates until native
validation: DragonFly public process-metadata projection/ABI controls; a root
broker client requiring authenticated close plus correlated durable normal-unmount
and wait0 receipts; actual-caller ancestor-access checks before broker FD handoff;
caller-only bounded O_EXCL/config-last vault publication; a shared native journal
lease bound to owner, boot and broker state; fresh shared CMake CryFS build and
private DPorts dependency closure; and relocatable Cryptomator bridge lookup with
actual nonroot caller checks and freshly rebuilt authority controls. Public
DragonFly directory admission is still unchanged. Full core workflow dispatch,
package/stager integration, installed CLI/helper/Slint, applicable physical
backings, ordinary reboot and the remaining failure/recovery cases are open.

Evidence collection now indexes192 files/1769666 bytes in canonical ignored
`validation/resumed-native-repairs/manifest.json`, including all twelve completed
backing pilots/reopen receipts, raw batch command logs, Cryptomator03 build/pilot
and the original exFAT failure. Archive operation010 verified complete restoration
inventories for six more terminal source snapshots, bringing the total to81;
only terminal source directories were removed, retaining logs/artifacts/fixtures.
It restored `/tmp` free space to536977408 bytes. No kernel/debugger work was
introduced or queued.

### User-directed archival and product withdrawal

The user explicitly chose a first release based on proven upstream/OS techniques,
with no unproven Lurker inventions active in its product logic or workflows. The
entire connected DragonFly directory experiment is therefore withdrawn, including
the custom key allocator/bootstrap, broker/close-authority protocol, Go-FUSE port,
Cryptomator provider/bridge and unfinished shared-core integration. This is not a
new provider workaround or a request for further experimentation.

The archive contains rationale, detailed mechanisms, risks, source samples, exact
integration/withdrawal-draft patches, the evidence index and retained resource
accounting. Source snapshot is `6282aecd2ee84f1657249a167e710ba3959783f7`;
136 source/context files are non-executable `.sample` files with SHA-256 inventory.
Future-review branch `archive/dragonfly-directory-inventions-20261128` points to
archive commit `f8fe0b5fff0ea42f80806e418949358eb72aa8f7`. It must not be merged wholesale into a release.

Active `crates/`, `scripts/` and the three affected native DragonFly directory
source trees are restored byte-for-byte/absence-for-absence to
`c8148ab2010aad831da7984e3ccf965fa08d32ae`. No public model/helper/desktop admission
was completed. New archive material is outside runtime and ordinary build/test
discovery paths. The release directive now records the user's broader boundary.
Historical native disk candidate `8ca1a4e26d5f3701c379bb256382a72b388e2078`
remains unchanged; no previously closed disk/device matrix was reopened.

Run `20261128T154204Z-67c5a577` was cancelled during ordinary workspace-check
compilation to prevent its queued experimental stages from running. Its aggregate
native status is `failed`, with workspace-check explicitly `cancelled`, zero tests
executed, and no queued broker/exFAT stage reached. This is not a code-test failure
or a passing check. At the withdrawal inventory no runner lock remained. Earlier
failed mounts/workers are preserved rather than forced away; their exact states,
source sessions, observations and safe boundaries are in archive `RECOVERY.md`.
No kernel patch, deep-memory inspection, forced failed-fixture teardown, reboot,
push, merge, squash or history rewrite was performed by this withdrawal.

Withdrawal run `20261128T161134Z-3efd387d` passed archive isolation (136 complete,
non-executable samples; exact active core/builder/native baseline), all19 shared
builder regressions and normal close of the worker-free exFAT outer session.
Both older failed outer sessions were compared before/after and are unchanged.
Workspace check/test remain running at this checkpoint. Details and the native
cleanup receipt are in the invention archive's `WITHDRAWAL.md`/`RECOVERY.md`.

Final withdrawal verification `20261128T161134Z-3efd387d` is terminal passed:
workspace check, workspace134/0/5 ignored and shared builder19/0, plus archive
isolation and normal worker-free exFAT cleanup. No archived implementation was
executed. The runner host lock is absent. Subsequent commits only update
withdrawal documentation/evidence; active product/native/builder sources still
match the handoff baseline exactly. Failed historical CryFS resources remain
isolated, retained and documented; this is not a clean-host or directory-support
completion claim. The user's archive/revert request is complete.

### Resumed original goal — code and evidence reassessment

The user clarified after the archive side work: "resume working", "those messages
are reminder and side work", and "assess the goal current status from code and
testing progress and resume". The earlier statement that the directory campaign
was superseded was my mistaken interpretation. It is corrected here. The goal
remains active; the no-invention release boundary and inactive archive remain.

Code at `c8d40415cca1f40de64b7372093ebe99db38ee69` is the restored baseline:
`model.rs::supports_platform` and `folder.rs::supported` exclude gocryptfs,
CryFS and Cryptomator on DragonFly. There is no current directory broker/provider,
shared-core dispatch, package or installed frontend route for these engines.
The archived six Rust modules were never fully integrated or qualified. Baseline
workspace134/0/5 ignored and builder19/0 prove compilation/unit regression only.
They do not close directory-engine tags.

| Required work | Current code / actual evidence | Remaining work |
| --- | --- | --- |
| Native LUKS1/VeraCrypt on all five filesystems | Already qualified candidate8ca; unchanged installed product and original matrices/reboot/frontend proof | Keep closed; no new native disk campaign |
| Go port/build and close (`GOCRYPTFS-PORT`, `DFLY-GOCRYPTFS-PORT`, `DF-GOCRYPTFS-PORT`, `NTFS-GOCRYPTFS-PORT`, `GOC-PORT`) | Historical native ABI/build, target close and recovery controls passed, but port/broker source is archived and not admitted | Review ordinary ABI/syscall adaptation separately from novel mechanisms; eligible transport, shared builder/core and installed qualification remain |
| Native directory broker/close (`DFLY-DIRECTORY-BROKER`, `DIR-BROKER-CLOSE`) | Historical custom broker/authority implementation; newest core/terminal-proof changes unqualified and reverted | Prefer documented OS mount/normal-unmount facilities and shared lifecycle; do not reactivate custom authority framework wholesale |
| CryFS (`CRYFS-BROKER`, `DFLY-CRYFS-CALLER`, `DF-CRYFS-CALLER`, `NTFS-CRYFS-BROKER`) | Upstream actual-user mlock EPERM; root control succeeded; patched full-engine pilots depended on the withdrawn custom allocator | No eligible upstream unprivileged locked-memory route established; keep task open, record exact provider constraint; no custom arena, disabled locking or root data-I/O fallback |
| Cryptomator (`CRYPTOMATOR-PROVIDER`, `DFLY-CRYPTOMATOR-PROVIDER`, `DF-CRYPTOMATOR-PROVIDER`, `NTFS-CRYPTOMATOR-PROVIDER`) | Historical custom native provider/bridge/sync pilots passed; current shared build/admission still excludes DragonFly | Review released upstream/provider facilities and smallest ordinary native adaptation; complete eligible runtime/closure and installed lifecycle |
| Five backing/product tasks (`EXT4-DIRECTORY-QUALIFICATION`, `DFLY-UFS1-DIRECTORY-QUALIFICATION`, `DF-DIRECTORY-PRODUCT`, `NTFS-DIRECTORY-QUALIFICATION`, `DIR-EXFAT-QUALIFY`) | Historical staged ext4/UFS1/HAMMER2/NTFS experiments passed, including outer reopen; no installed eligible directory-route qualification. exFAT failed harness symlink control before inner worker | Current eligible engine route first, then full backing cases, applicable devices and ordinary reboot; preserve historical receipts under their original identities |
| Product delivery and failure/recovery | No admitted directory CLI/helper/Slint/package. Go/Cryptomator historical failed sessions separately closed; old CryFS failures still retained | Shared core/helper, builders/notices, installed frontends, wrong-credential/alias/overwrite/start/close/recovery cases and final inventory remain |

Read-only resumed preflight confirms original boot1795847076.868399450 and no
runner lock. Free bytes: root6959726592, tmp466542592, ordinary work disk1531510784.
The exFAT disposable outer backing was normally closed in the prior verification;
two older ext4/UFS1 outer sessions and old CryFS aliases/workers remain retained.
The host claim was safely reacquired for this resumed goal.

Immediate resumed work: inspect installed native mount_fusefs/normal unmount and
stock public FUSE privilege checks; compare upstream platform/provider support;
then continue only the smallest eligible integration. Generic vfs.usermount is
not assumed to grant FUSE access: stock fuse_mount separately calls the root-only
SYSCAP_NOMOUNT_FUSE check. No sysctl, package, kernel, mount or worker was changed
by this source/manual review. Archived inventions remain inactive. A provider gap
is an incomplete requirement, not permission to abandon the goal.


### Native upstream prerequisites and present resource accounting

Control commit `f8a718372f23b52120071622bdaa2f3e5e7d4059`, native run
`20261128T164954Z-24954952`, **passed** its expected prerequisite observations.
This is a small independent test harness, not a replacement mount/lifecycle
implementation. It executes no archived code, mounts no filesystem, supplies no
password, changes no credentials/configuration and leaves the mount table equal
before/after. It does not repeat the completed disk matrix or claim directory
qualification. The runner reports zero Rust unit tests because this is a custom
native control, not a Cargo test stage.

- The actual UID/EUID1300 caller's public `mlock` call for one 4096-byte page
  returns `-1/EPERM`. The unchanged pinned CryFS allocator uses this facility.
  Earlier equivalent root-only CryFS controls remain historical root controls;
  they do not supply the required caller route. Stock `vm_mmap.c:1011` checks
  `SYSCAP_RESTRICTEDROOT` on this build's path. Altering a resource limit or
  restricting syscaps does not grant this privilege. No alternative allocator,
  disabled locking or root encryption/data-I/O route is selected.
- Seven jars were verified against the current dependency lock, including all
  four original jFUSE0.7.3 platform providers. The actual native JDK25 reports
  `os.name=DragonFlyBSD`. ServiceLoader discovers the original Windows, macOS,
  Linux-amd64 and Linux-aarch64 builders; unchanged `Fuse.builder()` throws
  `UnsupportedOperationException: No implementation of FuseBuilder found for
  the current platform.` This is an upstream API control, independent of Lurker's
  own platform rejection. A native JVM installation does not resolve that gap.
- Base `/sbin/mount_fusefs` is an ordinary documented mounting tool. Its source
  accepts an inherited FUSE descriptor and invokes native mount; its usage is
  `mount_fusefs [-o options] fd mountpoint`. Stock `fuse_vfsops.c` independently
  checks `SYSCAP_NOMOUNT_FUSE`, and `kern_caps.c:328` rejects a nonroot account
  without the explicit bypass flags. Generic `vfs.usermount` cannot be assumed
  to override that FUSE check. The helper itself does not implement the engine
  readiness, caller privilege separation or checked normal-close lifecycle.
- The existing BSD libFUSE2 path ultimately calls `unmount(..., MNT_FORCE)` and
  discards its result. The reviewed libFUSE3 BSD helper also uses MNT_FORCE.
  Neither default disposal path qualifies normal-close acceptance. Merely
  substituting the base mount command for the archived broker would leave
  these independent requirements unresolved. No new close-authority framework
  was introduced during this review.

The stock source cohort is still
`e17b9176356e3afb3427d71c21108a8a849cd4d5`; boot remains
`1795847076.868399450`. The control records hashes for the actual kernel,
mount helper, decisive OS sources and upstream CryFS memory source. Primary
source/procedure references reviewed:

https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sbin/mount_fuse/mount_fusefs.c

https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/vfs/fuse/fuse_vfsops.c

https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/vm/vm_mmap.c

https://github.com/cryptomator/jfuse#supported-platforms

https://github.com/hanwen/go-fuse

The current upstream documentation reviewed did not establish a released
DragonFly jFUSE or Go-FUSE provider. This is a bounded finding about the selected
inputs and sources reviewed, not a claim that future support is impossible.
CryFS2.0 alpha remains excluded; no new backend/provider campaign is assumed.

Collected native control:
`target/goal-validation/host-finish-20261128/dragonflybsd/validation/upstream-prerequisites/result.json`
(relative to the canonical checkout). SHA-256:
`3c28ac1e293e7618819243740378a41fe84ff8b2c4082a632a996506d127b780`.
Runner manifest/result are alongside it. Native raw receipt:
`/tmp/lurker-matrix-1300/runs/20261128T164954Z-24954952-dragonflybsd/directory-prerequisites/result.json`.

A new read-only inventory reconciled 25 ordinary queries: native mount/process
rows, vnode configuration, device-mapper names, both exact root-owned outer
session journals and explicit terminal-receipt paths. It did not recursively
inspect the stuck unmount target or execute any archived broker.

| Resource | Current observation | Disposition |
| --- | --- | --- |
| Two old outer encrypted sessions | ext4 `8803-1795864399985867254-0`, UFS1 `9849-1795866965134123248-0`; vn4/5 and vn6/7 match journal backing paths/inodes; four linear/crypto mappings | Retained while failed inner ownership remains unresolved; no outer detach |
| Six old native states | Twelve b/s null aliases still mounted; no new plaintext mount row | Accounted, not a clean close; no force cleanup |
| CryFS9026 / broker9025 | Caller worker alive; root broker remains in `vinvalbu`; original probe9277/9283 remain in `vfs_busy` | Preserve original failure; do not repeat path probes |
| CryFS10057 / broker10056 and11428 / broker11427 | Caller workers alive; root brokers paused after historical authentication deadlines | No verified normal-close authority; preserve |
| Old worker5519 | Durable wait_status22016 decodes as normal exit86; broker5518/sudo5517 still present | Failed worker exit, not normal close; parentheses are not zombie evidence |
| Other old terminal receipts | No worker-exit/unmount/closed receipt found at the explicit paths checked; no normal-unmount or closed receipt in any of the six states | Unknown completion remains unknown; do not infer success from absence |
| exFAT outer and failed Go/Cryptomator sessions | Previously separately normally closed, original failed receipts retained; exFAT target absent from current mount table | Closed cleanup only, not installed directory qualification |
| Native runner | Completed; host runner lock absent | No background build/test campaign |

Current inventory:
`target/goal-validation/host-finish-20261128/dragonflybsd/preflight/resumed-resource-inventory-002.json`.
SHA-256: `236b6abad75bc915b7380f455ff55bce1c00b71016baca4a125dbf6200de2d6e`.
`RECOVERY.md` in the dormant archive keeps the full original fixture association.
Ordinary LKLWORK build storage is unchanged and is not an encryption route.

The original goal remains incomplete. The selected released dependencies do not
currently supply the required three-engine DragonFly route under the clarified
first-release policy. A user decision was requested before treating an unavailable
first-release route as the disposition of an assigned implementation requirement,
as explicitly required by the host plan's definition of done. No decision or
waiver is assumed. The named engine, backing, device, reboot and product-delivery
tasks remain open; existing native disk work stays closed. The archive side work
is complete and continues to have no activation in product workflows.


### User-retained ordinary CryFS fixes and detailed remaining-work plan

On 2026-11-29 the user retained fixes 1 and 2 (block publication and measured startup
allowance) and excluded allocator/bootstrap 3 from this session. This supersedes
the earlier whole-goal blocker/release-scope question. The original task scope
remains; CryFS's specific dependency does not suspend Go/Cryptomator, their
eligible delivery or backing qualification. The broad goal remains paused while
this scoped retention/assessment is prepared.

Source `9fdaf7e56f88347ab407f9c7460edc566e89c988` retains exactly the ordinary
exclusive-create patch and a bounded 180-second DragonFly CryFS startup allowance
in the existing shared readiness loop. Existing close waits and other platforms/
backends remain unchanged. Shared builder patch selection includes only common
durability, the existing DragonFly memory-size query guard and exclusive-create.
No custom allocator, bootstrap, broker, native provider bridge or six Rust
experiment modules are restored. The original archive samples stay immutable.
Full engine admission and its eligible caller route remain unfinished.

`DRAGONFLY_REMAINING_20261129.md` in the parent directory gives the detailed
assessment/plan: all 20 tag, actual code versus historical tests, partial versus
not-started delivery, minimal Go/native mounting and Cryptomator work, per-engine
core/helper/build/package integration, all five backing matrices, devices,
installed CLI/Slint, ordinary reboot, failures/recovery and final inventory.
It gives acceptance and concrete dependencies without an all-engines/CryFS gate.

Native run `20261128T173748Z-4c80e183` checks the retained real blockstore unit using
verified pre-allocator libraries and dummy bytes, builder selection and native
workspace check/tests. The run is terminal **passed**: actual blockstore collision,
replacement/held-reader/short-write/EIO/removal controls passed; builder 20 passed/0 failed;
workspace check passed; workspace 135 passed/0 failed/5 existing ignored, including 43 desktop
passes. No archived allocator/broker or encrypted engine was run, and no mount
was created. The native runner lock was absent after completion.

Collected evidence is indexed by canonical ignored
`validation/retained-ordinary-cryfs-fixes/manifest.json` under this host's evidence
root. Manifest SHA-256:
`a8cabaa433d8067a7f5d958f9545779102e734ee73bd83ab14f42eacd60da1cd`.
The actual effective blockstore unit remains exactly67599a42 from the earlier
native control. These are retained-fix/code regression results; the complete
eligible CryFS caller route, full engine/package and mounted qualification are
still incomplete. Final ordinary observation confirms unchanged boot, the two
older backing mounts, twelve aliases and three caller CryFS workers. Item3 has
no active source/build dependency; those old experimental runtime resources
remain a separate safe-cleanup obligation.

### Resumed ordinary Go port and refreshed remaining-work assessment

The goal is active. The earlier assessment-time pause does not describe the
resumed campaign. Current implementation source is
`4ff780decc1ef9f9959f76a0bfdfd58bc90c9f04`; commits `d2a558f`, `6f1ecda`,
`580dfed`, `bbc50d3` and `4ff780d` add ordinary native Go bindings, adopted FUSE
descriptor transport, held source CWD, a short-lived native mount/process wrapper
and a test-only pilot. The archived custom authority service, allocator/bootstrap
and Java bridge remain inactive. Current core/model admission excludes all three
DragonFly directory engines; no installed product pass is claimed.

Runs `20261128T175557Z-5e9d6a86` and `20261128T180147Z-ac6c5664` passed native
build/seven Go ABI/parser/syscall controls. The latter also passed public native
caller, unreaped/reaped child and unprivileged-mutation-refusal controls. These
results do not qualify a mounted filesystem. The new native tests have their own
JSON counts; the custom runner's zero Rust test count is not their test result.

`20261128T181438Z-3bdf7649` passed the build/seven controls but failed mount with
ENOENT: native `fuse_mount_info.from` must name the real device, not a diagnostic
label. No plaintext mount was published. Its startup child 23894 was subsequently
cooperatively terminated after process identity and mount-table checks and
observed absent; the original failed receipt was preserved. Commit `4ff780d`
uses `/dev/fuse` and handles owned startup-child cleanup in future pilot failures.

`20261128T181911Z-12ded376` passed build/seven controls and actual native mount.
The worker had real/effective/saved UID 1300, and the cached native mount was RW.
The first payload write/readback failed for bitcoin.pdf. The root controller's
identity-bound normal cleanup unmount exceeded 60 seconds. Namespace, foreign
access, busy/signal, reopen/append and successful close controls were not reached.
Original root receipt:
`/var/run/lurker-go-pilot-59b747b5bf897ea2/receipt.json`.

The engine repeatedly logs `createHeader: prealloc failed: operation not supported`.
The current native `EnospcPrealloc` returns EOPNOTSUPP, and pinned upstream
`createHeader` returns that error before writing a header. Review upstream's
existing optional-preallocation handling and preserve real storage errors. This
is a demonstrated adapter issue, not yet a complete explanation of the payload
mismatch, its error propagation or the unmount wait. No kernel cause is proved.

Read-only public process/cached-mount reconciliation still finds worker 24078
(birth 1795889967.117352, UID 1300) and native unmount helper 24088
(birth 1795889969.839306, UID 0). Cached FSID `3dffab6c0c000000` is absent; that
does not establish a successful unmount or successful child wait. Preserve source
fixture `native-go-pilot-e013564c61e5668d`, root state and original failure.
Do not stat/list the stuck target, force cleanup or claim a clean host. The two
older ext4/UFS1 outers, twelve null aliases and old CryFS failures remain separately
accounted. All historical closed Go/Cryptomator failures stay closed.

Canonical evidence is under this host's ignored
`validation/native-go-adapter-20261129/<run>/`: runner/source manifests, native
results and every native command log verified against its receipt, raw stage
logs, original failed root receipts and engine logs. Latest read-only snapshot
SHA-256: `f993ac39ee5707b5a3e99fb7b8e42639a90c5fed540e52d39a9e5ef92242dcda`.
Both mounted jobs are terminal failed, with passing build stages. No signals,
forced teardown, reboot, kernel changes or target probes were made in this
assessment. Latest observed free space is 314460 KiB on `/tmp`, 6086336 KiB on `/`
and 1495616 KiB on ordinary work storage. Preserve existing resource floors.

The refreshed `DRAGONFLY_REMAINING_20261129.md` records all original tasks,
current-versus-historical evidence, concrete Go write/close work, independent
Cryptomator and bounded CryFS work, shared product/build integration, five backing
cells, devices, exact package/installed CLI/helper/Slint, failure/recovery,
ordinary reboot and final resource accounting. Installed directory acceptance,
device and reboot work have not started for an eligible current engine. Native
LUKS1/VeraCrypt work remains complete; CryFS is not a whole-goal blocker.

### Ordinary Go pilot passes with the existing upstream preallocation option

Implementation commit `4fad75b57a20311f257411918ba55cff518a67a5` adds upstream
`-noprealloc` to the ordinary native pilot and an eighth native protocol test.
No engine crypto/profile, native kernel, custom allocator or archived lifecycle
service was changed. The option avoids calling an unavailable KEEP_SIZE
reservation operation; it does not promise ENOSPC partial-block protection.

The new test verifies EIO/ENOSPC/EOPNOTSUPP replies through the real Go-FUSE parser,
callback dispatch and serialization for vectored and fallback writes. Errors
produce the correct native negative errno and no success byte count. The first
manual full test invocation omitted DF_TIME_CONTROL and failed the timestamp
helper setup while the new error test passed. The corrected full invocation
passed 8/0/0. The exact-source runner then independently passed 8/0/0, along with
native process/mount wrapper controls. This does not establish native kernel
buffered-I/O error reporting or resolve the earlier failed close.

Native run `20261128T183337Z-49405be5` is terminal **passed**. Root receipt
`/var/run/lurker-go-pilot-75cc4c7bc4c0baae/receipt.json` records real RW mounts and
caller UID/EUID/SVUID 1300. Payload write/readback, eleven namespace operations,
foreign-user denial through traversable ancestors, busy normal-unmount refusal
and signal retention passed. Reopen/append/final reopen preserved all five final
payload hashes. Each of three native normal unmounts returned 0 and the monitor
observed actual natural worker exit 0; original source and target underlay
identities remained unchanged. No forced cleanup or root ciphertext I/O occurred.

The failed prior bitcoin.pdf comparison was a byte-content mismatch in the
mounted test copy, not merely filesystem timestamps/permissions. Embedded PDF
metadata versus document data/length was not determined because the
target is stuck in an earlier unmount. Fresh reference hashes match the earlier
pinned DragonFly payload receipts for all three PDFs. All three corrected-pilot
phases also return those original PDF hashes. The harness only appends page.txt
and creates second.txt; it never intentionally alters PDF contents.

Evidence: canonical ignored
`validation/native-go-adapter-20261129/20261128T183337Z-49405be5/`, with 29 collected
logs/receipts, exact runner/source manifests and verified native command/stage log
hashes. Collection manifest SHA-256:
`b3cb1962bf9c65b41888d14a367093c674440fe12ccf4134c8d40418aee9117d`;
root receipt SHA-256:
`5bd4fba01bbc913023f247441fb5f392db837f8c8a83cd6a7e26854d9f2c91b4`.
Adjacent `reference-pdf-hashes.json` and `write-error-control.json` preserve the
independent reference checks and native manual control.

Only the two terminal source trees from failed runs181438/181911 were reclaimed,
after full archive, restore and per-file/type/mode/hash/symlink comparison. Their
runner processes were confirmed absent first; failed vaults, root states, native
caches, binaries and raw logs remain intact. Archive receipt
`terminal-source-archive-002.json` records exact source archives and inventories;
`/tmp` free space rose to 393486336 bytes before the new pilot deployment.

The old failed Go worker 24078/native unmount 24088 remain retained with the original
failure. The new pilot's three successful closes do not change that outcome.
Go is ready for the next shared builder/core integration work, not release
admission. Cryptomator, CryFS's specific caller prerequisite, backing/product,
device/reboot and installed frontend/failure requirements remain unfinished.


### Shared Go builder, notices and its actual mounted artifact

Builder commit `44b8037b9d93e2cf01490b1cac72ffcd66260d21` and pilot recipe commit
`a974f8c7d3fae09dc05e8fae9dafdcddd25c6c88` connect the ordinary port to
`scripts/build-folder-backends.py`. Engine patch selection is DragonFly-only.
The exact engine-required Go-FUSE module is checked against go.sum and
`go mod verify` before copying/patching privately. The shared module cache is
never patched or chmodded. The build also produces the small native tool with
source/header/compiler hashes. Other OS build paths remain unchanged.

Run `20261128T184155Z-85cb05e5` is terminal **passed**: 22 builder tests, actual
shared Go/native-tool builds, 29 Go-module identities and 60 notice files, plus
the representative mounted pilot using those exact shared artifacts. All 60
notices were independently rehashed on collection. The pilot passed native
RW/caller identity, payload/namespace/foreign-denial/busy/signal controls,
write/reopen/append/final hashes and three normal unmounts with actual exit 0.
This establishes the staged shared-builder result, not core/helper/package admission.

Engine SHA-256:
`472f5308c81cea8d4f56e407d43ccf0cc8228c8033c265e1504b7295fd3f7f2c`;
native tool SHA-256:
`d94d4e1c7f6a327bbc197a53f3a2e744a4168f69989d2d2f1b9fb7dd7f6b3c3f`.
Canonical evidence: `validation/native-go-adapter-20261129/20261128T184155Z-85cb05e5/`.
Its 70 collected files include notices and build/stage/engine/namespace/root
receipts; collection manifest SHA-256:
`f2b12d6ffc9f3cfefd8bdb49f6dbd22ec7cc44dd984a37287c406d2ba26f9d43`.
Root receipt SHA-256:
`d044473fc71336c1a456a57d9b83e910f9e7f90657863ef09983ef6e2958010d`.
Builder manifest SHA-256:
`c35f1daa745a3454c1c1f49bbfd31ffb3793bfae82d9e53b05c53d55b8305362`.

Next: connect ordinary native observations and caller-owned startup/checked close
to the existing shared supervisor/journal, then admit the demonstrated Go route
and qualify actual core/CLI/helper/Slint/package behavior. Current product
admission is still off. Previous retained failures remain separate obligations.


### Native core observations, mount result and repeatable artifacts

Commit `d29ded4fef992be8d5d534bb6242a18e7dccaaa0` connects the shared folder
core's native process and mount observations to the existing C binding. It
reuses private program discovery; root queries require administrator-owned paths.
Public native PID/birth/zombie data distinguish exit from inspection failure;
cached native FSIDs replace textual mount-command matching. Admission remains off.

Native workspace check/test passed: 135 passed, zero failed, five existing ignored,
including 43 desktop passes. After adding native tests, the affected folder suite
passed 18/0/0, including live/reaped-child identity, exit before reaping and cached
root/absent mount observations. These are separate scopes, not 153 unique tests.
Exact tested Rust file hashes match the committed source. The initial manual
check used the wrong Cargo cache path; only its verified owned unprivileged Cargo
child was interrupted. The corrected check/tests passed using the established
cache. All attempt receipts and raw logs are collected under
`validation/native-go-adapter-20261129/core-native-observation/`.

Commit `1858fd25bf9bc6bc8cf2447ea10f38de65a896c3` makes native tool version 2
return the positive FSID/source/actual target after mount and INIT complete.
It uses held-target getcwd plus the cached native table, rechecking the path;
no new service, allocator or close-authority protocol was added. Its exact-source
shared-builder mounted run `20261128T190026Z-f889deea` passed all representative
controls and three normal closes with actual exit 0. Ancestor-rename/adversarial
startup integration still needs its own tests; this pass does not imply them.

The two earlier shared engine builds exposed absolute temporary replacement paths
in Go build metadata despite -trimpath. Commit
`12cbd28779a0d5b4cb450e43ee0c873832c55b8a` uses a temporary source-relative
alias for the verified private Go-FUSE copy. It refuses an existing alias and
removes only the alias it created. Other platform paths are unchanged.

Run `20261128T190823Z-c23c358b` passed 22 builder tests, two actual shared builds
with identical engine/native-tool hashes, and the full staged mounted lifecycle
with three native unmount 0/worker exit 0 outcomes. Engine SHA-256:
`a7582a8c4e88b77a41037d678ba81721a20317ae8e7db7470ad9c6a7c10fae2d`;
native tool SHA-256:
`07fb3adba0cd70b5cf20e443df6ee4a91265efaebbd4caa92fccf07b48ab4a08`.
This verifies repeatability for the recorded native toolchain/profile; it does
not replace installed CLI/helper/desktop or backing/device/reboot qualification.

Canonical collected manifests under `validation/native-go-adapter-20261129/`:

- `20261128T190026Z-f889deea/collected-manifest.json`, 70 files, SHA-256
  `1ef1a767e1232dacd11370bd6b0be0f787b65897c627deee9c41b0ca31fb1fa5`.
- `20261128T190823Z-c23c358b/collected-manifest.json`, 72 files, SHA-256
  `255f923cb9819ddad650dc8c8674fb9d403ff54ad9a3d312e8ac5caa40211bd9`.
- Latest successful root receipt SHA-256:
  `633403e358def9867cea2dead31dfba31460722449fe01cf503fa50804692a92`.

Next is actual core/helper caller-owned startup and normal-close/session journaling,
then helper capability and installed/frontend/backing qualification. Current
code supplies observations, not a completed mounted product route. The earlier
Go 24078/helper 24088 and CryFS failures remain retained; newer passes do not
repair their original outcomes. Cryptomator and bounded clean CryFS work remain
independent pending requirements. No native disk matrix is reopened.


## 11. Caller startup preparation and source-bound close controls

Source `7f1f201cd70a520451f47fa277c2f34dd84d05d7` adds the ordinary native
startup preparation to the existing supervisor: held source/target/parent,
invoking-account engine UID/GID before exec, inherited native FUSE descriptor,
root-trusted backend paths and actual native mount result recording. The engine
keeps its held source as CWD. This is preparation with platform admission off;
it does not establish a mounted CLI/helper product pass.

The native workspace check/test for these inputs passed 140 tests, zero failed,
five existing ignored, including 43 desktop tests. The initial attempt omitted
a newly added Session field in a supervisor test literal; the corrected inputs
passed. Evidence: `core-startup-wip-inputs-004.json` and
`core-startup-wip-check-004.json` in the canonical native-Go validation directory.

Actual native receipts show FSID reuse across consecutive mounts. Native tool
version 4 therefore reuses the already-qualified disk adapter's protected
per-session symlink to `/dev/fuse` as the native published source name. Ordinary
unmount checks both FSID and source name through the held target parent. This is
an existing OS/device-label pattern, with no new kernel code, mount service or
archived authority protocol. Native source/target labels must fit the host's
80-byte statfs fields; longer paths are refused rather than bypassed.

Run `20261128T193320Z-7b9ea288` at this exact source passed 22 builder controls,
two identical shared builds and the mounted write/append/verify pilot. All three
normal unmounts and engine waits returned zero. In both later cycles the FSID
was reused; a close carrying the previous source name was refused, preserving
the current worker. Busy/signal retention, namespace controls, foreign denial
and exact PDF readback also passed. These are staged adapter results, not
installed-product, backing-matrix or reboot qualification.

Collected 72 files, including raw root receipt/logs, all notices and manifests:
`validation/native-go-adapter-20261129/20261128T193320Z-7b9ea288/`.
Collected manifest SHA-256:
`3777eb1336d723696901e2c3d5b1f6b5c1553ff95be6e073f01b19e8e283013a`.
Root receipt SHA-256:
`a65baa148141760ce5375ae41a5f6c0459b7679baf5b5900a5f908f48c5fa837`.

The earlier `bitcoin.pdf` mismatch was in the mounted test copy: it failed byte
comparison, not merely a comparison of filesystem timestamps or permissions.
The exact byte differences were not collected from the retained failing mount,
so content versus embedded PDF metadata/length is undetermined. The reference
PDFs' hashes were independently rechecked and unchanged. Later successful runs
compare every PDF byte; only the text payload is appended.

After collection and verified absent runner PIDs, the three terminal source trees
from runs 190026, 190823 and 193320 were archived, restored and fully compared
(type/mode/file hash/symlink target) before removing only those source trees.
Fixtures, caches, root states, logs and all failed resources remain retained.
Receipt: `terminal-source-archive-004.json`; `/tmp` free space became 392704000
bytes. Shared core close/list/startup hooks and helper admission remain the next
product gate; CryFS and Cryptomator remain independent pending work.


## 12. Shared core/supervisor/helper hooks committed, admission still off

Commit `f5b03a3` connects the ordinary native startup preparation and checked close
through the existing folder supervisor and session journal. Root mounting records
the real native result; the backend runs as the invoking account. Discovery uses
cached FSID plus the protected session source and follows the observed current
target. Normal close rechecks the held parent, requires native unmount success,
checks the original underlay and retains the shared actual backend/monitor wait
and exit-result checks. Cached absence alone cannot confirm close. Busy, uncertain,
live native-unmount and missing-result states remain recoverable records.

The desktop now distinguishes a directory backend from a login-session request.
It checks the additive `dragonfly_directory_protocol: 1` helper capability before
sending explicit Go or conservative Auto requests; the helper advertises this
capability on DragonFly. No new mount service or archived authority framework was
introduced. All three directory models remain unselected at this commit.

Native `cargo check --workspace --locked` and `cargo test --workspace --locked`
passed: 143 passed, zero failed, five existing ignored (67 core, 44 desktop,
20 CLI, 11 helper, one capability test). New tests cover FSID reuse with a different
source, ambiguous/foreign mount rows and exact numeric helper-version gating
before stdin for create/mount/unmount/Auto. All six tested Rust file hashes match
the commit. The first close check used the wrong type for an existing trust
function; after correction, two desktop tests exposed the directory/login-session
conflation and the supporting frontend fix passed. Failed attempts remain failed.

Raw receipts/check/test logs from all attempts are collected under
`validation/native-go-adapter-20261129/core-startup-and-close/` (14 files).
Collected manifest SHA-256:
`166b424f90773b58111503b3b09edc0fddf4d3e9adbc00fec108abf252080259`.
These are build/regression checks, with no mounted Rust CLI/helper pass yet.

Next: enable only the Go candidate for native product qualification, reuse the
shared conformance/desktop harnesses, and validate actual create/mount/payload/
normal close/reopen, wrong credentials, busy and namespace changes. Then package
its native tool/notices and cover the five backing filesystems, applicable devices,
reboot and remaining recovery gates. CryFS's clean full-engine and caller-locking
assessment and Cryptomator's ordinary provider/integration remain independent.
No new active storage fixtures were created by this workspace check, and previous
retained failures were not altered.


## 13. Candidate admission and current test/staging support

Go candidate admission `3c364226af10d42720987b580b09bd39b30408b8` enables only
DragonFly gocryptfs in the core/desktop model and marks it selected/incomplete
in ENCRYPTION.md. CryFS and Cryptomator remain disabled. Native check/test009
passed 143/0/5 ignored, including 44 desktop tests. The first attempt008 exposed
the old two-format desktop expectation; updating it to three passed. All nine
recorded inputs match the committed candidate.

The existing conformance harness now explicitly supports trusted sudo -n mount/
close for this caller-created route (`b0d6c79`, 27 native controls passed). The
shared stager includes the native tool, both patch identities and module/native
source provenance (`266213e`, `c636204`, 59 native controls passed). The actual
staged artifact additionally exercised ELF dependency and Rust/Go notice audits.
Raw input/attempt/control evidence: `candidate-admission-and-staging/` beneath
the canonical `validation/native-go-adapter-20261129/`, collected manifest SHA-256
`a6ad81494894686d2b01ee522c8868478365592c2d6c48bed9e51cbde78679b4`.

Test support `30063d4` adds a separate plaintext mount/alias parent to the existing
harness, with 28 native controls passed. This lets actual backing tests keep
ciphertext on the selected filesystem while mount targets and the symlink alias
control use a suitable native filesystem. exFAT need not supply symlinks for an
alias test. No new product setting, filesystem emulation or archived mechanism
was added. The actual five-backing campaign is still pending.

## 14. Actual shared product development workflow results

Product source `3c364226af10d42720987b580b09bd39b30408b8` built the real CLI and
helper, then the shared stager produced a Go-only development archive with its
native tool and full notices. Archive SHA-256:
`c31159ccc5d6de1f82b73927c4fd855503322af53fe4fff9d9c3fdd336c83d15`.
Its 381 payload files were copied to and rehashed in the administrator-owned
prefix `/usr/local/libexec/lurker-go-product-3c364226af10`. This is a CLI-only
development artifact, not a final full release/native installer result.

Run `20261128T201157Z-53284a0c` passed all 20 explicit CLI checks and all 20 Auto
CLI checks: create, overwrite protection, native mount, application writes/fsync/
rename/truncate/SQLite WAL, pinned PDF/text payload, duplicate/alias refusal,
busy-close refusal, normal close, wrong password, reopen/verify/append and repeat
normal closes. The overall job remains FAILED: the following helper harness
used unsupported Path.open(opener=...) before creating a helper vault. No helper
mount was created by that failure; one empty test directory remains accounted.

Harness fix `069cfd4701e62c7b45c95044fac2e89adf91f96b` uses ordinary open() and
adds helper-only continuation after verifying every installed payload hash.
Run `20261128T201618Z-c2f766c9` passed against those same product binaries:
helper create, three mount/payload write-append-verify/normal-close cycles,
authorized native listing and actual real/effective/saved engine UID1300.
The harness revision differs from the recorded product revision; no Rust engine
or product was rebuilt, and the 40 passing CLI checks were not repeated.

Run `20261128T201939Z-a88e30ba` passed the existing opt-in real Slint/software-
renderer callback test, UID1300 through that installed helper: create, mount,
write/sync, close, reopen/read and close, with helper-backed active rows. The
existing desktop test executable SHA-256 is
`6100f76d504028533e1e215b174fe11132f853179e821ed796bb9910168731ff`.
All 142 tracked crates/apps/Cargo input files were compared to the current source
before carrying it forward from workspace009. This is real callback/renderer
coverage; an installed lurker-desktop executable and a real winit window remain
separate pending gates.

These new product fixtures used tmpfs backing. They establish shared workflow
behavior, not current HAMMER2/ext4/UFS1/NTFS/exFAT or reboot qualification.
All new owned directory mounts were closed. The postrun cached table has zero
current Go session rows; the same fourteen old retained mount rows and original
CryFS9026/10057/11428 and Go24078/unmount24088 processes remain. There is no
clean-host claim and the old failed close is not relabeled as recovered.

Evidence is under canonical `validation/native-go-product-20261129/`:

- Product/CLI run: 421 collected files, manifest SHA-256
  `1f39f9480ac919fc102966e476f9371aa70847315aec06a3294719a31db58155`.
- Helper continuation: manifest SHA-256
  `a1c44a39e9b5404289ef8783460c137cf5f532ee561fe4e8c89be328cda2a7a7`.
- Slint callback run: manifest SHA-256
  `a731a0d5c1ebc06a7c721aab69b5521d6f3cce4d71908242123f47def539a3ba`.
- `desktop-source-carryforward.json`, installed payload hash/mode/owner audits,
  postrun inventory and the complete development archive are collected.
- The two terminal product/helper source trees were archived, restored and fully
  compared before removing only their source directories; all fixtures, caches,
  raw logs, installed artifacts and failures were preserved.

Next: actual current Go backings and applicable devices/reboot/failures, complete
full package/desktop/installer validation, then final inventory/reporting. Continue
bounded clean CryFS full-engine/caller-locking assessment and ordinary Cryptomator
provider/integration independently. The excluded allocator and archived authority
framework remain inactive; completed native disk qualification stays closed.


## 15. Current Go product: all five encrypted backings passed

Product `3c364226af10d42720987b580b09bd39b30408b8` in the root-owned
`/usr/local/libexec/lurker-go-product-3c364226af10` passed 24 checks on each
of HAMMER2, ext4, UFS1, NTFS and exFAT: 120 passed, zero failed/skipped.
The same already-qualified native LUKS1 candidate provisions the outer encrypted
containers. This reuses its existing crypto/filesystem support; it does not repeat
or replace the completed native disk qualification.

| Backing | Native run | Retained home fixture suffix | Result |
| --- | --- | --- | --- |
| HAMMER2 | `20261128T203003Z-151ee777` | `go-backing-hammer2-97cd5aea52d5` | 24 passed |
| ext4 | `20261128T203845Z-a017ee2f` | `go-backing-ext4-a9c51a0e4f65` | 24 passed |
| UFS1 | same four-backing run | `go-backing-ufs1-420459ae4cce` | 24 passed |
| NTFS | same four-backing run | `go-backing-ntfs-b2484d104386` | 24 passed |
| exFAT | same four-backing run | `go-backing-exfat-54e0e0957cf3` | 24 passed |

Each case positively checked the native filesystem/provider, root journal, full
FSID/source and actual caller UID1300/mode700. The shared CLI suite exercised
create, native mount, application write/fsync/rename/truncate/SQLite WAL, pinned
PDF/text payload, duplicate/alias/overwrite/wrong-password/busy refusals, normal
close, reopen, append and five final payload hashes. Four additional checks per
backing cover inner reopen after normal outer-container close/reopen, application
bytes, all five payload hashes and another normal inner close. All inner and
outer mounts closed normally. These are current CLI-only development product
results; final release/installed desktop, applicable devices, reboot and wider
failure coverage remain separate incomplete gates. CryFS/Cryptomator are not
qualified by Go's passes.

Home fixture root is
`/home/adjutant/.cache/lurker/host-finish-20261128-dragonflybsd/`.
Images, private keys/passwords and expected application bytes are preserved for
reboot work; credentials are excluded from collected reports. Logs were exported
before outer close. HAMMER2 required one evidence-only third outer reopen/export;
its operation receipt records the updated image hash and successful normal close,
without relabeling or rerunning the original Go test.

Test support: `6e64a38` adds the bounded backing controller; `c0f017d` exports raw
logs before outer close; `6f7d207` uses exclusive private report creation and
synced atomic replacement without redundant chmod on ext4. The latter passed
29 native conformance controls, including mode600/no-follow/no-clobber and held
reader checks. None changed the mounted product binaries.

Canonical evidence: `validation/current-go-backings-20261129/`.
HAMMER2 collection: 26 files, manifest SHA-256
`49f21d23d8d27bf451615907886b625ac3a8b7ebfe1da881cb4b0774f25d2b24`.
Four-backing collection: 176 files, manifest SHA-256
`23275b0db64e5d50b627e2e25712d411a60cae3d41eb84f4559a67594cc40d07`.
Original historical failed workers/mounts remain separately retained and are
not repaired or reclassified by these successful independent fixtures.


## 16. Startup refusal and ancestor replacement regression passed

Source `a83d070d36a406f9468d0bf72767cb28925d4d78` moves native source/target
validation before private session-directory creation. A native preparation refusal
now writes the existing unsuccessful backend-result record before the monitor
returns, matching ordinary spawn-refusal handling. It cannot satisfy clean-close
validation. No backend/native mount has started at that point.

Native workspace check/test010 passed 143 tests, zero failures/five existing
ignored; all ten recorded input hashes match the committed source. Run
`20261128T205554Z-7744f59f` built and staged the actual CLI/helper into a new
root-owned development prefix `/usr/local/libexec/lurker-go-product-a83d070d36a4`.
All 381 installed payload hashes/ownership/modes were verified. The existing
Go engine and C4 native adapter were reused under their unchanged hashes.

The actual helper campaign passed 32 assertions, including operation results:

- Public source and target refusal leaves no empty active session; authorized
  listing remains usable and valid mount/close succeeds afterward.
- Source ancestor rename plus same-path replacement cannot redirect encryption.
  The stale source refuses close, the verified target closes normally, replacement
  source stays untouched and reopening the original source preserves bytes.
- Target ancestor rename plus same-path replacement refuses the stale target;
  closing by original source follows the actual native row. Replacement sentinel
  is untouched, original target/data reopens and closes normally.
- An explicitly constructed stale negative journal invokes the actual supervisor
  with a replaced source. It returns 1, writes code=null/signal=null/closed_ack=false,
  and creates neither backend-process nor native attach records. The helper
  archives that failed unmounted startup with an error, rather than reporting a
  clean close. Listing/retry/readback/normal close then succeed. This negative
  test journal is labeled in the receipt and supplies no positive close authority.

All new mounted sessions closed. The failed negative journal and private fixture
`/tmp/lg-recover-c869a1ec1498` remain as evidence. Original retained historical
resources were not manipulated by the test. Remaining gates include actual
daemon/control loss and relevant backing I/O failures, applicable devices/reboot,
full installed release/desktop delivery and the other engines.

Evidence: canonical `validation/native-go-product-20261129/startup-refusal-010/`
contains native check/test/receipt; run subdirectory
`20261128T205554Z-7744f59f/` contains six collected raw files, source/runner
manifests and installed audit. Collected manifest SHA-256:
`5eb4f749fe0aceaf7963f5e3ec4b66b22ae7c9b6c901176565b04217d3dc5ff4`.


## 17. Clean full CryFS engine and original allocator assessed

Shared builder source `d1c254cc02c3b21edb57a3e66922fc175654834a` adds the
existing FreeBSD native-package CMake route for DragonFly. The original FreeBSD
default is preserved; 22 native builder controls passed. Run
`20261128T205955Z-e7fcf706` completed all 367 compile/link steps and the actual
CryFS version check. Publication then FAILED because the installed external
`fusefs-libs-2.9.9_3` prerequisite lacked its license text. The original failure
and complete build log are preserved.

The missing text was supplemented from the original libfuse 2.9.9 archive after
verifying its official DPorts checksum; runtime binaries were unchanged.
Completion run `20261128T213141Z-8423c157` passed using the same cached native
objects and exact engine SHA-256
`321b6ef3d7a24dbe46b603e5a33cc560ae4c2d8563080cc0350ea75c20e68901`.
The manifest includes runtime dependency identities and notices. This engine
selects only common durability, the DragonFly platform guard and exclusive block
publication. Both allocator files match upstream HEAD byte for byte. The custom
allocator/bootstrap and archived authority/provider framework remain excluded.

An actual UID/EUID/SVUID1300 initialization with that full engine immediately
logged `Error calling mlock. Errno: 1`; cached mount tables were unchanged. The
upstream CLI nevertheless returned exit 0 after logging the exception. Neither
a successful version/build check nor this zero exit is a mounted workflow pass.
The first control classifier required nonzero exit and recorded an unclassified
result; that original record is preserved beside an explicit diagnostic/state
assessment. Fixture `clean-cryfs-caller-f4d6af40177a` is private and retained.

Full integration/build of retained item 1 is now verified without item 3. The
180-second startup policy remains unchanged. Eligible caller mounting, UFS1
startup and normal close remain incomplete: no allocator substitute, disabled
locking or routine root encryption/I/O was used. CryFS stays disabled while
independent Go/Cryptomator/delivery work continues. Canonical evidence:
`validation/clean-cryfs-full-engine-20261129/` (24 collected files), manifest SHA-256
`8b89d34a2af2ee18ae711283be71b801ecf41a3179c88fd40d1624b84ad4d4cd`.

## 18. Build space and bounded Go full-storage gate

An unused compiler target was archived outside the guest and restored/compared:
10,797 entries matched names/types/modes/file lengths/content hashes/link targets.
The first comparison incorrectly included OS-specific directory allocation sizes
(1,555 differences, no content/type/mode differences); its failure is recorded.
Only the unchanged, unused `cf480dbd5d198777184f/target` compiler tree was removed.
Archive SHA-256:
`ed96fb16b7257f627db0ba8657b5f85d2bd8a86f10afb105c9b278396ab4d790`.
Two ordinary documented HAMMER2 `bulkfree` passes returned 0 and reclaimed prior
deletions. Root free space became 7,102,336 KiB; fixtures/current binaries and old
failed sessions were preserved. Resource receipts are in
`validation/resource-archives-20261129/`.

A fresh 16GiB qcow2 was created and attached through the authorized system libvirt
connection as `vdc`, serial `lurker-finish-dfly-dir-20261129`. Domain UUID and all
three existing disk attachments were verified unchanged. Guest enumeration is
pending; no new device was formatted. No existing disk is expendable. Preflight
receipt: `directory-scratch-disk-20261129.json`.

Harness `b9841ea83a` adds the existing bounded ENOSPC/SQLite workload to the
owned UFS1 backing controller. Run `20261128T213318Z-ec9a6bc8` FAILED before any
full-storage write: create/mount/baseline application and SQLite WAL passed, then
the capacity safety guard refused. The new test mounted native UFS1 with
2,048-byte allocation units (394,274,816 bytes); the inner Go FUSE `statvfs`
reported 4,096-byte fragment units with the same block count (788,549,632 bytes).
The stock `fuse_vfsops.c::fuse_statvfs` fixes `f_frsize` to `PAGE_SIZE`, while
Go's native conversion preserved backing block units. The subsequent count
normalization passed the controls in section 19; the guard was not relaxed.

Both new inner and outer mounts were normally closed with exit 0 in a separate
recovery receipt. The original run remains failed and its fixture is preserved.
No ENOSPC/SQLITE_FULL/recovery pass is claimed. Raw collection is under
`validation/current-go-backings-20261129/20261128T213318Z-ec9a6bc8/`, manifest
`c3c65890d8164a4b5df52cb73d0e41cef8221b66b46e36350f79103f05f710f2`.
The new engine and mounted capacity controls passed separately (section 19).
Bounded full-storage and final installed-artifact qualification remain pending.


## 19. Go capacity normalization passed native and mounted controls

Commit `f500044` converts backing block counts into DragonFly FUSE page units
using ordinary checked integer arithmetic; partial pages round down and an
unrepresentable count saturates. Both reported block-size fields use the native
page size. This matches the existing kernel interface without changing the kernel
or weakening the bounded-storage safety guard. Nine native controls passed with
zero failures/skips; their source hashes match the committed inputs.

Source `919238f5374b8f926a5bf0190cf1aae72c3ae18c` adds an actual mounted-capacity
comparison to the existing native pilot. Run `20261128T215035Z-bc9476ad` passed
22 builder controls, the shared native build and three mounted lifecycle checks.
Each mount reported exactly 33,211,547,648 bytes, matching the backing despite
its different fragment size. Pinned payload persistence, namespace operations,
busy/signal handling and source identity controls also passed. All three mounts
closed normally with successful natural worker exits. This validates the count
conversion; the bounded UFS1 ENOSPC/SQLite recovery gate remains unexecuted.

The new shared Go engine SHA-256 is
`9863975e9e692c995a8eaedae7160762f66c53d110ffa680325391b373ff0c89`;
the native C4 adapter retains SHA-256
`c636da9668a08ef85fdfb2f62acc319707757bf51e2b9a58e9e5a25b64059c77`.
Canonical evidence: `validation/go-statfs-units-20261129/`; native-control
manifest `3c5d14543c8d4a8e69b8026a468c58e7b26b02baab59840716ea2276bfeecc63`,
shared build/pilot manifest
`4985e250631f861c63d48408fe0876f9840cee0bdcfe1ff1002c450bcc11ccff`.

Full release run `20261128T215728Z-97e522ec` is building the frozen source
`919238f5374b8f926a5bf0190cf1aae72c3ae18c` through the existing shared Unix
builder, including CLI, helper, Slint desktop, native disk backends and this
exact Go engine. Native package creation follows in the same job. It remains
in progress; no release, package installation or installed-desktop pass is
claimed. Compiler temporaries use owned persistent storage and the one-worker,
continuous 1GiB free-space guard remains enabled.

Test-only commit `80ec106` reads either the existing development manifest or the
standard shipped package manifest, verifies all recorded payload hashes and
administrator-controlled paths, and permits the same backing/helper/recovery
controllers to target the real installed prefix. Its native unittest passed,
including rejection of a modified helper. This does not change the frozen
product binaries or manufacture a development manifest for an installed package.


Commit `c6b2d27021ae6d90b9766f4f0499c2e09721ef4f` extends the capacity comparison
to every mount in the five-backing controller. Its native regression test passed
one test with three cases: the corrected UFS1 page count is accepted; the actual
historical doubled capacity and an excessive rounding discrepancy are refused.
These controls do not constitute execution of the pending installed matrix.

The full-desktop notice review found that the stager omitted standalone notices
for its embedded Inter Tight and JetBrains Mono fonts. Commit
`2e7b2a49551a5a028383ebbbf2501365880508e8` adds the unchanged pinned upstream texts,
their provenance and conditional desktop-package staging. All seven TTFs match
the source being compiled; their copyright metadata matches the supplied notices.
Native controls passed: 59 staging, 6 BSD-package, 8 archive and 19 build-controller
tests (92 total, zero failed). Evidence is in
`validation/full-product-release-20261129/`, manifest SHA-256
`19e5a157128b69fad5088af94c67be3822303cb5c62996f8c24954eb35b52e14`.
The original 919 release job remains in progress and is preserved. Before any
installation, build/package the notice-corrected 2e7 revision using the existing
compiler cache and unchanged verified Go artifact. No installed-package or
installed-desktop pass is claimed for either revision yet.

A private read-only archive preserved 428 protected journal entries and process/
boot/mount observations, excluding mounted aliases before stat or traversal.
The same 14 old retained mount rows remain among 28 total native rows. Skipped
paths are explicit; this is not a complete storage backup or a close receipt.
Archive SHA-256 is
`ab3aec05b4981edad2a57767ab2215cd36fbfa4207cfeb0c92adf38aaa14123c`;
receipt `validation/retained-resources-20261129/20261128T221303Z-receipt.json`.
The ordinary X11 automation prerequisite is installed for actual window testing.


## 20. Full native package and installed CLI/helper qualified

Release source `2e7b2a49551a5a028383ebbbf2501365880508e8` passed the complete
optimized CLI/helper/Slint build, shared staging and native package creation in
`20261128T224351Z-86871a55`. The native package has 914 payload files, including
the manifest and both embedded-font notices. Package SHA-256:
`42216aa79bc6c85770dcfad4312819c0c8d7ba09fd671e8379989668ea70c8b1`;
staged archive SHA-256:
`b377ba527471103c9802cd9e525fe3502aeb754221ae7c9382b49f6df3feb127`.
The Go engine and C4 binding retain their section-19 hashes. All three Rust
product binaries are byte-identical to the original 919 release build; its
native package remains preserved separately and was never installed.

The actual native package was copied to administrator-controlled storage,
installed at `/usr/local`, removed with native `pkg`, verified absent and
reinstalled from the same package. Both audits verified all 913 manifest entries,
root-controlled paths, the exact manifest and package database integrity, helper
capabilities, and actual Go/tcplay runtime probes. The first audit attempt stopped
at the unsupported CLI `--version` argument after installation and integrity
checks succeeded. That original harness failure and its exact controller source
are preserved. A separate corrected continuation used `--help` and completed
removal/reinstallation; no product change was made for the unsupported flag.

Run `20261128T225451Z-967924e9` then passed against that installed package:
20 explicit CLI checks, 20 Auto checks, the real helper's three mounted
write/append/verify phases and all 32 refusal/ancestor-replacement/failed-startup
recovery assertions. All new mounts from this campaign closed normally. The
helper harness retains a legacy development-lifecycle status label; its actual
`/usr/local` prefix, native package manifest and full payload verification identify
this as the installed full product. The actual installed desktop window/storage
flow remains unqualified.

Canonical evidence:
`validation/full-product-release-20261129/20261128T224351Z-86871a55/`
(manifest `b764f255c6f6e8c2de7d5bbf4c1b148107d81da1e480a997f94307294f9565d8`),
`validation/full-product-release-20261129/native-install/`
(manifest `b75f698624b52750c1a4cc17b2e80b071939747a77766d557a5688c5e018d69d`),
and `validation/installed-go-product-20261129/20261128T225451Z-967924e9/`
(48 files, manifest `20b17ee88a292a3eb91a0e9ca85e0cfbe77f66174e98392d2de16e128f3df5a3`).
Verified private candidate archives are retained under
`/srv/build/lurker-host-finish-20261128/dragonflybsd/candidates/2e7b2a49551a/`.
No public release, main merge or push was performed.

## 21. Installed bounded-storage case stalled; no exhaustion pass

Run `20261128T230037Z-7fbb9856` uses the same installed package and a new
384MiB encrypted UFS1 backing. Create, mount and baseline file/rename/directory
sync/SQLite WAL checks passed. The new capacity guard passed with source
394,274,816 bytes and mounted 394,272,768 bytes: the 2,048-byte difference is the
required page rounding. The previous doubled-capacity bug is not reproduced.

The exhaustion phase then stalled in native buffer waits. Controller 45529
remains live with TERM/KILL pending after the existing runner's 1,200-second
stage timeout attempted to terminate its process group. Runner 45520 waited for
that uninterruptible child. An identity-checked SIGINT was sent only to the
orchestration runner; it released its active-job lock during cleanup but then
also entered a native wait. Neither this interrupt nor the timeout is a normal
storage close. The original runner result is preserved without rewriting its
unfinished status. Exact storage completion and the cause of the stall remain
unknown. No ENOSPC, resumed-write, SQLite recovery or normal-close pass is claimed.

Fixture `go-backing-ufs1-56710f027af4`, outer `/tmp/lg-outer-95311e1b5f49`,
inner `/tmp/lurker-mounts-l6g3z3pg/mount with spaces`, root session
`/var/run/lurker-folders-1300/session-45636-1795906866204188112`, monitor 45640
and worker 45643 are retained. The worker uses the installed engine as UID1300.
The source, journals, private credentials and image must remain preserved.
Known historical failed resources remain separately accounted for.

The review also found that this adapter put test reports on the same filesystem
it exhausts. That is a harness hazard requiring reports/logs outside the bounded
backing before a retry; it is not a demonstrated cause of the native wait.
Future native-storage observation timeouts must retain their operations rather
than invoke the runner's forced process-group termination. These harness changes
are pending. Guest recovery is needed before independent native validation can
continue; an orderly recovery reboot must be recorded separately from the
required payload persistence campaign. No forced unmount or additional storage
worker signal was used to manufacture a passing result.

Pre-interrupt state:
`validation/installed-go-full-storage-20261129/20261128T230037Z-7fbb9856/pre-orchestrator-interrupt.json`,
SHA-256 `67966438e193f749882ee04b706e67d67667fb859162b33155033417056e708a`.

## 22. Recovery archive verified; orderly shutdown has not completed

Before recovery, a private external archive captured the live job source,
selected job records, protected native/session journals and the new fixture's
credentials/expected application bytes. All 1,487 TAR entries were verified
against the archive inventory: regular-file lengths and SHA-256, permissions,
UID/GID/type and symlink targets. Mounted aliases and special files were skipped
explicitly. The live source was not deleted. This is neither a disk/RAM snapshot
nor evidence of a clean storage close.

Archive: `/srv/build/lurker-host-finish-20261128/dragonflybsd/private-retained/20261128T233735Z-pre-recovery-002.tar.gz`,
SHA-256 `7e060ed98faa6e7e489647ba7afeb93e0d9cce07c72817d6271ae87577238df2`.
The first archive attempt failed on a special file and is preserved separately.
The second archive's initial validator incorrectly compared full `st_mode` with
TAR permission bits; verification succeeded after accounting for TAR's separate
file type. No archived bytes were changed to obtain verification.

At 2026-11-28 23:43:51 UTC, `sudo -n /sbin/shutdown -r now` was requested on the
owned DragonFly guest. It printed `Shutdown NOW!`; SSH then timed out. The domain
remains running and repeated console captures show dirty-buffer sync warnings.
A new boot has not been confirmed. No forced reset, power-off or forced unmount
has been issued. This maintenance recovery does not qualify payload persistence.
The storage test and old retained failures remain failed/incomplete.

Receipts beside the section-21 evidence: `pre-recovery-archive.json`,
`pre-orderly-recovery.json` (SHA-256
`2cbb31b5460b9421c4fbc9fba9da616ba80c8dcf890f47f2215b9aed8a280dee`),
`orderly-recovery-request.json` and `orderly-recovery-observation-001.json`.
Console captures are private external evidence under `private-retained/`;
three captures through 23:46:16 UTC have identical SHA-256
`1dc52ed5e7cf80ba56902398d28aa970da33e01be1932540dae028b4813a5af6`.

Harness changes are prepared in the worktree to put reports/logs outside the
exhausted backing, preserve explicitly marked native operations on timeout or
cancellation, and bound ordinary termination waits. They are not yet tested or
committed; required native checks await guest recovery. The installed product
remains frozen at `2e7b2a49551a5a028383ebbbf2501365880508e8`. No new mounted
validation or unsupported backend admission is claimed.

## 23. Upstream Cryptomator route review while recovery waits

A read-only upstream review found no ready DragonFly provider in the inspected
jFUSE modules. At `f98d48e62d537965bde19e686225aa2608747333`, its module list and
platform table still cover Linux, macOS and Windows. Its documented porting
procedure uses actual platform headers and jextract, followed by a platform
annotation or a separate module when layouts differ. That is an ordinary SDK
binding path to assess; the documentation does not prove a DragonFly port works.
Sources:
https://github.com/cryptomator/jfuse/blob/f98d48e62d537965bde19e686225aa2608747333/README.md
https://github.com/cryptomator/jfuse/blob/f98d48e62d537965bde19e686225aa2608747333/pom.xml

jFUSE recommends considering jnr-fuse for other platforms. The inspected
jnr-fuse revision `8a0fe9b7d2277c57efa86faefd953fbff27ef2eb` likewise lists only
Linux/macOS/Windows; its loader defaults other OSes to the Linux route and its
FileStat layout has no DragonFly branch. In contrast, the lower-level jnr-ffi
revision `50d3c2197cc39ed23d8ce17daf183ea7ca1a914a` does recognize DragonFly.
The inference is limited: that OS detection alone does not establish a working
jnr-fuse ABI or mounted Cryptomator route. Switching libraries would still need
native layout, callback and lifecycle proof; no dependency switch was made.
Sources:
https://github.com/SerCeMan/jnr-fuse/blob/8a0fe9b7d2277c57efa86faefd953fbff27ef2eb/README.md
https://github.com/SerCeMan/jnr-fuse/blob/8a0fe9b7d2277c57efa86faefd953fbff27ef2eb/src/main/java/ru/serce/jnrfuse/AbstractFuseFS.java
https://github.com/SerCeMan/jnr-fuse/blob/8a0fe9b7d2277c57efa86faefd953fbff27ef2eb/src/main/java/ru/serce/jnrfuse/struct/FileStat.java
https://github.com/jnr/jnr-ffi/blob/50d3c2197cc39ed23d8ce17daf183ea7ca1a914a/src/main/java/jnr/ffi/Platform.java

Six exact source files and commit metadata are preserved in canonical evidence
`validation/cryptomator-upstream-route-20261129/`; `sources.json` SHA-256 is
`9ad8292d980303e7b0208c6a274ba136df12dd3041d044b66aa5381a634b96b8`.
An initial lookup of the nonexistent `master` commit ref returned HTTP422;
the successful capture resolved each actual default-branch commit first.
This review changes no pinned product inputs, revives no archived provider,
and closes no required mounted qualification. Cryptomator remains incomplete.

Guest observation `orderly-recovery-observation-003.json` again recorded SSH
timeout and the same console hash as section 22. Forced-reset approval is
pending; no reset was inferred from the automated continuation instruction.

## 24. Graceful ACPI recovery also remains uncompleted

The domain's verified configuration includes ACPI. At 2026-11-28 23:56:05 UTC,
`virsh -c qemu:///system shutdown 794e1789-501c-491b-95b6-608488ea88eb --mode acpi`
requested one alternate graceful shutdown. Libvirt returned zero and accepted the
request; this is not proof the guest completed shutdown. At 23:58:18 UTC, 133
seconds later, the same domain remained running, a bounded SSH boot query timed
out, and the console still showed the sync warnings with a later clock-service
message. No new boot or normal power-off was observed. No reset, destroy or
forced unmount was performed. The earlier forced-reset question remains pending.

Canonical receipts: section-21 evidence directory,
`orderly-acpi-shutdown-request.json` and `orderly-acpi-observation.json`.
The latter records console SHA-256
`7fa5537d8287d5ce027e18468e4b75f07b899ec43f111dcd3148d579ba3158a2`.
Native validation cannot proceed on the unavailable guest. The eight prepared
harness/support/test changes remain untested and uncommitted; their saved patch
still exactly matches the worktree and passed a reverse-application check,
SHA-256 `b8f3ba3b211fd6f89445469130c4134c09e82a83325e76ecc00869c7bd486202`.
That source-preservation check is not a native test pass. Required native checks
and atomic code commits remain pending recovery; the full assigned goal remains
unfinished.
