# CryFS source policy

## FreeBSD: unmodified upstream

FreeBSD builds pinned upstream CryFS 1.0.3, commit
`5d0cc36785d93e12250696a3ffc928042f2e8d61`, without source patches.
The native build configuration, host FUSE2 prerequisite, dependency checks and
license inventory remain. They do not change CryFS's storage implementation.
Packaging requires an empty patch inventory and rejects the older patched
FreeBSD artifact against this source policy.

FreeBSD no longer applies the common durability patch because matched controls
showed upstream CryFS passing NTFS/exFAT while the
patched engine failed encrypted-block hardlink publication. See
`DIRECTIVES/PLAN/NATIVE_FRESH_20261127/FREEBSD_RESULTS.md`, the matched upstream
controls. Those upstream passes are separate from the historical patched
package and reboot results; rebuilding vanilla does not transfer the latter's
durability claims to upstream CryFS. New installed-artifact qualification is
recorded separately when executed.

Vanilla retains upstream caching, synchronization and failure behavior. In
particular, the historical patched fsync/crash tests below do not establish
equivalent upstream durability or full-storage shutdown guarantees. No on-disk
format conversion is introduced by this build-policy change.

## Retained modified builds and historical durability evidence

`fsyncdir.patch` applies to stable CryFS 1.0.3, commit
`5d0cc36785d93e12250696a3ffc928042f2e8d61`. It changes persistence only;
AES-256-GCM, 16384-byte blocks, scrypt, ciphertext format, block names and
integrity/version checks remain upstream's. Linux, macOS, NetBSD, OpenBSD and
DragonFly retain their existing patch selections. FreeBSD no longer selects
this patch. The platform-qualified records supersede the early execution-state
statements below; each keeps its original source and artifact identity.

Linux also applies `linux-localstate.patch`. CryFS previously wrote the
local client identity, base-directory mapping and integrity history with
truncating streams. A rapid Arch KVM power cut left the client metadata
unreadable and normal reopen failed before accessing ciphertext blocks.
The patch uses the same atomic write and sync implementation for Linux
ciphertext blocks and local state. First publication preserves the original
client ID when two processes initialize it concurrently. Legacy client ID
migration retires the old file after publishing and syncing its replacement.
Invalid or unreadable existing state still stops mount. The patch preserves
the on-disk formats and when upstream checkpoints integrity history.

Upstream `Fuse::fsyncdir` returned success without doing any work. In addition,
file/blob flushes could leave ciphertext in `CachingBlockStore2`, and on-disk
stores used buffered stream writes without OS fsync. A successful fsync followed
by an owned daemon crash could therefore lose committed directory entries.

The patch routes directory fsync through `FilesystemImpl` and `CryDir`, flushing
the directory blob and its parent metadata through the existing blob flush graph.
New child blobs, including empty files/directories and symlinks, are flushed
before their directory entries are published. It bypasses the production
write-back **block** cache, retaining the blob caches and parallel-access layers.
Errors from file/directory fsync and other FUSE operations retain the real
`std::system_error` errno, including backing `ENOSPC` and `EDQUOT`; they are not
collapsed into `EIO`. There is no global `sync()`.

Encrypted block updates write a same-directory temporary, check short writes,
fsync it, publish by atomic rename, and fsync the prefix and root directories.
New blocks use an atomic no-clobber hard link. A per-store mutex orders create,
replace and remove operations because distinct block IDs share a prefix
directory; without it, one removal could delete the directory before another
operation fsyncs it. Reads still use atomic old-or-new ciphertext files.
A failed write leaves the old committed ciphertext intact, and ordinary failures
remove the temporary. Abrupt
process death can leave an ignored encrypted temporary; no plaintext is stored
there and no automatic repair or deletion is attempted.

This correctness-first implementation performs more synchronous I/O than
upstream and may slow write-heavy workloads. A smoke comparison on the guest's
/tmp tmpfs measured 32 SQLite FULL/WAL commits at 0.0388 seconds upstream versus
0.1792 seconds patched, and a 1 MiB write/fsync at 0.0012 versus 0.0041 seconds.
These tiny samples illustrate the I/O cost; they are not disk benchmarks.
It does not make a multi-block filesystem transaction atomic across arbitrary
power loss. Mounted existing-file write/fsync tests now demonstrate actual
ENOSPC and EDQUOT propagation, clean close after restoring reserved space, and
preservation of previous committed file/SQLite data. However, close while full
can still abort in an upstream dirty-block destructor. The supervised frontend
reports that unclean exit and retains diagnostics; it does not claim a successful
flush. Full-storage shutdown recovery and arbitrary power-loss safety remain
unqualified. Detailed retained native fixtures are in
`docs/folder-supervision.md`.

## Native verification

The Linux local-state patch at `0b412d2081606aac4c08480a4a031d6d8ce84a0f`
was built and verified on `debian-core-01`, kernel
`6.12.117+deb13-cloud-amd64`, in run `20261119T182303Z-98a23ad5`. The
engine SHA-256 is
`a3dbead4d863a6f474c310bd1e2b20a7dea3a090ab321f7261f2ccad802c00c9`.
The standalone native regression passed nine checks, including preserving
the client ID and valid metadata after a short write, and rejecting malformed
state and a different key. The staged package passed 13 CLI lifecycle checks
and 10 owned-daemon SIGKILL checks, with the file and SQLite FULL/WAL
transaction recovered. Read-only reopen of an exact `2ebae8f` fixture
preserved both its plaintext and existing local client metadata.

### Original block durability patch evidence

All runtime encryption/storage tests ran as the ordinary `adjutant` user on
`archlinux-core-01`, kernel `7.2.15-arch1-1`, on private `/tmp` fixtures. Endeavour
only compiled code. The final patch SHA-256 is
`407bde343553b88077eaec342213f4f0c5d735e148e504ed04351ed60e34a68f`;
the tested Linux backend SHA-256 is
`21cd2c9c1b8eb42f1ea3e71d7b6c0565c46f325b5da5aa61cb072da7fc12aa42`.

- The strong `scripts/test-folder-crash.py` test passed all 10 checks on that
  exact backend: atomic file rename, file and directory fsync, SQLite WAL/FULL
  with an uncheckpointed 24752-byte WAL and an open application connection,
  verified owned-daemon SIGKILL, ordinary unmount/reopen, SQLite integrity check
  and the exact committed row/file payload. Duration: 13.67 seconds. No repair.
- `durability-test.cpp` passed no-clobber creation, replacement, real kernel
  short-write `EFBIG`, preservation of the previous ciphertext and temporary
  cleanup. Eight concurrent writers repeatedly created and removed distinct
  blocks in one prefix directory (20 iterations each): the preceding candidate
  failed, and the mutex fix passed. The same test passed actual `ENOSPC` on an
  owned private 2 MiB tmpfs; that filesystem was ordinarily unmounted and removed after success. An
  ordinary host filesystem was never filled.
- The patch passed `git apply --check` against the pristine source pin, and the
  complete patched backend compiled successfully. These results are specific to
  the tested native Linux build; they do not qualify macOS FUSE.

To compile the standalone regression after a patched Conan Release build:

```sh
python native/folder/cryfs/build-durability-test.py \
  target/PATCHED_CRYFS_SOURCE target/cryfs-durability-test
```

After a Linux build with both patches, transfer the executable to the dedicated native test host, create an empty
private directory whose path starts with `/tmp/lurker-cryfs-durable-`, and pass
that directory as its only argument. `--finite-tmpfs` additionally requires that
same directory to be an already mounted tmpfs of at most 16 MiB; it refuses to
fill any other filesystem. The diagnostic does not mount filesystems, elevate,
install dependencies or run automatically during a local build.


## Retained DragonFly fixes

The native builder links the host package's Boost archives using FindBoost's
documented `Boost_<COMPONENT>_LIBRARY_RELEASE` / `DEBUG` cache variables. The
host Boost shared libraries contain RPATH `.` and fail the existing package
dependency audit. Static linkage avoids that search path without changing the
OS libraries, CryFS source or crypto behavior. Archive hashes, package ownership
and Boost notices remain in the component manifest/license inventory.
https://cmake.org/cmake/help/latest/module/FindBoost.html

The DragonFly patch selection applies the common durability patch, the existing
native memory-size query guard and `dragonfly-exclusive-create.patch`. The last
patch uses O_CREAT|O_EXCL for a new unreachable block, checks and syncs its bytes
and directory entry, and retains synced same-directory rename for replacement.
No custom locked-memory allocator, prelocked pool, credential bootstrap or managed
broker is selected. Cryptographic algorithms and the upstream key allocator are
unchanged. The qualified DragonFly route runs the trusted engine as root through
the existing shared core/helper and stock inherited-FUSE descriptor handling.

The shared core retains a bounded 180-second DragonFly CryFS startup allowance,
separate from its existing close waits. Native experimental authentication took
about 50–57 seconds in some valid cases. That measurement justifies the timeout
policy; the withdrawn allocator remains excluded. The final native package
passed 40 installed CLI checks, helper payload cycles on all five plain backing
filesystems, worker/monitor-loss recovery and ordinary reboot persistence.
Exact candidates and the interrupted/resumed exFAT case are recorded in the
host-finish ledger below. An earlier native control on kernel `e17b9176` tested
one page-aligned 4096-byte dummy mapping with unlimited soft/hard `RLIMIT_MEMLOCK`: UID1300 received `EPERM`, while root locked
and unlocked the same-sized mapping successfully. Raising the resource limit does
not remove this OS privilege requirement. The control neither ran a CryFS engine
as root nor supplied any alternative allocator. DragonFly's published manual
documents the super-user requirement:
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/lib/libc/sys/mlock.2

Native evidence and remaining work are recorded in
`DIRECTIVES/PLAN/HOST_FINISH_20261128/DRAGONFLY_REMAINING_20261129.md`.
