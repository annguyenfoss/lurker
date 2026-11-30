- **DragonFly BSD**
  - **ext4**
    - **Completion:** 3/5
    - **Completion judgement:** Native LUKS1 and VeraCrypt container/device work is retained and independently supported by its receipts. The directory-engine ports, privilege lifecycle and actual ext4 backing qualification remain substantial engineering, so this pair is neither a minor follow-up nor documentation-only.
    - **Filesystem support:** 5/5, unchanged finalized capability ceiling.
    - **Remaining works:**
      - **GOCRYPTFS-PORT:** Finish the retained userspace Go-FUSE/gocryptfs port, native semantics and trusted transport/normal-close integration.
      - **CRYFS-BROKER:** Finish safe caller-I/O/confinement and authorized native mounting while preserving memory locking and caller ownership.
      - **CRYPTOMATOR-PROVIDER:** Implement and qualify the missing DragonFly native FUSE/JVM provider and managed lifecycle.
      - **EXT4-DIRECTORY-QUALIFICATION:** Qualify each retained engine on actual ext4 backing storage, including permissions, payload/namespace persistence, close/reopen/reboot and installed CLI/helper/desktop paths.
    - **Complexity:**
      - **GOCRYPTFS-PORT — High:** 27 uncompiled draft files remain; C layout proof does not validate Go selection, marshalling, directory cookies, syscall behavior or transport ownership.
      - **CRYFS-BROKER — High:** Native mlock and FUSE privileges must be reconciled with confinement and login-user I/O without weakening security or shutdown behavior.
      - **CRYPTOMATOR-PROVIDER — High:** A native provider and mounted lifecycle are absent; this requires integration rather than toggling admission.
      - **EXT4-DIRECTORY-QUALIFICATION — Medium:** Existing disk/harness work is reusable, but real engine-specific backing-storage and frontend/package executions remain.

Observed read-only over SSH at 2026-11-27T19:01:15Z–19:02:11Z
(2026-11-28 locally). Assessed coordinator source:
`c3c8e926be1e3916569a7b6a246077234225c8d1`; qualified disk source:
`8ca1a4e26d5f3701c379bb256382a72b388e2078`.

**Evidence and completed scope.** Original evidence root is
`target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/`; its native
counterpart is
`/home/adjutant/.cache/lurker/native-fresh-20261127-dragonflybsd/evidence/`.
This assessment parsed all eight final ext4 receipts from
`cases/final-8ca1a4e/` and `device/final-8ca1a4e/`, following the ext4 entries in
each `final-8ca1a4e-state.json`: two methods × two source kinds, plus their
Twofish/password samples. Every receipt reports successful operations, real and
effective UID 1300 readers/writers, original payload hashes and appended hashes
after normal reopen. UID 65534 list/read/write/create attempts were denied with
separately traversable ancestors. Baseline container and device receipts were
freshly hash-matched on the guest; actual retained create/mount/close logs were
read for container LUKS1/ext4 and device VeraCrypt/ext4.

`validation/ordinary-reboot-result.json` retains a passed ext4 LUKS1/keyfile
fixture after the deliberately mounted ordinary reboot, followed by hash
verification, append/new file and another close/reopen. Its SHA-256 freshly
matches `1f9075308bbf48744f3c64d28d679cd1b19d6bd34b96b983ee3ace5e286ad9a3`.
`build/run-final-case.py` was read directly; its remote SHA-256 remains
`99ecaf6ef369f4addfa31719032c6570b020a20befcd175e8c90c9767bbb8c13`.
The ext4 superblock journal feature is recorded; ACL lifecycle, CoW and journal
replay remain explicitly unknown. Representative conformance results total
78 passes on UFS1/HAMMER2, not an ext4-specific conformance matrix.
`validation/final-package-install.json` verifies 847 files for the frozen disk
source, while `validation/final-desktop-user.json` records actual LUKS1/VeraCrypt
physical helper callbacks on the native default filesystem. These are retained
product evidence, not directory-engine or ext4-specific desktop passes.

Current `crates/lurker-core/src/bsd/dragonfly/filesystems.rs` creates ext4 with
host `mkfs.ext4`, explicit mapper-derived 4096-byte block geometry, and the native
FUSE lifecycle in `filesystems/fuse.rs`. Commit `1f627f9` establishes that route;
`6a4b88c` adds checked physical-provider creation. The DragonFly-specific Rust,
tcplay and its build script have no committed changes from the qualified source
to the assessed HEAD, and no dirty change was present in those paths. Later
shared folder/model/build changes were inspected separately; they do not admit
DragonFly directory engines. Current `folder.rs::supported`,
`model.rs::supports_platform` and `scripts/build-cryptomator.py` exclude them.

**Retained engine gates.** The actual
`build/gocryptfs-native-build.log` fails missing native constants, stat fields,
dirent types and syscall providers. The retained
`build/gocryptfs-abi-002/adapter-review.json` and the two
`*-adapter-UNVALIDATED.patch` files contain 22 Go-FUSE and five gocryptfs changed
files. Their contents were inspected: mount/unmount explicitly refuse transport;
optional xattr/allocation/nonzero rename flags return unsupported. No Go engine
build or mount pass follows. Native `inputs.json` and `native-abi.json` freshly
match local SHA-256 `bf0955e3c7e7bee7619a6596621c7d71ca3d84e7ac42e6d8fa71506689a808e7`
and `dc4f3444f85a38ae75077d2bb88ec954f62901f89ad28f365ec2f7c12c551f7d`.
They prove source/ABI preparation only, for pinned gocryptfs
`756cd453d7afe69fd2a00a7592fd2d9869a6f756` and Go-FUSE
`2d50fff207d78c197869fa492eff3a79bc1d8408`.

CryFS 1.0.3 pin `5d0cc36785d93e12250696a3ffc928042f2e8d61` built natively.
`build/cryfs-native-controls/cryfs-native-control-50_22tmt/receipt.json` and
its remote raw phase logs record a root-only HAMMER2 control with successful
payload/append/reopen and zero recorded exits. Those logs also contain FUSE
protocol/disconnect messages at shutdown; they do not establish a safe product
close contract. The UID 1300 `_th9ls3v/receipt.json` fails with
`Error calling mlock. Errno: 1`; inherited-FD native FUSE transport also remains
unqualified. No ext4-backed CryFS product pass or safe caller broker is established.
Cryptomator's current builder restricts execution to Linux/Darwin and no
DragonFly provider/product receipt was found in the scoped engine evidence.

**Actual state.** Fresh guest observations report stock DragonFly
6.5-DEVELOPMENT `e17b9176`, boot `1795770750.781828980`, with the preserved
HAMMER2 work filesystem mounted. There are no relevant compiler, engine, Java,
controller or test processes, no encrypted mappings, four idle vnodes and an
empty `/var/run/lurker-bsd`. No FUSE module is loaded and `/dev/fuse` is absent;
this is current prerequisite state, not a regression claim. Installed
CLI/helper/desktop SHA-256 values still match the frozen package:
`9d6fb4e4a24ab192ec7dfcb8a3720035969517276c312354f4b0f622d6e3e93b`,
`b8900e3e975f06eb30aa6bd49029174ba77d3fe514db83cc5f1ecf03c5d89b8e`,
`ec4e0f1a566f2120db137e0227f22432c7b7cff3f821f0434ef5ee9416b9171d`.
Host libfuse and kernel match their qualified hashes too. No work was started,
resumed, signaled or changed on the guest.

**Limits.** No new tests/builds were authorized or run. This is a bounded read of
current code/history and retained raw evidence, not qualification of current
shared code or an exhaustive filesystem-feature review. The historical inability
to locate every ext4 mounted rename/deletion receipt is a review limit; it adds
no new native namespace task and does not reopen settled disk work. Directory
namespace cases belong to the existing engine qualification above. The LKL
kernel-hook route is cut under
`native/dragonfly-filesystems/lkl/SCOPE_CUT.md` and contributes no remaining work
or support credit. Support 5/5 remains final independently of these unfinished
application integrations.

Private fresh observations, receipt/hash comparisons and the structured result:
`target/goal-validation/pair-progress-20261128/dragonflybsd/ext4/`.
