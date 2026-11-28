# DragonFly CryFS allocator candidate

This is a native dummy-key control, not CryFS admission. The native upstream
caller `mlock` failure remains a required negative control. The candidate locks
and touches an empty guarded, non-core, non-inherited 1MiB mapping as root, then
requires permanently caller real/effective/saved UID/GID and supplementary groups
before any key allocation. Key slots never fall back to ordinary heap memory.
Each release wipes its whole locked page; exhaustion fails. Final unmapping
follows a locked wipe after all allocations have been released. Any attempted
fork while the arena exists terminates before creating a secret-bearing child.

Initialization, caller admission and final destruction must occur serially before
and after worker threads respectively. Allocation/release are synchronized. A
single implementation instance must be linked into the eventual engine; a copy
per translation unit would violate the lifetime contract. The fixed arena size
and maximum allocation are candidate limits to verify against actual CryFS use.

The control checks dummy-key zeroing/reuse, size and double-release refusal,
exhaustion, concurrent allocation/release, live-allocation close refusal,
permanent credential drop, fork refusal, final unmapping and the raw caller
`mlock` error. Build and execute it only on DragonFly through the supplied remote
recipe. Elevation executes only the verified administrator-installed binary.
Actual CryFS key lifetimes, startup/confinement, caller I/O, adopted FUSE transport
and mounted persistence remain separate gates.

The host-finish report records the subsequently passing full-engine pilots on
HAMMER2, encrypted ext4 and UFS1, including namespace, privacy, busy/signal,
reopen/append and all owned-worker exits0. Product admission and packaging remain
separate. `exclusive-create.patch` fixes new-block publication while preserving
synced atomic replacement of existing blocks; the full engine uses it.

The shared folder builder now has a source-build candidate for DragonFly CryFS.
It applies the pinned common/platform/allocator/managed/publication patches and
adds the native C bootstrap to the ordinary upstream CMake executable. It builds
without the historical private archive cache, records source/header/submodule
identities and gathers package/static-vendor notices. The matching stock kernel
source `sys` directory is a build input supplied with
`LURKER_DRAGONFLY_KERNEL_HEADERS`; no kernel is built or changed. FUSE remains an
external prerequisite. It stages eligible DPorts libraries privately and verifies their loader resolution;
the native FUSE library and base-system runtime remain external. This shared build
and its private closure still require native validation and an identified trusted
broker before installed use.
