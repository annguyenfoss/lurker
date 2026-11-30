# External FreeBSD LKL host driver

This recipe builds a native FreeBSD filesystem tool, separately from Lurker's
private encryption backends and packages. It embeds Linux Kernel Library
filesystem code in a FreeBSD ELF process using native threads, disk I/O and
host-installed FUSE 2. It uses no virtual machine, Linuxulator or network
filesystem. The FreeBSD `fusefs` module and FUSE userspace library remain host
prerequisites.

The source is the official `filesystems/lkl` port's Linux revision
`86dd3afb590eccc1903611bdaa8bac87757eb80d`, with all seven port patches pinned
at FreeBSD ports revision `46cf3d9696491c61d91ecd22db11c7f7c1e62c24`.
`host-io.patch` applies after those patches. The full source is GPLv2; the
builder retains `COPYING` and exact source, patch, compiler and binary
identities in its output.

https://github.com/lkl/linux/tree/86dd3afb590eccc1903611bdaa8bac87757eb80d

https://github.com/freebsd/freebsd-ports/tree/46cf3d9696491c61d91ecd22db11c7f7c1e62c24/filesystems/lkl

Build as an ordinary user on FreeBSD amd64, with the port's native GCC 14,
binutils, GNU make, GNU bc, GNU stat, GNU sed, Bison, Python and FUSE 2 headers:

```sh
python3 scripts/build-freebsd-lkl.py \
  --work-dir /absolute/user-owned/build/lkl \
  --output /absolute/user-owned/output/lkl
```

The script downloads hash-pinned sources, applies exact patch contexts and
builds with one worker. It never installs packages or elevates. Administrator
installation and native qualification are separate from building; this tool
is not selected by Lurker while its existing write guards remain enabled.

The port changes provide these host I/O contracts:

- Writable virtio block devices advertise FLUSH and accept its header/status
  request shape. Regular files use native `fsync`; GEOM character providers
  use `DIOCGFLUSH`. An unsupported or failed flush remains an error. Every
  failed block request latches a per-disk failure, so a later successful flush
  cannot turn a transient failure into a successful drain.
- FUSE callbacks are serialized with mandatory foreground `-s -f`. Each pathname request
  gets its native request UID, primary GID and bounded supplementary groups.
  Native process birth and credential/group snapshots must match. Ambiguous,
  disappeared or PID-zero pathname callers fail closed. Each callback resets
  emulated credentials and clears supplementary groups, including error exits.
  Saved root exists only inside LKL; host credentials never change. Restoration
  attempts every field independently and verifies the result. Any failure
  permanently poisons further requests and the final acknowledgement; it never
  exits an attached service. Live request authentication is also required for
  genuine held-handle I/O. Dead-origin/PID-zero read, write, fsync and metadata
  operations are unsupported; cleanup-only release remains narrow.
- Kernel-held handle release and directory release close their existing LKL
  handles with cleared emulated groups even after the original process exits.
  This cleanup path performs no pathname lookup or new I/O authorization.
- Raw Linux errors are translated at the outward FUSE boundary to native
  FreeBSD errno values; missing xattrs use `ENOATTR`. Native open flags and
  `UTIME_NOW`/`UTIME_OMIT` values are translated as well.
- Normal drain restores the original LKL namespace root, performs an internal
  read-only remount fence, normally unmounts the inner filesystem, flushes the
  host backing provider, halts LKL and closes its source descriptor. A failure
  is reported, rather than being converted to successful teardown.
  The pinned halt function returns a negative error before worker shutdown and
  joining. Every client halt path checks that result: a failure retains the
  source, owned channel and status lock, reports an error, and retries at bounded
  intervals. Only halt success permits source closure, and the failure stays
  sticky even when a later retry succeeds.

The client creates a native unmounted FUSE channel and completes `fuse_new`
and LKL filesystem startup before publishing a native mount through the fixed
`/sbin/mount_fusefs -S` descriptor handoff. Its public libfuse channel wrapper
marks initialization only after the actual INIT reply is successfully sent.
The bounded monitor captures exactly one native FSID/source/target after that
initialization and helper completion. Pending signals, initialization errors
and failed sends cannot authorize a successful drain.

The driver never calls native unmount, including failure cleanup. A signal
keeps the owned service available while its mount remains attached. Before
closing its owned channel or source, it requires the captured FSID and source
to be absent from the complete native mount table and rejects a replacement at
the original target. A moved or ambiguous mount remains retained. Monitor
cancellation/join failure also retains service resources and forces an error.
The qualified published-SIGTERM control retains ready status and service, then
exits zero with drained after the later normal administrator unmount; the
signal itself is not a sticky I/O or shutdown failure.
Normal administrator unmount is the separate native action; force is never a
driver fallback. The executable is PIE with a non-executable stack.

The output records the host FUSE SONAME, trusted stable library entry point and
build-time provider hash. That hash is provenance, not a permanent byte pin
across compatible administrator security updates. The recipe verifies actual
native ELF requirements and loader resolution. It never copies FUSE into its
output. A consumer must revalidate the current administrator-controlled alias,
provider, ancestors and actual resolution before privileged execution.

For a client/host-only change, `--capture-kernel-from <completed-output>` can
create an audited kernel-object/header cache. Reuse it with `--kernel-cache`;
every original source input, compiler, generated header and configuration is
checked, only the named host-library/client paths may differ, and all host
objects are rebuilt. `--restage-from <completed-output>` writes a fresh output
without recompilation only after every original factory source input, compiler,
binary and license still matches; it refreshes current host-library provenance.
Existing output and source evidence are preserved on any mismatch.

`--freebsd-host-io-version` identifies protocol `freebsd-lkl-host-io-1`.
The optional `-o drain_status=/absolute/path` accepts only a pre-created,
single-link mode-0600 regular file owned by the invoking host UID. It opens
with `O_NOFOLLOW`, holds an exclusive descriptor lock, and initially requires:

```text
freebsd-lkl-host-io-1
<64 lowercase hexadecimal nonce characters>
pending
```

The same inode subsequently contains the unchanged protocol and nonce lines,
followed by one bounded status line:

```text
ready <pid> <birth-seconds> <birth-microseconds> <boot-seconds> <boot-microseconds>
```

The only final states are `drained` or `error`, with the same process and boot
identity. `drained` is written and synced after the LKL workers have halted and
the backing descriptor has closed. Partial records do not form an
acknowledgement. An existing ready/final file cannot be reused as a pending
lease. A consumer must also persist the expected source, mapping, session,
status-inode and process identities before trusting the acknowledgement;
the nonce string alone does not authorize encrypted transport teardown.

Native qualification must establish real host-flush forwarding and failure
propagation, ready/drain/error and stale-lease behavior, caller-created inode
ownership and modes, own-file updates, foreign-user denials, native errno
behavior, complete payload reopen cycles and normal closure. Functional
upstream direct-I/O results are retained separately from those gates.


## Kernel-domain provenance and historical scope hold

The initial scope audit held new LKL builds and admission pending dependency
classification. Existing artifacts and failed fixtures were preserved.
The final policy in `DIRECTIVES/LLM/DEVELOPMENT.md` permits established patches,
documented toolchain adaptations and ordinary userspace integration, while
excluding kernel behavior invented by Lurker, including inside embedded LKL.
The coordinator's subsequent `audits/established-integration-10fbc99/` source
review classifies these seven Ports patches as established, the Python fork
context as documented migration guidance, and the local host virtual-block,
FUSE and native-barrier glue as users of existing kernel interfaces. Eligibility
does not establish safe runtime admission: guardian integration and affected
product qualification remain incomplete, and no held job restarts automatically.

The seven pinned FreeBSD port patches are published distribution inputs:

| Target | Published port change |
| --- | --- |
| `arch/lkl/Kconfig` | PowerPC 64-bit/big-endian selection; inactive for amd64 |
| `arch/lkl/Makefile` | Extend PIC format list to PowerPC |
| `arch/lkl/include/uapi/asm/host_ops.h` | Increase saved jump-buffer storage from 32 to 128 words |
| `tools/lkl/Makefile` | Clear outer LDFLAGS for nested kernel build/install |
| `tools/lkl/Makefile.autoconf` | Extend native POSIX/FreeBSD host selection to PowerPC |
| `tools/lkl/Targets` | Omit the archive-conversion utility targets |
| `tools/lkl/lib/virtio_blk.c` | Correct 64-bit sector/capacity endian conversions |

Official source/package publication is established; it does not by itself
establish popularity or an independent runtime test for every patch. These are
separate from the local `host-io.patch`, which modifies five targets:

- `arch/lkl/scripts/headers_install.py`: a local kernel/header-build script
  change forcing multiprocessing `fork` for the native Python 3.14 build.
  The builder also performs the port's ordinary interpreter-shebang substitution.
- `tools/lkl/lib/virtio_blk.c`: local virtual block-device FLUSH advertisement,
  header/status-only request handling and a sticky I/O-error latch. These are
  kernel-boundary contract changes even though compiled in the host library;
  current durability/error controls depend on them.
- `tools/lkl/lib/posix-host.c`: local native provider capacity and host fsync/
  GEOM DIOCGFLUSH forwarding. Current raw-provider controls depend on this glue.
- `tools/lkl/include/lkl_host.h`: local host-library flush/error-query declarations.
- `tools/lkl/lklfuse.c`: native userspace FUSE/errno/credential/direct-I/O and
  checked lifecycle/halt/status integration.

No local modifications were made to `fs/btrfs`, `fs/xfs`, `kernel/` or `mm/`
C sources. The kernel uses pinned upstream `defconfig` through the existing
`KCONFIG?=defconfig`; its captured configuration hash is
`2251866a011d7ad4ed9924e2fba26d0bc8f090766e24e14742faccff555fea0f`.
It enables Btrfs and XFS and leaves UFS disabled. No tailored `.config` was
written. The native guards remain enabled pending runtime qualification.

A read-only comparison of all 63,047 pristine archive entries against the
frozen final12 input manifest found exactly the eleven content changes above
(the official/local sets overlap at virtio_blk), one equivalent PowerPC
selftest symlink normalization, and extraction permission normalization
0664→0644 / 0775→0755. No other source content changes or missing inputs were
found. The detailed audit is in the round's FreeBSD evidence directory under
`validation/kernel-domain-audit/`. Local changes are not being presented as
already published/tested mainstream patches. Independent userspace guardian,
codec and Cryptomator ABI/FFM work does not link or run LKL.


The independent `guardian-platform.h` currently supplies native PID/birth/boot
and held-source identity helpers, regular-file/GEOM barrier selection and
checked close semantics. It includes no LKL code, mount operation or completion
authorization and is not wired into the held LKL build. Its strict native C11
control passes 29 checks for process identity, missing/reaped processes,
regular-file identity/resize/replacement rejection, flush and close behavior.
The character-provider branch is compiled but is not credited as a runtime
provider/guardian acceptance result. Native stream peer-credential probes are
separate evidence; a live guardian/state-machine integration remains pending.


### Guardian worker inheritance primitive

`guardian-platform.h` now supplies a pre-thread `posix_spawn` helper with the
production contract: connected progress channel FD3 and held source FD4 only.
The guardian keeps its status descriptor CLOEXEC. Input descriptors are first
duplicated above the fixed range; child actions install null stdin, private
regular-file stdout/stderr, channel3/source4, then close all descriptors from 5.
The worker immediately marks 3/4 CLOEXEC before any potential helper execution.
Executable/environment/binding trust remains the caller's responsibility;
root execution additionally rejects writable/non-root executable ancestry.
This helper inherits native credentials; a root-to-login-worker credential
transition and driver/service integration are not implemented or qualified here.

A native multi-threaded caller is refused. If duplicate cleanup fails after
spawn, an error return preserves the positive owned child PID: callers must
retain/reap it and source/session custody. This never means that no child ran.
The native user-only controls pass 36 parent checks plus the dummy-worker FD,
stdio, group and mask assertions; the prior 29 identity/source checks still pass.
Their immutable source/log receipt is `build/guardian-platform-spawn-v2/` in
the round evidence. No LKL, FUSE, mount or device operation ran, and the helper
is not wired into the installed protocol1 tool or any crypto teardown authority.

The preceding v1 gate passed 35 parent checks. V2 publishes the output PID only
after actual spawn success and adds a real executable-not-found control; an
ENOENT result leaves no published child, while a later duplicate-close error
retains the positive owned child. Both source/log sets remain preserved.

V3 aligns production spawn results with the Mac binding: `0` started, `1`
retained owned child after setup failure, `-1` no published child. Retained
results carry a positive PID and errno; the caller must latch the failure and
retain custody, not proceed as ready. Executable dev/inode/size/timestamps/mode/
owner are compared across spawn. Native v3 passes 41 parent checks plus dummy
worker assertions, including a reported metadata change and actual-close then
reported EIO. Earlier v1/v2 scopes remain historical; only v3 uses this return
contract. No root credential transition or driver integration is enabled.

### Credential-bearing stream primitives

`lfbg_stream` supplies bounded 512-byte common-codec framing for an already
captured expected native peer. Enable `LOCAL_CREDS_PERSISTENT` on both endpoints
before any write or worker spawn. Each native `SCM_CREDS2` write must match the
expected PID, real/effective UID and a fresh PID/birth/boot snapshot. Partial
reads may continue one authenticated write; credentials are not assumed to
arrive again for each read. Ancillary descriptors, unknown/truncated controls,
partial EOF, malformed frames and fixed monotonic deadline expiry fail closed.
Received rejected descriptors are closed. Output is unchanged on failure.

Public requests require a live peer. Private progress additionally requires the
same owned child's native parent identity, and permits its still-unreaped
zombie identity so queued READY/DRAINED frames and EOF can be drained before
`waitpid`. Reaped or missing identities fail; EOF never proves successful exit.
The common runtime still owns the actual wait result and completion policy.
Fresh random request nonces and exact immutable/native binding checks correlate
replies; neither decoded clean bytes nor a status file authorize detach.

The strict native user-only IPC v2 gate passes 663 checks across 10 cases,
including duplex/fragmented frames, queued zombie progress, wrong writer,
descriptor rejection, partial timeout/EOF and stale reply correlation. Existing
29 identity and 41 spawn checks pass with the same header. The first IPC attempt
failed compilation at a codec argument-order mistake; its immutable failure is
retained separately. Evidence is `build/guardian-platform-ipc-v1/` and `-v2/` in
the round's FreeBSD bucket; all dummy children are reaped.

These are transport primitives, not a complete service. Service deadlines and native teardown
callbacks and driver integration remain
unimplemented or unqualified. No LKL, FUSE, provider ioctl, mount or encryption
operation runs in these controls; no production completion authority is enabled.

### Guardian-only status writer primitive

`lfbg_status_persist` writes a common frame through a CLOEXEC duplicate of the
guardian-held status descriptor. It checks the captured device/inode/owner,
single link, mode 0600 and bounded regular-file size, then requires complete
positioned writes, exact truncation, fsync, repeated identity and checked writer
close. The original custody descriptor stays open on every result. A close
error is never retried or converted to success; the common state machine must
latch any failed persistence result. The worker inherits neither descriptor.

Native regular-file controls pass 570 checks, including actual fsync/close
followed by injected EIO: a valid clean-looking frame remains readable, but
persistence still fails and the original exclusive lock remains held. Partial
write failure, extra link, mode change, read-only descriptor, wrong inode,
oversize and invalid message are also refused. All prior identity/spawn/stream
controls pass on the same header. Evidence is `build/guardian-platform-status-v1/`.
These writer results are not live completion authority; service/common-runtime
callback wiring and native teardown remain separate work.

### Accepted public peer discovery

Enable listener credentials before publishing/listening. The pinned native
`unp_copy_peercred` inherits the listener's credential request into the new
accepted socket before an early client write:

https://github.com/freebsd/freebsd-src/blob/bb03631fe3b7/sys/kern/uipc_usrreq.c

`lfbg_public_receive_first` takes the expected UID from held session policy,
checks native `getpeereid`, then captures the first write's actual SCM_CREDS2
PID/real/effective UID and live birth/boot before decoding a full frame. Later
fragments and requests use that same captured peer. The decoded request never
chooses the authorized UID. Empty, partial, disconnected, dead or mismatched
peers fail; this does not replace full session/native binding and nonce checks.

Native public v2 passes 646 checks across six cases: client data queued before
accept, fragmented first frame, wrong UID, dead peer, setting the option too late,
and partial timeout. V1's dead-peer assertion expected ESRCH, while getpeereid
correctly refused earlier with ENOTCONN; that failed test is preserved. Only the
test expectation changed in v2, and passing identity/spawn/stream/status results
from v1 retain their original identities. All six v2 dummy children are reaped;
no guardian remains. Evidence is `build/guardian-platform-public-v1/` and `-v2/`.
Actual service/runtime integration remains pending.

### Private endpoint custody

`lfbg_endpoint_create` uses the existing public FreeBSD `bindat` API relative
to a held canonical caller-owned mode-0700 directory, without changing cwd.
It never removes an existing socket or file. Listener credentials are enabled
before bind/listen; the node is mode 0600 and listener/directory FDs are CLOEXEC.
Capture and repeated checks bind the named directory, held directory, socket
node and native listener descriptor identities. A moved/replaced directory,
socket or descriptor is refused rather than adopted or removed.

https://github.com/freebsd/freebsd-src/blob/bb03631fe3b7/lib/libsys/bindat.2

The create result distinguishes ready (0), retained after bind publication (1),
and no owned endpoint (-1). A retained result keeps descriptors for explicit
reconciliation. Endpoint close is only for an independently authorized,
quiescent service: it grants no worker or storage completion authority.
Native v1 passes 66 checks. V2 adds listener descriptor identity and CLOEXEC
checks, passing 75 checks including replacement-descriptor refusal. Previous
identity29/spawn41/stream663/status570/public646 results retain their native v1
scope because only endpoint helpers changed. Tests explicitly restore the same
held original objects to finish their fixtures; production never auto-adopts a
new path. Evidence is `build/guardian-platform-endpoint-v1/` and `-v2/`.
Both dummy clients are reaped and only owned test socket names are removed.
The actual service loop, common callback wiring and native teardown remain
pending; no LKL/FUSE/mount/device operation or production admission is enabled.

### Opt-in terminal retirement

The FreeBSD service composition can opt into terminal retirement after its
verified native bootstrap transfers a held executable descriptor. Default
phase-A RETIRED replies remain replayable. The opt-in path is separate from
storage release: the caller first obtains live RELEASED_CLEAN and confirms
outer detach before sending RETIRE. Final status persistence, progress/status/
executable closes, exact socket unlink, directory sync and listener/directory
closes are checked. Failed closes are never retried.

The terminal client registers the exact live PID/birth/boot with native
kqueue EVFILT_PROC/NOTE_EXIT before sending RETIRE. FreeBSD supplies wait-format
exit status in the event's data field. It requires a nonce/binding-matched
RETIRED reply, sends the identical authenticated RETIRE frame as a terminal
acknowledgement on that connection, and requires actual native exit0. The
acknowledgement keeps the server alive through full credential-checked receipt;
only that final ACK send relies on the registered exit event for its subsequent
lifetime check. No shared native/lkl v2 wire format changes are made. EOF,
process disappearance, a released flock or visible final file cannot substitute.

https://github.com/freebsd/freebsd-src/blob/bb03631fe3b7/lib/libsys/kqueue.2

`guardian-terminal-control.c` exercises parent and sibling clients, stale birth,
actual-close-then-EIO, service exit1/SIGTERM, missing/wrong ACK and delayed exit.
The terminal reply output stays unchanged on any failed exchange. All storage
and native mount outcomes in these controls are explicitly fake; workers and
regular files are disposable. Standalone trusted bootstrap, credential
transition, real LKL/native provider callbacks, persisted product sessions and
frontend admission remain separate qualification gates.

### Regular-file standalone guardian pilot

`scripts/build-freebsd-lkl.py --guardian` adds a separate userspace-only patch
after the pinned host-I/O adaptation and binds seven explicit native guardian
headers into the source manifest. The default legacy build is unchanged.
Kernel-cache reuse admits only those named host headers and existing host/client
paths; changed or removed kernel/build inputs remain rejected. The pinned Ports
kernel object, generated kernel headers and configuration are reused unchanged.

The regular-only first pilot used `freebsd-lkl-guardian-1`. The provider prototype
now reports `freebsd-lkl-guardian-2` through `--freebsd-guardian-version`, with
`--guardian-v2 PRIVATE_DIRECTORY SOURCE TARGET TYPE` and the private
`--worker-v2 SOURCE TARGET TYPE` inheritance entry. Only login-user regular-file
sources are accepted by that original entry.
The worker verifies its own executable hash, actual parent/worker birth/boot,
private channel and held source4 against BIND before starting FUSE/LKL. It
consumes that exact descriptor without reopening a source pathname. Status
stays guardian-only; helpers inherit neither status nor progress/source handles.

The actual native INIT reply and owned mount-helper exit precede READY. Worker
and guardian independently capture the native FSID/source/target/type/owner and
writable flags. A copied cached table is accepted only when its row count equals
raw counts before and after; skipped/busy/truncated/duplicate tables fail shut.
Complete-source/FSID/target absence and restoration of the held original underlay
are checked separately from actual worker wait and custody release.

The existing credential reset, filesystem sync, read-only fence, inner unmount,
host flush, checked existing halt, source close and I/O/signal policy outcomes
supply explicit v2 completion bits. Any failure prevents DRAINED/exit0 authority.
No kernel shutdown hook or ABI field is introduced. `--rpc-v2 DIRECTORY
query|close|retire` reads a private status file only as pilot discovery context;
each result still requires live native peer/binding/nonce authentication and
terminal RETIRE additionally requires the ACK/native-exit contract above.

This is a component pilot, not product admission. The core must independently
persist source/status/process/boot/component custody before launch, and native
GEOM geometry/flush plus root-to-caller transition need their own real evidence
before encrypted Btrfs/XFS or frontend guards can be removed.

### Root guardian and delegated native provider prototype

The separate `--guardian-root-v2 DIRECTORY PROVIDER TARGET TYPE CALLER_UID` entry
requires actual root, a root-controlled executable and private-directory ancestry,
and a root-owned non-group/other-writable native `/dev/mdN.eli` character provider
with exact 512-byte logical geometry. This limited prototype targets fresh owned
GELI file providers; core/device admission remains guarded. Physical-sector size
stays unknown instead of substituting stripe size. Jailed mount views are refused.

Root retains source/status/public-RPC custody. The same real worker PID first
seals inherited3/4, verifies its administrator-controlled image, resolves the
caller and groups through the native account service, discards account lookup
descriptors, and sets all real/effective/saved UID/GID values to the caller.
Those IDs and a bounded group vector are checked before BIND or LKL/FUSE startup.
The guardian waits for that measured native UID transition before binding the
owned child. The worker verifies the inherited character descriptor's identity,
capacity and 512-byte geometry without reopening it or changing provider modes.

The payload UID in common v2 is distinct from the root guardian/public peer UID.
Status, endpoint and `--rpc-root-v2 DIRECTORY query|close|retire` are root-only;
kernel per-write credentials authorize the actual root RPC peer independently
of decoded payload UID. Character custody uses the held native GEOM descriptor,
checked DIOCGFLUSH and checked close, rather than pretending regular-file flock
evidence proves a character-provider lease. Live completion, actual owned wait,
global native absence and terminal ACK/native-exit requirements are unchanged.

This code requires actual saved-ID/group, native geometry/flush, busy-provider,
encrypted persistence and installed-prefix evidence before product integration.
The regular-file pilot and this root/provider prototype do not replace the final
CLI/helper/desktop package and filesystem/device qualification gates.

The separate `--rpc-root-bound-v2 DIRECTORY query|close|retire` entry in native
marker `freebsd-lkl-guardian-3` requires one independently persisted 512-byte
RUNNING context on stdin followed by EOF within five seconds. It refuses partial,
oversized, malformed or completed contexts before contacting the guardian.
The current status must match that saved session nonce, boot, component hash,
guardian/worker identities, source/status/geometry and all four native identity
words. State/progress and fresh request nonce may advance. The actual result
still requires live per-write peer credentials, exact binding/request correlation,
and native terminal exit status for RETIRE. A saved file alone supplies no release
authority. Product core must first persist this context after checking its
independent launch/source/target/component identities; that integration remains
guarded. The discovery-only prototype RPC remains available for native controls.

The optional native spawn primitive `lfbg_spawn_worker_native` reserves FUSE5
in addition to channel3/source4. It is root-only and accepts only a native
read-write FUSE character descriptor, distinct from every input. The private
worker must seal all three before account lookup/drop; no descriptor6 or higher
may reach the engine. The default spawn/prepare wrappers still inherit only3/4.
This primitive alone does not enable a privileged mount or change admission.

Worker bootstrap preparation distinguishes payload/underlay UID from native
mount owner. The opt-in root-mount role seals FUSE5 before account lookup, keeps
only3/4/5 after dropping every host ID, and uses existing v2 HELLO(request) and
REPLY(STARTING) on the authenticated private channel. The worker requests a fixed
native mount only after constructors/LKL startup and requires the exact bound,
nonce-correlated acknowledgement before READY. No worker wait/clean flags are
borrowed to describe the live helper. The guardian must independently supervise
its own native helper and actual mount. Default roles and common v2 stay
unchanged; the privileged mount runtime/entry point is not enabled by this
preparation alone.

The service's optional private bootstrap callback is disabled by default and
never runs for a public client. An opted-in root native FUSE descriptor remains
guardian-owned until actual worker completion, owned wait0 and native absence
permit the ordinary source-close stage. That stage validates and checked-closes
the FUSE descriptor before the crypto source; an uncertain close is not retried.
Terminal retirement rejects any remaining native FUSE custody. Root-mount
watchers independently require native owner0 and nosuid while their original
underlay/payload owner stays the caller.

Native marker4 adds `--guardian-root-v3 DIRECTORY PROVIDER TARGET TYPE CALLER_UID`
and its private `--worker-root-v3` entry. Root opens the native FUSE connection
and inherits it as FUSE5 alongside channel3/source4. Every actual worker host ID
drops to its caller before BIND/LKL. After LKL startup the authenticated private
HELLO triggers only `/sbin/mount_fusefs -S` with fixed rw/nosuid/emptydir/
allow_other and exact source-name options. Target ancestors must be root-owned,
non-writable and non-symlinked; only the empty leaf belongs to the caller. A
user-writable ancestor, including a direct leaf in `/tmp`, is refused for this
privileged pathname operation. Administrator-provisioned traversable parents
with caller-owned0700 leaves provide the supported native bootstrap target.

The guardian owns the native helper, requires its actual wait0 and its own
native mount capture before acknowledging the private request. The worker serves
INIT while its monitor awaits that acknowledgement, then independently captures
the mount before READY. The FUSE userspace `allow_root` filter admits its caller
and root; only the root native helper uses kernel allow_other. Mount owner0 and
nosuid are independently checked by both watchers, distinct from payload and
underlay UID. A helper error, missing acknowledgement, wrong identity or later
native error remains sticky and retains custody. The original regular and
root-v2 prototypes stay available with their previous default roles. Real
marker4 root-access/ownership/lifecycle evidence is required before product
admission; adding this entry alone does not qualify it.

### GELI and VeraCrypt container and data-partition product route

The current core requires marker5 for writable XFS/Btrfs GELI file containers and inspected data partitions, with native
512-byte geometry and the persisted root Registry lease. Native/core bootstrap,
new-root initialization, public cleanup and recovery controls passed before this
route was enabled. Installed CLI/helper/desktop/package qualification is recorded
separately in the host-finish report. The packaged unsupervised driver's writable
path stays refused.

Build with the reviewed `scripts/build-freebsd-lkl.py --guardian` recipe above
as the login user. Inspect its `host-tool.json`, source/patch/kernel pins and
native FUSE dependency before installing. The administrator installs only the
finished ELF into protected ancestry, then verifies the installed copy against
the manifest's `binary_sha256` and checks its marker:

```sh
sudo install -o root -g wheel -m 0555 /absolute/output/lkl/lklfuse /usr/local/sbin/lklfuse-host-guardian
sudo /usr/local/sbin/lklfuse-host-guardian --freebsd-guardian-version
```

The marker must be `freebsd-lkl-guardian-5`; an old stock lklfuse binary cannot
satisfy this contract. The driver and native FUSE remain external dependencies,
not private Lurker encryption engines. Every privileged executable and ancestor
must be administrator-controlled. No user-owned build executable is elevated.

Provision a new, empty mountpoint leaf owned by the login account, mode0700,
below a root-owned0711 or0755 parent with protected root-owned ancestry. All
ancestors must permit the login account to traverse them. A direct `/tmp` leaf
or a target inside a user-writable home directory fails the privileged native
pathname checks. Do not change an existing filesystem root to satisfy this
precondition. `/var/run` targets must be reprovisioned after reboot. Lurker's
new-format initialization uses its own journaled `/var/run/lurker-init` parent;
ordinary open uses the requested preprovisioned target and preserves filesystem
metadata. The helper advertises `freebsd_native_guardian_protocol=1`; desktop
checks it before sending native/Auto requests or credentials.

Native marker5 prepares the additional documented character-provider transports:
canonical `/dev/mdN` for the private VeraCrypt vnode mapping, and single-component
GEOM `.eli` names for separately inspected physical GELI providers. This is a
pathname syntax gate only. Every provider still requires realpath equality,
root-controlled character-device identity, exact native512 geometry, held source
custody and the same checked native flush/close sequence. Raw unrelated disks,
noncanonical md numbers, nested device aliases and paths outside `/dev` are
rejected. The shared v2 protocol and audited embedded kernel are unchanged.
The preceding installed GELI qualification retains its marker4 artifact identity.
The current core's marker5 transition requires its own GELI regression. Its
internal VeraCrypt lease additionally binds the existing encrypted source and
auxiliary-generation/kernel-md recovery proof; an absent mapper is accepted only
after a live completed drain and that independent recovery verification. The native/core GELI and VeraCrypt container controls passed all twelve cycles
before VeraCrypt file admission was enabled. Installed product qualification
remains separate. Native/core physical controls subsequently passed all twelve GELI/VeraCrypt XFS/Btrfs cycles under the owned serial/GPT plan.

Physical-provider core preparation additionally fingerprints the saved GPT/serial/
geometry proof inside the guardian lease. Source identity and native crypto
mapping are verified before reserve, and the current physical proof is verified
again before recovery. Only actual root-controlled512 character providers are
eligible; native .eli capture accepts a physical canonical GEOM name only for a
session already carrying that physical proof. After native/core device qualification, public Create and mount use this same guarded path. The private VeraCrypt device engine must advertise freebsd_device_flush_protocol=1: its held character source uses native DIOCGFLUSH, while regular files retain fsync. Installed CLI/helper, package and desktop results retain their own candidate identities in the host-finish report.
