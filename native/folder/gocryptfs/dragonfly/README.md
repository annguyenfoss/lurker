# DragonFly gocryptfs userspace ABI batch

This is an unprivileged compile/ABI batch, not backend admission. It uses pinned
upstream gocryptfs and Go-FUSE with native DragonFly adapters. It does not use
LKL, alter a kernel or change crypto profiles. No mount, broker or live FUSE-FD
adoption is authorized by these checks. Never run `go test ./...` here: upstream
integration tests can mount filesystems. Select only reviewed pure tests.

`freeze.py` requires native DragonFly UID 1300, the existing Go 1.26.11 toolchain,
verified source/module caches and a new private workspace. It retains the prior
pristine compiler failure and original source manifests, then compiles/runs
`abi-probe.c`. Work/cache space may use the already identified work disk solely
as storage; no archived LKL program or library is used. Initial measured new-data
budget is 256 MiB, with 512 MiB work and 768 MiB root reserves. The freeze
records free capacity for every output/cache filesystem, directs compiler
temporary files into the new workspace, and disables Go downloads and telemetry.
It fsyncs source copies, header snapshots, manifests, the probe and their
directories before returning. Collect the complete evidence directory off-host
immediately; a missing earlier receipt is never reconstructed as a prior pass.

Native installed public headers supply dirent/stat/statfs, flags and syscall
identities. The FUSE wire header is the published unmodified stock source
`e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/vfs/fuse/fuse_abi.h`, not an installed
header. Both categories have exact native SHA-256 receipts. This distinction
matters: DragonFly wire INIT is 64 bytes, while its native directory entries
have no FreeBSD offset/reclen fields. There is no copied FreeBSD syscall number
or structure cast. Unsupported optional operations must remain explicit.

Completion of the ABI batch is separate from FilesystemSupport. Compilation or
pure marshalling tests do not establish caller I/O, FUSE readiness, close safety,
filesystem backing support or product capability. Shared core/API/stager changes
and actual transport qualification require a later coordinated review.


## Current ordinary native adapter review, 2026-11-29

The new active goal resumes the detailed remaining-work plan. `go-fuse.patch`
and `gocryptfs.patch` retain reviewed native stat/time/dirent/syscall/wire
adaptations from the prior work. They do not restore the archived allocator,
fixed held-source/readiness environment protocol or root close-authority framework.
The FD mount style is upstream Go-FUSE's existing `/dev/fd/N` interface: require
an unprivileged native process and a real inherited FUSE device, then let the
ordinary Go server perform INIT and own that descriptor. Normal unmount has no
force/lazy fallback. A refused signal-triggered normal unmount retains the Go
engine instead of exiting after failure. Actual authorized mounting and normal
close still require the existing core/helper/supervisor integration and native
mounted tests; this build recipe neither mounts nor admits a product route.

`build.py` verifies the original pinned native source inventories, applies only
these current patches in private copies, builds as the login user, compares the
native C ABI, and runs seven bounded syscall/parser/transport-rejection tests.
INIT controls include both native zero and nonzero unique IDs. Padded WRITE
controls cover vectored/nonvectored, split buffers and an overdeclared payload.
No test opens/adopts a live FUSE device or executes the archived broker. The
older `freeze.py` remains source/ABI evidence tooling, not product activation.


`native.c` is a short-lived OS API wrapper, compiled against installed native
headers. It exposes public process metadata, FUSE mount by inherited descriptors
and normal unmount relative to a held parent after checking the exact native FSID.
It has no engine, process signalling, allocator, socket server or custom close
protocol. Mutation modes require real/effective root; the executable must remain
administrator controlled before elevation. The mounting process waits for native
INIT and uses the kernel's existing bounded IPC wait. A failed/absent mount row is
never positive close proof. Existing core supervision must still verify actual
worker exit and persist the native command result before release.
