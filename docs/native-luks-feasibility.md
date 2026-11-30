# Native LUKS feasibility and implementation order

Research recorded: 2026-12-01. Scope: LUKS1/LUKS2 on macOS, FreeBSD,
NetBSD and OpenBSD, with DragonFly BSD's existing LUKS1 route as a comparison.

Numerical scores for these pairs and the directory-engine/native-port
assessments are consolidated in the [full OS/encryption effort note](os-encryption-effort.md).

**Recommendation: investigate LUKS1 on FreeBSD first, then assess NetBSD.**
Prove a native writable storage path before attempting LUKS2 on these targets.
LUKS1 has a simpler format and a mature reusable userspace engine in QEMU.
This is an order for experiments, not a claim that a production port is easy.
LUKS2 remains the preferred default for new Linux volumes; existing LUKS2
containers must not be converted or silently treated as LUKS1.

This note records source research and proposed checks. No QEMU/LUKS native
build, mount, interoperability or fault test was executed for this assessment.
It does not change support tables, create profiles or authorize implementation.
The approved scope and profiles remain in
[ENCRYPTION.md](../DIRECTIVES/LLM/ENCRYPTION.md). The separately deferred
[macOS interoperability work](../DIRECTIVES/FUTURE_WORK/MACOS_LINUX_INTEROPERABILITY/README.md)
remains deferred.

## Eligible implementations

Use only local native facilities that are free and open source, completely
free freeware, or OS-provided, and still maintained or demonstrably mature.
Paid products/trials, anylinuxfs, WSL, VMs/microVMs, NBD transport and NFS/SMB
mount workarounds do not qualify. A local FUSE export from a native userspace
process can qualify; a QEMU virtual machine cannot. No new kernel interface,
filesystem implementation or replacement FUSE framework is proposed.

QEMU documents its standalone `luks` image format as LUKS **v1**, compatible
with Linux dm-crypt/cryptsetup. Its storage daemon runs without a virtual
machine and can expose a block node as a writable local FUSE **regular file**.
That file still needs native disk-image attachment and an inner-filesystem
mount; it is not itself a mounted directory of decrypted files.

Sources:

- https://www.qemu.org/docs/master/system/images.html#luks
- https://www.qemu.org/docs/master/tools/qemu-storage-daemon.html

The candidate chain is a standard LUKS1 file, QEMU's LUKS block driver, its
local FUSE file export, the OS's existing virtual-disk attachment, and a native
inner filesystem. Use the standalone LUKS format, not QCOW2 with LUKS encryption.
Prefer established QEMU tools over extracting an unsupported library API;
even a smaller private build needs dependency, licensing, update and packaging
review. A successful build of QEMU does not prove that its FUSE export is built
or works on that OS.

The inspected exporter selects FUSE API 31 and includes Linux FUSE protocol
definitions. Its build is conditional on the FUSE dependency. This makes native
FUSE compatibility an early investigation gate, especially outside FreeBSD;
shared Unix APIs alone do not establish a working export.

Sources:

- https://github.com/qemu/qemu/blob/master/crypto/block-luks.c
- https://github.com/qemu/qemu/blob/master/block/export/fuse.c
- https://github.com/qemu/qemu/blob/master/block/export/meson.build

Modern cryptsetup is mature, but its inspected build requires `libdevmapper.h`
and, with keyring support enabled, Linux keyring headers. Calling libcryptsetup
instead of the CLI does not remove those dependencies. A portable metadata-only
integration needs investigation; do not assume a configure switch supplies one.

Source: https://github.com/mbroz/cryptsetup/blob/main/configure.ac

## Per-pair assessment

- **FreeBSD / LUKS1 — first experiment**
  - Research: native QEMU packaging, FUSE3 and Lurker's existing `mdconfig`
    lifecycle are useful foundations. Try QEMU's local decrypted-file export
    followed by native disk attachment. The ports entry has a tools flavor,
    but package availability does not establish a usable FUSE export.
  - Dev effort: substantial integration and testing. First establish the
    exporter build, single-file mount support and writable `mdconfig` attachment
    to that file. Then implement private engine discovery, secret transport,
    ownership, source/device identity, startup and normal close. If ordinary
    upstream components work, lifecycle and fault testing should dominate;
    significant FUSE adaptation would make this code-heavy too.
  - Feasibility: the strongest first candidate, still unproven. Reusing an
    engine avoids writing cryptography; it does not supply a production backend.
  - Source: https://github.com/freebsd/freebsd-ports/tree/main/emulators/qemu

- **NetBSD / LUKS1 — second assessment, with an alternative to investigate**
  - Research: QEMU's local export would need ReFUSE/PUFFS compatibility proof.
    Separately, CGD supports AES-XTS and `cgdconfig -s` accepts the actual key
    through stdin. A possible chain is mature LUKS header unlocking, an existing
    payload-only offset device, then CGD. CGD does not parse LUKS headers itself.
  - Dev effort: investigation-heavy first. Prove identical key ordering, XTS
    tweaks/sector numbering, sector size, payload offset and accessible length
    against Linux vectors before any writable filesystem test. Identify an
    established metadata/key interface and offset provider; neither has been
    demonstrated here. Keep header/keyslot bytes outside writable payload
    access and keys out of argv, logs, files and session journals. If this
    needs a new metadata engine or device implementation, the effort becomes
    code-heavy and the proposed shortcut has failed.
  - Feasibility: plausible components, no established interoperable chain.
    CGD can potentially avoid a new userspace sector-I/O implementation; it
    does not make NetBSD LUKS support a small wrapper.
  - Sources: https://man.netbsd.org/cgd.4 and https://man.netbsd.org/cgdconfig.8

- **macOS / LUKS1 — after proving reusable storage integration**
  - Research: a native userspace engine, local macFUSE file export and
    `hdiutil` attachment are a candidate composition. Existing VeraCrypt
    integration is a reference for lifecycle handling, not proof that QEMU's
    exporter works with macFUSE or is accepted by `hdiutil`.
  - Dev effort: potentially code-heavy at the FUSE boundary, then testing-heavy
    across attachment, permissions, caching, flush forwarding and detach.
    Native arm64/x86-64 builds and private dependency packaging need separate
    qualification. Reject any route that falls back to SMB/NFS or a VM.
  - Feasibility: worth a bounded source/build assessment after FreeBSD;
    no ready native writable LUKS implementation is established by this note.

- **OpenBSD / LUKS1 — later compatibility investigation**
  - Research: existing VeraCrypt/FUSE/vnode integration demonstrates relevant
    native facilities. OpenBSD's FUSE interface is not interchangeable with
    the exporter’s FUSE3 requirements; direct QEMU export compatibility is open.
  - Dev effort: likely code-heavy if the exporter needs an OS adapter, with
    substantial testing for privilege transitions, native mount restrictions,
    synchronous I/O, provider ownership and busy-close behavior. Reuse the
    existing BSD lifecycle where its actual invariants match.
  - Feasibility: possible reuse, but materially less ready than FreeBSD.
    Stop if an eligible established native transport cannot be found.

- **FreeBSD / LUKS2**
  - Research: a proven LUKS1 payload transport could be reused. QEMU's documented
    LUKS1 driver does not supply LUKS2 metadata or Argon2 keyslot handling.
  - Dev effort: code-heavy until a mature reusable LUKS2 format layer can be
    integrated without assuming Linux device-mapper; then extensive native
    geometry, metadata, credential, error and recovery testing remains.
  - Feasibility: reassess after the FreeBSD LUKS1 proof and a concrete LUKS2
    engine candidate; not a routine version upgrade.

- **NetBSD / LUKS2**
  - Research: any CGD or userspace payload transport proven for LUKS1 might
    apply to selected LUKS2 profiles. Header/KDF support and recorded geometry
    remain separate requirements; not every LUKS2 configuration is equivalent.
  - Dev effort: code-heavy format integration plus investigation-heavy CGD
    compatibility, followed by the full native lifecycle tests.
  - Feasibility: conditional on both an eligible LUKS2 engine and transport
    proof; shared AES-XTS alone is insufficient.

- **macOS / LUKS2**
  - Research: no complete eligible native writable path was established.
    Reusable local attachment and LUKS2 format handling must both be supplied.
  - Dev effort: code-heavy format/transport integration and testing-heavy
    macOS attachment, caching, persistence and recovery qualification.
  - Feasibility: defer behind LUKS1 transport proof; that proof would not open
    existing Linux-default LUKS2 vaults by itself.

- **OpenBSD / LUKS2**
  - Research: the LUKS1 native transport question remains, with an additional
    mature LUKS2 format layer required.
  - Dev effort: code-heavy FUSE/format adaptation if existing components do
    not fit, plus substantial OpenBSD lifecycle and fault testing.
  - Feasibility: later investigation; there is no demonstrated drop-in route.

- **DragonFly BSD / LUKS2 — separate from the four new LUKS1 targets**
  - Research: Lurker already has a native LUKS1/device-mapper lifecycle.
    That removes one unknown, but the old cryptsetup-derived implementation
    does not establish modern LUKS2/Argon2 support or modern maintenance parity.
  - Dev effort: potentially code-heavy adaptation of a maintained format/tool
    layer to the existing mapper, then compatibility, flush and recovery tests.
    Do not rebuild the already working LUKS1 route as a prerequisite.
  - Feasibility: assess independently using its existing provider; a native
    mapper makes this a different problem from the other BSDs, not a free upgrade.
  - Existing evidence: [DragonFly release provenance](encryption-methods-matrix.md#dragonfly-luks1-release-provenance).

The BSDs share useful userland conventions and upstream code, but their virtual
disks, FUSE/PUFFS interfaces, permissions, flush semantics and teardown behavior
differ. An adapter can be much smaller than the engine while still requiring
most of the debugging and failure testing of a new storage backend. Separate
code volume, integration uncertainty and testing burden; an untested native
port must not receive an already-available readiness score such as 7–10/10.

## First proof and acceptance gates

1. Pin a maintained released QEMU source and dependencies, record target build
   options, and prove the local FUSE export exists. The moving upstream links
   above are research references, not reproducible build pins.
2. Use a disposable Linux-created standard AES-XTS LUKS1 file matching the
   approved LUKS1 profile. First prove byte-level reads/writes at the decrypted
   interface and correct payload bounds. Then use an inner filesystem supported
   natively by the target; Btrfs availability is a separate investigation.
3. Exercise native open, caller write, `fsync`, normal close, reopen, hash
   verification, append and another reopen. Reopen the same fixture on Linux
   and verify both directions. Prove native creation separately and check its
   header, profile and data through Linux cryptsetup.
4. Check wrong credentials, duplicate/aliased sources, private plaintext access
   through traversable parent paths, and unrelated-user denial. Determine
   whether the native disk attachment can access a user-owned FUSE export
   without exposing plaintext broadly; do not rely on automatic `allow-other`.
5. Verify busy close refuses safely and leaves the session usable. Bind source,
   exporter, virtual device and mount identities. Test daemon exit and recovery
   without detaching another session or leaving plaintext access unaccounted for.
6. Trace flush/error propagation through inner filesystem, virtual disk, FUSE,
   crypto engine and ciphertext file. Test short/failed writes and full storage;
   a clean close/reopen alone does not establish crash durability. Follow the
   project's remote validation and disposable-fixture rules.

Only after those gates should implementation expand to LUKS2, other ciphers,
keyfiles/keyslot management and physical devices. Select the next OS using the
actual first results. If a route requires excluded transport or novel kernel
behavior, record the blocker rather than treating it as routine integration.

## Relationship to earlier research

The [FreeBSD assessment](../DIRECTIVES/PLAN/NATIVE_FRESH_20261127/FREEBSD_RESULTS.md)
and [macOS assessment](../DIRECTIVES/PLAN/NATIVE_FRESH_20261127/MACOS_RESULTS.md)
record why earlier candidates did not establish a complete native writable
route. Those observations remain valid: libluksde is an experimental read-only
LUKS1 reader, userspaceLUKS warns of destructive writes, and LUKSbox's `.lbx`
format is not standard LUKS. This note adds a mature QEMU engine candidate and
an implementation order; it does not turn that candidate into a runtime pass.

Sources:

- https://github.com/libyal/libluksde
- https://github.com/tsujamin/userspaceLUKS
- https://luksbox.penthertz.com/docs/getting-started/quickstart/
