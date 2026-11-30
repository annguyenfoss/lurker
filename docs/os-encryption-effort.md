# OS/encryption feasibility and development effort

Assessment consolidated: 2026-12-01. This records the full original 18-pair
WIP/Planned discussion, plus the five securefs pairs now Planned in the README.
Windows, EFS and BitLocker are excluded. Four original pairs have since gained
native Lurker qualification; retaining them makes that progress explicit.

These are engineering judgments reconciled against the latest recorded evidence,
not measured probabilities or quotations of earlier provisional ratings. They
supersede optimistic estimates that treated a missing native port as ordinary
integration. No new backend build or storage test was run for this document.
Current qualification and its exact artifact boundaries are in
[support-status.md](support-status.md); approved scope and profiles remain in
[ENCRYPTION.md](../DIRECTIVES/LLM/ENCRYPTION.md). This assessment does not change
README support cells or the separately frozen filesystem-support scores.

Only local native routes qualify: free/open-source software, completely free
freeware, or OS-provided facilities, with active maintenance or established
maturity. Exclude paid/trial products, anylinuxfs, WSL, VMs/microVMs and network
mount workarounds. Established local FUSE/PUFFS and native virtual disks qualify.
A mature crypto engine does not establish a working OS transport or production
lifecycle. Native ports include debugging, OS-specific adaptation, regression
testing and maintaining those changes across upstream and OS updates.

## Score meaning

Higher **Feasibility** means closer to an existing usable native implementation,
with less missing platform engineering. It is not a security rating, work
completion percentage or estimated chance of eventual success.

- **10/10:** established native engine already usable on this OS, or qualified
  Lurker implementation within its stated scope. Integration and tests still
  take work; Linux LUKS and macOS/Linux VeraCrypt are reference examples.
- **8–9/10:** native implementation exists; remaining work is primarily normal
  integration/qualification or known restrictions and prerequisite handling.
- **6–7/10:** substantial integration remains, but key native interfaces are
  demonstrated and no major new platform layer is missing.
- **4–5/10:** a real native adapter/port is required. Mature reusable engines
  and related native precedents make it credible, but code and testing are hard.
- **2–3/10:** several critical interfaces or an eligible writable engine path
  remain unproved; substantial code and investigation precede qualification.
- **0–1/10:** no credible complete route under the constraints, or a route
  depends on a currently missing prerequisite with no established substitute.

Scores summarize current evidence. An unsupported OS is not automatically 0/10;
conversely, porting a mature engine does not justify 7–10/10. Code-heavy means
we must implement/adapt a material boundary; testing-heavy means reusable code
exists but persistence, permissions, concurrency and recovery dominate the work.
Both can apply to the same pair.

## Pair assessments

- **macOS / LUKS1**
  - Research: QEMU has a mature standard-LUKS1 userspace engine and local FUSE
    file export without a VM. macFUSE plus `hdiutil` is a candidate composition,
    not a demonstrated native LUKS mount. See the [LUKS investigation](native-luks-feasibility.md).
  - Dev Effort: high, initially code/investigation-heavy at the exporter and
    disk-attachment boundary; then testing-heavy for caching, flush/error
    propagation, permissions, busy detach and native architecture packaging.
  - Feasibility: **3/10** — reusable engine, unproved writable native chain.

- **macOS / LUKS2**
  - Research: no complete eligible native writable implementation was
    established. QEMU's documented LUKS1 support does not supply LUKS2.
  - Dev Effort: very high, code-heavy mature LUKS2 metadata/KDF integration plus
    the unproved macOS payload transport, followed by full lifecycle/fault tests.
  - Feasibility: **2/10** — missing format integration and transport proof.

- **macOS / securefs**
  - Research: upstream supplies a native macOS/macFUSE route and a maintained
    release. Reuse the engine; no native engine port is indicated. Local macFUSE
    meets the transport constraint. Source: https://github.com/netheril96/securefs
  - Dev Effort: moderate, mainly Lurker integration and testing: private build,
    credential input, mount readiness, identity-checked close/recovery and app
    workloads. Qualify version compatibility; securefs 2 changes macOS xattr
    handling. No Lurker native qualification is claimed yet.
  - Feasibility: **10/10** — an existing native engine, not completed Lurker support.

- **Linux / securefs**
  - Research: upstream documents ordinary Linux FUSE operation. Reuse its
    existing create/mount implementation rather than writing an encryption engine.
  - Dev Effort: moderate, integration/testing-heavy: fixed format policy,
    private packaging, safe credential transport, session ownership, readiness,
    normal/busy close, recovery and persistence on selected backing filesystems.
  - Feasibility: **10/10** — existing native engine; Lurker integration remains.

- **FreeBSD / LUKS1**
  - Research: native QEMU packaging, FUSE3 and the existing `mdconfig` lifecycle
    make this the first LUKS experiment. QEMU's tools package does not prove
    that its local FUSE file export builds or can back a writable md device.
  - Dev Effort: high, investigation/code-heavy until that chain works, then
    testing-heavy across flushes, errors, ownership and teardown. Reuse the
    mature LUKS1 engine and BSD lifecycle, not Linux-specific mapping calls.
  - Feasibility: **4/10** — best first LUKS candidate, still an unproved integration.

- **FreeBSD / LUKS2**
  - Research: a proven LUKS1 payload transport could be shared, but a mature
    LUKS2 metadata/KDF layer still needs a native integration. Modern
    libcryptsetup retains device-mapper/build dependencies.
  - Dev Effort: very high, code-heavy format/tool adaptation plus transport,
    geometry, metadata, credential, persistence and recovery qualification.
  - Feasibility: **2/10** — two major unproved boundaries; not a LUKS1 switch.

- **FreeBSD / CryFS**
  - Research: already implemented with recorded native lifecycle coverage.
    The latest builder uses unmodified upstream 1.0.3. Earlier NTFS/exFAT
    publication failures came from the withdrawn Lurker durability patch.
  - Dev Effort: remaining work is testing/packaging-heavy, not a native port.
    Preserve the new vanilla build's provenance; old patched-package
    shutdown/crash results do not qualify the replacement engine. Match each
    support claim to the actual vanilla or earlier installed-artifact evidence.
  - Feasibility: **9/10** — working native engine and integration; qualification
    must retain the boundaries between the earlier and replacement artifacts.

- **FreeBSD / Cryptomator**
  - Research: already implemented and natively qualified using the private
    Java runtime and FreeBSD FUSE provider. The missing-provider port is no
    longer future work. See [FreeBSD evidence](support-status.md#freebsd).
  - Dev Effort: low new porting effort within the qualified scope; maintenance
    and regression testing remain for FFM layouts/callbacks, JVM shutdown,
    managed native close, backing filesystems and packaged helper/frontend use.
  - Feasibility: **10/10** — an existing qualified implementation, with scoped evidence.

- **FreeBSD / securefs**
  - Research: upstream explicitly documents FreeBSD's FUSE dependency, unlike
    a generic claim that every BSD works. Native build support is credible;
    current Lurker qualification is still absent.
  - Dev Effort: moderate, predominantly integration/testing-heavy if the
    documented build works unchanged. Check dependencies, credential input,
    caller access, timestamps, fsync, backing features, busy close and packaging.
  - Feasibility: **9/10** — documented native route; verify the chosen artifact.

- **OpenBSD / LUKS1**
  - Research: VeraCrypt proves relevant native FUSE/vnode facilities, but
    QEMU exporter compatibility and writable attachment remain unproved.
    Newer upstream FUSE protocol changes do not establish this complete chain.
  - Dev Effort: very high, code/investigation-heavy transport adaptation,
    then testing-heavy privilege transitions, mount restrictions, flushes,
    synchronous I/O, busy close and recovery on the actual supported release.
  - Feasibility: **2/10** — engine reuse exists; native transport is a major unknown.

- **OpenBSD / LUKS2**
  - Research: the unresolved local payload route also needs a mature native
    LUKS2 format integration; no complete eligible writable chain was established.
  - Dev Effort: very high, code-heavy format and transport work before full
    native testing. Do not substitute a new kernel implementation or network mount.
  - Feasibility: **1/10** — the weakest current LUKS candidate, not a proof of impossibility.

- **OpenBSD / gocryptfs**
  - Research: the pinned gocryptfs 2.7 uses go-fuse v2. Newer go-fuse v3 has
    an upstream OpenBSD adapter, and gocryptfs master now uses v3, providing
    a better reuse candidate than starting a transport from zero. Its upstream
    notes target OpenBSD 8.0 snapshots and document root-only testing, missing
    operations and mmap limitations. This does not qualify the assessed host.
  - Dev Effort: high, code/adaptation-heavy dependency and release compatibility
    work, then testing-heavy create/rename/locking, owner access, privilege drop,
    fsync, close and daemon failure. First verify an eligible released OS/tool
    combination; do not silently require an experimental kernel or snapshot.
  - Feasibility: **4/10** — a concrete upstream adapter now exists, with material gates.
  - Sources: https://github.com/hanwen/go-fuse/blob/master/openbsd/README.md and
    https://github.com/rfjakob/gocryptfs/blob/master/go.mod

- **OpenBSD / CryFS**
  - Research: already implemented and natively qualified on UFS1/UFS2/NTFS
    backings, with confinement and identity-checked lifecycle. exFAT fails the
    required safe publication path and is outside this qualified scope.
  - Dev Effort: mostly maintenance/testing within existing scope. Keep the
    privilege/confinement boundary and busy-close behavior intact. An exFAT
    restriction is not evidence that the whole engine needs porting again.
  - Feasibility: **9/10** — a working native integration with a known backing limit.

- **OpenBSD / Cryptomator**
  - Research: mature CryptoFS/cryptolib code and completed FreeBSD/DragonFly
    FFM-provider work can be reused. No qualified OpenBSD provider exists in
    Lurker; upstream jFUSE's supplied layouts do not establish one.
  - Dev Effort: high, code-heavy native ABI bindings, provider selection,
    callback/errno handling and mount authorization; testing-heavy JVM/native
    lifecycle, caller privacy, locks, flushes, busy close and recovery. A Java
    runtime alone does not solve the native filesystem boundary.
  - Feasibility: **4/10** — a substantial provider port with useful precedents.

- **OpenBSD / securefs**
  - Research: reuse the mature C++ engine and existing native FUSE facilities.
    Upstream's broad BSD wording is not a demonstrated OpenBSD implementation;
    its explicit FreeBSD instructions cannot establish OpenBSD compatibility.
  - Dev Effort: high, initially code/investigation-heavy build and FUSE API
    adaptation; then testing-heavy privileges, caller access, unsupported
    operations, backing semantics, concurrency, normal close and failure cleanup.
  - Feasibility: **5/10** — plausible C/FUSE adaptation, not a ready native package.

- **NetBSD / LUKS1**
  - Research: QEMU/ReFUSE compatibility is open. An alternative combines
    mature LUKS header unlocking, a payload-only offset device and native
    AES-XTS CGD with a raw key. CGD itself does not understand a LUKS header.
  - Dev Effort: high, investigation/code-heavy proof of key ordering, sector
    origin, tweaks, geometry, offsets and a usable metadata/key interface.
    Then test header isolation, secret handling, flush/error forwarding and
    recovery. The proposed CGD composition has not been demonstrated.
  - Feasibility: **3/10** — relevant OS crypto exists, but compatibility is conditional.

- **NetBSD / LUKS2**
  - Research: native AES-XTS is only the payload primitive. A mature LUKS2
    header/KDF implementation and matching storage geometry are still required.
  - Dev Effort: very high, code-heavy format integration plus the unproved
    CGD/userspace transport, followed by extensive native interoperability and
    failure testing. A working LUKS1 profile would not validate all LUKS2 layouts.
  - Feasibility: **2/10** — missing format integration and transport proof.

- **NetBSD / VeraCrypt**
  - Research: reuse VeraCrypt's mature crypto/format engine and FreeBSD/OpenBSD
    adapters. NetBSD is absent from the upstream supported-OS list; the pinned
    build fails platform selection. PUFFS/librefuse and vnode disks provide
    ingredients, not an existing VeraCrypt port.
  - Dev Effort: high, real code-heavy OS/build adapter work for dependencies,
    discovery, FUSE and vnode attachment, plus testing-heavy partial startup,
    ownership, flushes, contention, busy close, daemon exit and recovery. Reuse
    the engine and shared lifecycle; do not describe this as a crypto rewrite
    or as a small wrapper merely because another BSD works.
  - Feasibility: **4/10** — credible native port, substantial implementation and testing.
  - Sources: https://veracrypt.io/en/Supported%20Operating%20Systems.html and
    https://man.netbsd.org/refuse.3

- **NetBSD / gocryptfs**
  - Research: pinned native build evidence identifies missing go-fuse platform
    support. Working CryFS over ReFUSE does not supply a Go FUSE transport;
    the newer OpenBSD adapter likewise does not establish NetBSD support.
  - Dev Effort: very high, code-heavy mounting/protocol, credential, errno,
    stat, locking, timestamp and request-lifecycle adaptation. Then test real
    concurrent operations and crashes. A C/librefuse bridge is an alternative
    requiring its own proven API and maintenance assessment, not a free shortcut.
  - Feasibility: **3/10** — mature engine, materially missing native transport.

- **NetBSD / CryFS**
  - Research: already implemented with installed CLI/helper/Slint coverage.
    Requires the documented native puffs/ReFUSE permission corrections and
    user-mount setup. exFAT backing and shared writable mappings/SQLite WAL
    remain unsupported; an NTFS backing-close EBUSY condition is also recorded.
  - Dev Effort: testing/diagnosis-heavy rather than a new engine port. Preserve
    access prerequisites, disclose application/backing limits, and distinguish
    successful explicit close retries from an automatic recovery fix. Do not
    promise that application code can repair missing kernel mmap behavior.
  - Feasibility: **8/10** — usable native integration with significant known limits.

- **NetBSD / Cryptomator**
  - Research: reuse CryptoFS/cryptolib and the existing BSD provider patterns.
    The pinned assessment found an unknown platform and missing native ABI
    bindings. ReFUSE exists but does not make a compatible Java provider automatic.
  - Dev Effort: high, code-heavy FFM layouts/callbacks, API-version compatibility,
    errno and native provider/mount integration. Then testing-heavy JVM exit,
    caller permissions, locks, persistence and busy-close/recovery; qualify
    writable mappings independently rather than inheriting a claim from Linux.
  - Feasibility: **4/10** — a real provider port with reusable crypto and BSD precedents.

- **NetBSD / securefs**
  - Research: a mature C++ FUSE engine and working ReFUSE-backed CryFS are
    useful precedents. No chosen securefs artifact has a demonstrated NetBSD
    build/mount in this evidence; generic BSD support is insufficient.
  - Dev Effort: high, code/investigation-heavy native build and API compatibility,
    followed by testing-heavy permissions, rename/locking, timestamp precision,
    sync/error behavior, backing features and close. ReFUSE's known limitations
    must be assessed against securefs rather than assumed fixed or identical.
  - Feasibility: **5/10** — credible C/FUSE reuse, not an already completed port.

- **DragonFly BSD / LUKS2**
  - Research: Lurker already has native LUKS1 and a device-mapper lifecycle.
    Reuse that provider; the old cryptsetup-derived implementation does not
    establish LUKS2/Argon2 support or modern upstream maintenance parity.
  - Dev Effort: high, code-heavy adaptation of a maintained format/tool layer
    to the existing mapper, then testing-heavy keyslots, geometry, flushes,
    native close and recovery. Existing LUKS1 lifecycle passes do not resolve
    the documented DragonFly sudden-loss/full-storage risks.
  - Feasibility: **4/10** — an established native provider reduces one major unknown;
    modern format/tool integration is still substantial.

## How to use the assessment

For new integration work, Linux/macOS/FreeBSD securefs offer the most direct
engine reuse. The four qualified former-WIP directory pairs need their scoped
limitations and artifact coverage maintained, not another initial port.
NetBSD VeraCrypt and the unimplemented directory pairs are genuine native-port
projects: smaller than rewriting encryption, but still hard production work.

For LUKS specifically, try **FreeBSD/LUKS1 first**, then assess NetBSD's candidate
routes using the actual results. Prove byte-level interoperability and a native
create/write/fsync/close/reopen path before attempting LUKS2 on those targets.
The [LUKS note](native-luks-feasibility.md#first-proof-and-acceptance-gates)
records the concrete gates. DragonFly LUKS2 can be assessed independently using
its existing mapper. Linux's default stays LUKS2. No implementation campaign or
previously deferred work is started by recording this recommendation.

## Evidence and maintenance references

The per-platform sections of [support-status.md](support-status.md) reconcile
later successes with earlier failures, and identify installed-artifact, frontend,
reboot and backing-filesystem boundaries. The
[NetBSD assessment](../DIRECTIVES/PLAN/NATIVE_FRESH_20261127/NETBSD_RESULTS.md)
contains the pinned missing-platform build observations. The
[native LUKS note](native-luks-feasibility.md) supplies QEMU, cryptsetup and CGD
sources and distinguishes proposed routes from executed tests.

Upstream references checked for this consolidation:

- securefs native platforms/dependencies: https://github.com/netheril96/securefs
- securefs maintained 2.0 release and macOS compatibility changes:
  https://github.com/netheril96/securefs/releases/tag/v2.0.0
- gocryptfs pinned v2 dependency: https://github.com/rfjakob/gocryptfs/blob/v2.7.0/go.mod
- gocryptfs development v3 dependency: https://github.com/rfjakob/gocryptfs/blob/master/go.mod
- go-fuse OpenBSD adapter and release/operation restrictions:
  https://github.com/hanwen/go-fuse/blob/master/openbsd/README.md
- jFUSE native API/platform scope: https://github.com/cryptomator/jfuse
- VeraCrypt supported operating systems:
  https://veracrypt.io/en/Supported%20Operating%20Systems.html

Moving branches show research candidates, not stable release qualification or
build pins. Recheck exact source versions and OS releases before implementation.
Upstream maturity qualifies the reusable component; it does not certify a newly
written adapter or eliminate the need to maintain our changes.
