# Rationale, mechanisms and future review questions

All paths below refer to the original paths under `source/`, with `.sample`
appended. These are descriptions of the withdrawn experiment, not recommendations.

## CryFS prelocked-key arena and credential bootstrap

**Problem:** pinned CryFS's `UnswappableAllocator` calls native `mlock`/`munlock`.
The actual DragonFly login user received EPERM; a root control succeeded. The
stock source and manual restrict these operations to root. Routine encryption
and ciphertext I/O as root, or disabling locking, would violate Lurker's intended
boundary. No eligible upstream unprivileged route was established.

**Attempt:** replace that allocator with a Lurker-written pool, initialized while
still root and consumed only after dropping real/effective/saved UID/GID and
supplementary groups. The pool reserves 256 slots of 4096 bytes (1 MiB), with two
guard pages. It uses `mmap`, `mprotect`, `MADV_NOCORE`, `INHERIT_NONE`, `mlock`,
explicit zeroing and a mutex. It rejects zero/oversized/exhausted allocations,
checks PID/credentials, wipes a whole slot on release, refuses inconsistent
lifetimes and prevents forks while the pool exists. Wiped locked mappings are
unmapped after all allocations are released. The full CryFS main and allocator
were patched to use this bootstrap and lifecycle.

Sample implementation:

- `native/folder/cryfs/dragonfly/locked-arena.c` and `.h`
- `native/folder/cryfs/dragonfly/allocator.patch`
- `native/folder/cryfs/dragonfly/managed.c`, `.h`, `managed.patch`
- `arena-control.*`, `encryption-key-control.*`, `build-managed.py`

**Why withdrawn:** this is a new Lurker security-sensitive allocator/bootstrap,
not an upstream facility proven suitable for this application. Keeping crypto
algorithms unchanged and observing locked pages are insufficient guarantees.
Review would need to cover loader/static-initializer privilege, every key-owner
allocation/lifetime, concurrency, fork behavior, pool limits, failure/interrupt
paths, zeroization and dependency changes. Several live failed workers were
retained; those are not ordinary-close successes. Do not replace this with another
invented memory-lock workaround for the first release.

Primary references checked:

https://man.dragonflybsd.org/?command=munlock&section=2

https://man.dragonflybsd.org/?command=syscap_set&section=2

https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/src/cpp-utils/system/memory_nonwindows.cpp

The exact tested stock source was
`e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/vm/vm_mmap.c`.
Capability restriction is not a mechanism to grant root-only memory locking to
an ordinary account.

## Native broker and custom close authority

**Problem:** root performs native FUSE mount/unmount while the engine must run as
the caller. An engine loop's zero exit or endpoint EOF did not independently prove
normal unmount, safe key disposal or release of owned resources.

**Attempt:** a root broker holds source/target/parent descriptors, validates caller
ownership and native FSIDs, transfers fixed inherited FUSE/source/readiness FDs,
and permanently drops the worker's credentials. Managed variants create checked
null aliases for source/state. Custom prepare/cancel/commit pipes defer actual
engine destruction until native unmount succeeds. A root-only Unix socket permits
reconnection. Busy/signal/uncertain paths retain resources. A caller-target variant
uses held-parent relative unmount after ancestor replacement. Later source adds
correlated durable unmount, child-wait and terminal receipts for lost replies.

Sample implementation:

- `native/folder/gocryptfs/dragonfly/broker.c`
- `native/folder/cryfs/dragonfly/managed.c` and close controls
- `native/folder/cryptomator/dragonfly/managed.c` and close controls
- `crates/lurker-core/src/folder/dragonfly_broker.rs`

**Why withdrawn:** this is a substantial custom authority/lifecycle design even
though its syscalls are public native APIs. Retained failures exposed uncertain
wait/unmount states. The newest durable terminal-receipt/core work was not fully
compiled or qualified. Future review must justify the complete design and its
maintenance cost rather than treating individual passing controls as approval.

## Go-FUSE/gocryptfs native port

**Problem:** pristine pinned gocryptfs/Go-FUSE did not compile or provide the
required native DragonFly transport. Existing foreign ABI layouts could not be
used as native proof.

**Attempt:** native stat/time/dirent/syscall and FUSE marshalling adapters,
adopted-descriptor startup/readiness, caller-held source directory, signal retention
and broker-owned close. Fixes included zero-valued first INIT identifiers, the
native 64-byte INIT reply and bounding padded WRITE buffers to their declared
payload length. Native C/Go controls and real pilots were run.

Sample implementation:

- `native/folder/gocryptfs/dragonfly/go-fuse.patch`, `gocryptfs.patch`
- `adapter_test.go`, `write-regression.py`, native ABI/process/mount controls
- builder/stager/pilot samples in the same source directory

**Why archived with the invention:** the local platform port and custom broker
were not a released, independently established integration and had no installed
Lurker frontend/package qualification. The first release will not depend on this
local experimental port. Potentially useful ordinary fixes can be reconsidered
individually in a future explicitly authorized review.

## Cryptomator native FFM/FUSE provider and directory sync

**Problem:** no qualified released DragonFly provider was selected. Native
`mode_t`, stat/statfs fields, FUSE callbacks and lifecycle differ from other BSDs.
The upstream adapter did not register the required FSYNCDIR operation.

**Attempt:** generate Java FFM bindings from actual DragonFly C headers, derive a
platform/provider module from pinned source jars, and use libFUSE3's public
custom-I/O interface (enabled through its documented build option). A custom bridge
and deferred adapter use the broker authority protocol. Directory-sync handles
hold a native channel to CryptoFS's public `getCiphertextPath` directory and call
`FileChannel.force(true)`. `umask=077` masks group/other served attributes while
preserving stored ciphertext metadata. CryptoFS/crypto jars remain pinned and
unchanged. Later source removes fixed UID/install-path assumptions and rebuilds
ABI/bridge controls instead of consuming private old build gates.

Sample implementation:

- `native/folder/cryptomator/dragonfly/abi_schema.py`, `generate.py`, `prepare.py`
- `DragonFlyNative.java`, `DragonFlyFuseMountProvider.java`, `managed.c`
- `DragonFlyDirectorySync.java`, `DragonFlyDeferredAdapter.java`
- `qualified-abi.json`, controls and `build-platform.py`

**Why withdrawn:** the locally written platform/provider/bridge and custom disposal
contract were not a proven released upstream product route. Real pilot success
was useful evidence, but private runtime/dependency/notices and full installed
frontend qualification remained unfinished. The newest generalized builder and
bridge changes were not requalified.

## Unfinished shared-core integration

**Attempt:** native process birth/boot observation; journal schema/owner/FSID leases;
a root broker client; bounded caller-only O_EXCL/config-last ciphertext publication;
short permanently dropped-credential initializers; create/mount/close/discovery
methods; and private builder/closure integration.

Samples include all six `crates/lurker-core/src/folder/dragonfly*` files and the
shared-file changes in `patches/integration.patch.sample`.

**Limit:** these were foundations and source implementations, with no completed
DragonFly product admission, helper capability, package or installed CLI/Slint
qualification. The workspace batch was cancelled during compilation after the
user's no-invention reminder; it did not validate these later commits. They are
removed from module dispatch, session schema, trust and builders during withdrawal.
