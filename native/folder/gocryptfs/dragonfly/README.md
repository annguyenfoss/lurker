# DragonFly gocryptfs userspace ABI batch

This is an unprivileged compile/ABI batch, not backend admission. It uses pinned
upstream gocryptfs and Go-FUSE with native DragonFly adapters. It does not use
LKL, alter a kernel or change crypto profiles. No mount, broker or live FUSE-FD
adoption is authorized by these checks. Never run `go test ./...` here: upstream
integration tests can mount filesystems. Select only reviewed pure tests.

`build.py` resumes the retained ABI002 sources without editing them. It verifies
both original-file manifests, copies the sources into a runner-owned directory,
applies `go-fuse.patch` and `gocryptfs.patch`, formats the changed Go files and
builds the engine with the existing native toolchain/cache. The transport
candidate accepts only its broker's inherited native FUSE FD and held source
directory as an ordinary user. Direct native mount/unmount remain refused;
product admission requires mounted lifecycle qualification. Dispatch the committed build recipe with
`scripts/remote-test.py start --hosts dragonflybsd --spec
native/folder/gocryptfs/dragonfly/build-recipe.json` after resource/host-lock
reconciliation. The persistent native-cache `adapters-JOB/result.json` binds
patch, pristine manifest, log and executable hashes. The recipe repeats the C
ABI probe and runs six native controls for syscall/stat/timestamp conversion,
directory cookies, malformed dirents/wire sizes, unsupported operations and the
actual request parser's native 16-byte INIT request/64-byte reply and padded
WRITE buffers. Stock DragonFly supplies a whole backing buffer while declaring
the true byte count in `fuse_write_in.size`. The adapter bounds both contiguous
and vectored writes to that count and rejects undersized payloads. The separate
`write-regression-recipe.json` reproduces the failure with the exact pinned
upstream parser before checking the corrected adapter.
The timestamp control compares native libc on the same backing filesystem.
No mounted tests run in this recipe.

`broker.c` is a native userspace candidate for a protected mount target. It
checks the sudo caller, holds the private caller-owned source with a duplicate
lock, creates a new root-protected target/state namespace, and forks only before
permanently dropping all worker UID/GID identities and supplementary groups.
The engine receives FUSE/source/readiness descriptors 3/4/5, uses its held source
as foreground cwd, and acknowledges authenticated initialization before the
broker mounts. Readiness additionally requires the actual INIT reply, installed
signal handler and captured native FSID/source/target. SIGTERM/SIGINT retain
the engine until the broker performs normal unmount. Busy or uncertain close
retains resources; success requires normal unmount plus actual owned-worker
exit zero and a synced result. No forced unmount or signal-based cleanup exists.
The protected root-only control socket accepts a reconnecting authorized helper
after the original stdin transport closes. The server checks native peer UID
and the original sudo caller; ordinary and unrelated users cannot connect.

The broker must be copied to an administrator-controlled prefix before sudo
execution, with its identified engine. This initial candidate accepts a new
`/var/run/ldf-NONCE` protected target, not arbitrary caller-controlled mount
ancestry. It is a staged native pilot, not an installed CLI/helper/desktop pass.

`pilot.py` uses the identified, root-controlled candidate and existing pinned
payload harness. It tests caller payload persistence across three mounts,
actual UID65534 list/read/write/create/control refusal with traversable
ancestors, busy native close, SIGTERM retention and reconnected normal close.
DragonFly can return EEXIST for the foreign exclusive create; the control checks
that the name remains absent and the caller can create the identical name.
The original persistence failure and its ciphertext are preserved separately.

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
