# macOS host finish checkpoint

Branch: `host-finish-20261128-macos`. Handoff revision:
`c8148ab2010aad831da7984e3ccf965fa08d32ae`, verified to contain all eleven host
plans and this assignment. No main integration or public release is requested.

## Initial inventory

Read-only SSH on 2026-11-28 confirms Darwin 27.2.0 arm64, macOS 27.2.1/26B131,
16 GiB RAM, no allocated swap, approximately 458 GiB free on the shared APFS
root/data/tmp/cache storage. Rust 1.100.0, managed uv Python 3.15 and Xcode 27.2
are present. Boot epoch is now `1795846978`, different from historical receipts;
the previous `/tmp` jobs and fixtures are absent. No Lurker/guardian/engine/Cargo
worker was observed. This run did not reboot Buran and will never do so.

All 240 files of the root-owned installed `025f558499695a9962ff9754ee9663c0ba7bc95e`
qualification app match the recorded manifest. Historical storage results retain
their original source, artifact and boot identities. The unrelated physical
`LFBACKING` exFAT mount at `/Volumes/LFBACKING` is preserved; no USB writes are
assigned. The shared host claim is `coordination/claims/macos`; remote operations
will also use the existing runner's host lock.

Private evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/macos/`.
Initial read-only observations are `preflight/initial-ssh.txt`, `paths.txt`,
`artifact-inventory.txt` and `native-mount-policy.txt`. The first observation's
exit 1 came from an optional absent `/tmp` listing after successful reads.

## Task-to-case ledger

| Tag | Backend / filesystem role / source | Frontend, caller, prerequisite | Required next evidence |
| --- | --- | --- | --- |
| APFS-MOUNT-PRIVACY | Apple image and native APFS encryption, inner APFS, disposable container | CLI/helper, UID501 vs nobody, native hdiutil/diskutil | Native owners-off/on control; narrow policy fix if confirmed; packaged denial, deletion and normal reopens |
| EXT4-GOCRYPTFS-RMDIR | gocryptfs, ext4 ciphertext backing, regular image | CLI and equivalent pinned direct upstream, UID501, ext4/macFUSE and plaintext FUSE-T FSKit 1.2.9 | Attribute exact rmdir; supported namespace/normal close/reopen/absence; no blanket sidecar deletion |
| CRYFS-EXFAT-EIO | CryFS, exFAT ciphertext backing, regular image | CLI and equivalent pinned direct upstream, UID501, Free exFAT/macFUSE and plaintext FUSE-T FSKit | Separate mkdir/chmod calls and exact errno; disposition and namespace/normal reopens |
| BTRFS-GUARDIAN / MAC-XFS-SERVICE | Native guardian, Btrfs/XFS inner regular-file pilot | Login-user service/caller, released eligible LKL and macFUSE | Bootstrap, valid BIND, owned-worker wait, checked RETIRE reply and service exit; common owner agreement requested |
| MAC-XFS-NATIVE-PILOT | Native XFS inner regular-file pilot | Exact guardian/library, UID501, native mount identity | Real initialization, RW/drain/sticky fault and custody controls |
| BTRFS-PRODUCT / MAC-XFS-CORE-CREATE | VeraCrypt decrypted-file provider, Btrfs/XFS inner container | Core Session/Registry/helper fencing, trusted tools | Actual encrypted Create/open/close/recovery, fresh root ownership; mapped providers remain unadmitted without separate proof; remove reachable VM fallback |
| BTRFS-QUALIFICATION / MAC-XFS-INSTALLED | Same encrypted product routes | Exact frozen CLI/helper/desktop from DMG and external tools | Payload five hashes, namespace/permissions/refusals/recovery and extra reopen, package hashes/dependencies/trust/callbacks |

## Filesystem checkpoint

- **APFS — Already done:** historical six payload lifecycles and native deletion.
  **Work completed in this run:** five native policy controls, both mount-policy
  corrections and affected workspace check/tests. **Still remaining:** exact
  frozen-package CLI/helper/desktop denial, deletion and payload/reopen regression.
- **ext4 — Already done:** historical image/directory payload and inner namespace.
  **Work completed in this run:** direct pinned-engine/product reproduction,
  documented backing xattr configuration control, namespace and normal reopen.
  **Still remaining:** final candidate regression and bounded configuration
  disposition in the delivered package; existing sidecars remain untouched.
- **exFAT — Already done:** historical payload/frontend/inner namespace flows.
  **Work completed in this run:** attributed chmod EIO, matched pinned comparator,
  adapter correction, fifteen corrected namespace operations and normal reopen.
  **Still remaining:** final packaged CLI/helper/desktop regression and delivery.
- **Btrfs — Already done:** older formatter/RW and compile/refusal controls.
  **Work completed in this run:** protected public service/caller, real released-
  library and actual VeraCrypt regular-provider integration, native core sessions,
  legacy-session fencing, fresh-root ownership, helper capability fence, encrypted
  development CLI five-payload/namespace/busy/refusal/recovery and real-worker
  signal/custody controls. **Still remaining:** frozen installed package/frontend
  qualification. No common `native/lkl` files were edited.
- **XFS — Already done:** older formatter/RW and compile/refusal controls.
  **Work completed in this run:** the corresponding public service/terminal exit,
  protected native prerequisites, actual encrypted provider/core integration,
  helper fence, encrypted development CLI lifecycle/namespace/permission/refusal/
  recovery and real-worker sticky signal-error/custody controls.
  **Still remaining:** frozen installed package/frontend qualification.

No task is complete yet. No support rating is changed. All engineering execution
is remote. Native controls are separate from installed-product qualification.
Deep-memory inspection and kernel injection/debugging are not currently needed;
ordinary service/fault/namespace checks remain in the normal sequence.

Native policy attempt 1: source `d68d05b183b9ab339f85622dc0284fe7ddf03947`,
run `20261128T072822Z-2eef2895`. Maintenance query completed. The control created
and attached its encrypted disposable APFS image, then stopped at a harness
`KeyError('ReadOnlyVolume')`: this diskutil plist reports `WritableVolume` and
`WritableMedia`. No permission result was reached. Raw receipt:
`apfs-policy-attempt1.json`; retained fixture:
`/private/tmp/lurker-apfs-policy-zoa9yw2u`. Next serialized run will normally
detach that exact known fixture before the corrected control; no force cleanup.

Attempt 2 (`20261128T072931Z-e71e804d`) normally detached attempt 1 and
reproduced owners-off foreign read/write. Reattaching with owners enabled changed
the mount flags and `GlobalPermissionsEnabled`, but files created under noowners
still appeared owned by each querying UID (foreign stat reports nobody; caller
stat reports 501). This is consistent with Darwin's documented UID99 semantics;
changing a mount policy must not rewrite existing ownership. The next control
creates files with owners enabled before comparing off/on and diskutil mounts.
Attempt 2's fixture remains `/private/tmp/lurker-apfs-policy-qavgpmx9` pending
normal detach. Raw receipt and inspection are `apfs-policy-attempt2.json` and
`preflight/apfs-owners-inspection.txt`. Neither attempt is a product pass.

Attempt 3 (`20261128T073056Z-b8835c63`, source
`56506f980f2` abbreviated; full source in runner manifest) normally detached
attempt 2 and passed five native policy probes: on/off/on/diskutil-on/on. All
caller reads, deleted-name absence and unchanged protected hashes passed across
normal detach/reopen. Actual nobody credentials, public positive controls and
private read/write denials passed with owners enabled and searchable ancestors;
the same files were accessible with owners disabled. No mounted-root chmod was
used. Fixture `/private/tmp/lurker-apfs-policy-41prup66` is normally detached.
This demonstrates the narrow userspace correction, now applied to both native
mount entry points. Workspace and packaged-product checks remain pending.

Namespace attempt 1 (`20261128T073417Z-44d822c5`) stopped after product mount
because it referenced a historical harness-overlay API absent from current
tracked source. Its exact mount closed normally in attempt 2; actual historical
driver exit code is not recovered or claimed. Attempt 2
(`20261128T073458Z-f93e2536`, `5293b0cbac` abbreviated) completed both product and
direct pinned packaged gocryptfs controls on fresh ext4/macFUSE backing, with
plaintext FUSE-T FSKit. Both returned ENOTEMPTY66 at `rmdir-empty` and
`rmdir-parent`; the other eleven recorded operations passed, protected bytes
survived normal close/reopen, and both direct workers and backing driver exited
0. Ciphertext listings include `._gocryptfs.diriv` inside those nominally empty
directories; this is still correlation pending a bounded configuration control.
No sidecars were deleted. Receipts are `lurker-boundary-ext4-kh50u0eh.json` and
`namespace-attempt1.txt`. The separate exFAT stage stopped before creating a mount
because current hdiutil rejects `-format` without a source; its next attempt uses
the native default writable image format and retains that formatter identity.

Documented macFUSE `noapplexattr` is a bounded configuration control for fresh
backings, denying `com.apple.*` attributes rather than removing stored metadata.
`noappledouble` would hide existing entries and is not used. Primary reference:
https://github.com/macfuse/macfuse/wiki/Mount-Options
The pinned upstream gocryptfs Rmdir implementation is independently available at
https://raw.githubusercontent.com/rfjakob/gocryptfs/756cd453d7afe69fd2a00a7592fd2d9869a6f756/internal/fusefrontend/node_dir_ops.go
Direct packaged-engine controls retain their transport/storage patches and are
not relabeled as an unmodified CryFS upstream comparison.

## Validated milestones and exact identities

APFS correction is `0003a940774b9a194950a483bcb96b01e13812ee`.
Native policy source is `56506f980f41ea34058c8fe6c68c18a7c39eaa66`.
Workspace run `20261128T073936Z-8758bb78` checked source
`49976fbdf234836110db95d2e0195d7137f14c1d`: `cargo check --workspace` and
`cargo test --workspace` passed **159 passed, 0 failed, 12 ignored**. Later Rust
Btrfs fencing needs a new workspace pass. That run's subsequent comparator
staging failed on a missing imported `macos_backend` module. The compiled cache
was preserved and reused after correcting the import path.

The CryFS correction is also in `49976fbdf234836110db95d2e0195d7137f14c1d`.
Run `20261128T074615Z-8c4de1b8`, source
`7388c8da88ebcfee760a505b590ac990c4ff864a`, built these exact artifacts:

- Comparator `c86ffaa2e216adf070f602d4833c37ef2ccd78a8250546d5aa8c40718558b4fa`:
  pinned CryFS with existing Darwin compiler/FUSE-T compatibility only. No
  Lurker durability, exclusive-publication or chmod repair. This is not a
  pristine all-files-unmodified build; the necessary compatibility is explicit.
- Corrected engine
  `1c79a33b3dc4774f9cef22ce600284799ddd0ebd42caf7a22981678aee736ffd`:
  normal product patches plus FSKit chmod normalization. Only CryFS was rebuilt.

Matched run `20261128T074945Z-f9ce688a` reproduces chmod EIO with the comparator
at `/private/tmp/lurker-boundary-exfat-4v80l8jk`. The corrected engine at
`/private/tmp/lurker-boundary-exfat-7s0tagyv` passes fifteen recorded operations,
protected-byte verification and deleted-name absence after normal reopen.
All four direct engine processes and both backing drivers exit 0. The
comparator's reopened directory enumeration is not promoted to a product pass.
Manifests are `upstream-cryfs-manifest.json` and `fixed-cryfs-manifest.json`;
raw receipts are the corresponding `lurker-boundary-exfat-*.json` files.

ext4's default failure is independently reproduced through both product and
direct routes in `lurker-boundary-ext4-kh50u0eh.json`. The fresh backing
`noapplexattr` configuration passes the same thirteen namespace operations
through both routes in `lurker-boundary-ext4-6to4y42b-result.json`, with unchanged
protected hashes on normal reopen and direct workers/backing exit 0. Pinned
gocryptfs application code is unchanged; its qualified Go-FUSE FSKit transport
patch remains. The default backing configuration still fails this workload;
the mount option does not repair stored sidecars.

### Guardian/service and real released-library pilots

Common wire/runtime bytes are unchanged. Darwin terminal policy was introduced
in `37289ca` and corrected/tested at
`7388c8da88ebcfee760a505b590ac990c4ff864a`. Native run
`20261128T074615Z-8c4de1b8` reports **570 assertions across thirteen cases**,
including bound terminal reply plus native service exit0 for parent and sibling
callers, and withheld success after an error from an actually closed status FD.
Six original faults use labeled fixture recovery; the additional terminal-close
failure happens after storage release and is not successful retirement. The
first strict compile attempt (`20261128T074544Z-8c3df05e`) required the recorded
Darwin wait-macro lvalue correction. Raw output: `guardian-service-control.log`.

The released library remains exactly
`393adeda69a338c8085c68c5178337c27f67c6ba99d0f8db454be0b3827314cd`.
It was restored with 128 matching headers, released profile and provenance
`38b810250fa3c97aff35c9314fa5280c461ac5a545603baf9c1ad7466b9ecc2f`,
rather than rebuilt or patched. The 370-file restore archive is
`85dd23c07fd8c67ed1cc14735b1ac9c9a52209a9fc3b1a9057031c40f65d0046`;
see `released-library-inputs.manifest.json`, `released-library-restore.txt` and
`formatter-restore.json` for the exact native prerequisite restore.

- **XFS pilot:** run `20261128T075920Z-6a208008`, source
  `944c45b52e4078eb4f0e37f36ec3bae798105ccd`, fixture
  `/private/tmp/lgp-xfs-pzolet1q`. Two actual native macFUSE opens pass valid
  BIND, library initialization, FSID/source/component binding, UID501 root
  initialization, write/fsync/rename/rmdir, normal native unmount, live checked
  release with actual worker exit0, terminal reply/service exit0 and reopen.
- **Btrfs pilot:** run `20261128T080315Z-75763e5e`, source
  `13c0a4db76c008f0a21719c91a7180b186e8864d`, fixture
  `/private/tmp/lgp-btrfs-jtq2kbk9`, driver
  `97f5c390d012356fcf59615d21cfcbd9de80c8e1173cae82f02c2c4a804d6caa`.
  The same two-cycle regular-file control passes. Fresh initialization preserves
  the native converter's exact read-only `image/ntfs.img` shape and checked
  extent, then changes only the new root's owner/group/mode. Existing upstream
  open/stat/getdents syscalls establish the shape and actual EROFS. No ioctl,
  kernel ABI or filesystem implementation was added.

Both preserve canary SHA-256
`0f7d16d0b149843f5acd61821163b8cb93071a9923744636955b0d90011cda81`
and deleted-name absence. CLOSE while mounted withholds release; this is not a
consumer-busy native-unmount test. Full logs/receipts are in
`passed-native-pilot-logs.tgz` and the two `lgp-*.json` receipts. These are native
regular-file canary controls, not five-payload encrypted Create, installed
product, mapped-provider, permission-matrix or final fault qualification. LKL's
checked halt emits its own internal reboot message; Buran's boot is unchanged.

New Btrfs sessions refuse the legacy VM/network path in
`586055f94da4727edb8900b57e47e2039cdce6a2`; existing owned legacy close code is
preserved. Native core integration remains pending.

### Retained failures and resource custody

XFS attempts 1/2 refused new-root group assumptions. Offline inode decoding
confirmed the formatter's actual stored group; new-root initialization now sets
the caller group explicitly. Btrfs attempt 1 refused the converter's retained
metadata; attempt 2 refused an overstrict metadata-length assumption. The exact
shape/extent checks subsequently passed without changing or deleting any prior
fixture. Failed source revisions and all logs remain under their own run IDs.

Fresh `native-pilot-inventory.json` verifies these live negative guardians, each
with its exact worker actually reaped at exit1 and no mounted filesystem:

| Fixture under `/private/tmp` | Guardian PID | Birth seconds:microseconds | Live error |
| --- | ---: | --- | ---: |
| `lgp-xfs-fuiky95g` | 13974 | 1795852518:261646 | EPERM1 |
| `lgp-xfs-87hl4q8z` | 14103 | 1795852660:358631 | EPERM1 |
| `lgp-btrfs-0n3mp5hq` | 14274 | 1795852767:99302 | ENOTEMPTY66 |
| `lgp-btrfs-c7ba41ky` | 14421 | 1795852956:523027 | ESTALE70 |

They intentionally retain source/status custody as negative discovery services,
with no outer crypto. Owner: this macOS host-finish session. Preserve their raw
source/status/logs. Any later explicit fixture recovery must stay separate from
normal-close success and revalidate PID/birth/boot. Successful pilot services and
workers were normally reaped, with no remaining mounts/sockets. The runner lock
is absent and no build job remains. Unrelated physical/developer mounts are
preserved. Buran boot remains `1795846978.652740`; softwareupdate reports no new
software. No Buran reboot/shutdown, USB write, boot-policy change, kernel
injection or deep-memory inspection occurred.

## Protected component, real encrypted provider and core milestones

Run `20261128T081734Z-4ca569b9`, source
`a0c2b7e5e5e8fa14eef8c20831991a58ffd5cb97`, passes the native service controls
(576 reported checks, 13 cases), protected administrator installation, and both
real XFS/Btrfs regular-file pilots through the public component-bound caller.
The installed prerequisite is
`/usr/local/libexec/lurker-filesystems/host-finish-20261128-a0c2b7e5e5e8`;
driver SHA-256 `30da7fe3252270ee6c8d7c89cd08dd4eb5a9b80c7b1a1253bdcd0c5d58fe16f8`.
It and every resolved ancestor are root-owned and deny group/other writes.
The same root-owned binary beneath `/private/tmp/lgs-unsafe-iok5a0dm` is refused
before worker creation. Only native OS install/copy/signing tools run elevated;
all drivers, formatters, engines and product tests run as UID/EUID501.

Run `20261128T081922Z-38801ab1`, harness
`a1a132f0ffbc9b5da584fc430f128e85881496ce`, passes actual VeraCrypt decrypted-file
provider pilots for XFS (`lgp-xfs-5sb6qwar`) and Btrfs (`lgp-btrfs-1vnyzxt5`).
The exact baseline engine is
`e0646095fd9b45d1066b811f5962ddde217aac2c3d71ab635f2b325a49bfa6aa`.
Each uses a fresh encrypted file, native formatter, checked private regular
`volume.dmg` identity/geometry, correlated normal native-device detach, actual
macFUSE BIND/READY/FSID, RW canary and namespace operations, normal unmount,
checked worker drain/flush/exit0, outer crypto close, terminal guardian exit0,
and a second authenticated open. Provider inode/device identities are captured
anew on each crypto open. No mapped/Apple/physical provider is admitted by this
proof. Raw receipts and service logs are in
`installed-and-encrypted-pilot-logs.tgz` under this report's evidence root.

Core integration `179bd2577d` plus correction `856e00e77123a90ceced610d0a8a8a806cf09e8b`
adds native Session kinds that legacy helpers cannot decode, a protected
external-prerequisite capability check, exact component/source/status/boot/
process/native binding correlation, and checked public close/retire calls.
Persisted frames remain discovery/identity only; each release uses a fresh
live authenticated reply. Interrupted outer-close recovery still requires live
clean storage release. Fresh native formatting copies blank metadata only,
initializes the new root through the guardian, and normally closes before
publishing ciphertext. Existing metadata is preserved on ordinary open.
New native routes never select VM/SSHFS; legacy close code is retained.
Read-only and mapped/Apple providers remain explicitly refused. New encrypted
file minimums are 513MiB XFS and 2049MiB Btrfs including encryption headers.

The first core compile (`20261128T082458Z-85e8ef4c`) found the opaque libc FSID
representation and one obsolete format dispatch; both were corrected in
`856e00e77123a90ceced610d0a8a8a806cf09e8b`. Run
`20261128T082532Z-0017da03` then passed workspace check, **159 tests, zero failures,
12 ignored**, and built the three development products.

Run `20261128T082734Z-ae803040` uses those exact Rust products in a separately
identified root-owned development app copied with unchanged qualified engines;
this is not the final DMG. Both XFS and Btrfs pass encrypted Create and three
normal mount/close cycles, four original pinned payloads then append/new fifth
file, with all five bytes/hashes verified after reopening. Source is
`856e00e77123a90ceced610d0a8a8a806cf09e8b`, staging harness
`a3d550795306` (full SHA in runner manifest). Fixtures are
`/private/tmp/lurker-fs-cli-y0ybply6` (XFS) and
`/private/tmp/lurker-fs-cli-ndr2u4qx` (Btrfs); neither remains mounted.
Actual Btrfs native discovery takes longer because native hdiutil probes precede
the fallback; it completed within the bounded product harness.

Desktop change `e786d6eb563da8359881985355cfd9a5acf7b4b3` exposes the existing
native file-container selection and extends the real callback test to optional
five-payload verification. Its new checks and helper capability fence are still
pending. Shared additive helper/desktop hunks were requested from the FreeBSD
behavior owner through `coordination/macos.json`; no common native/lkl edit was
made. The goal remains active.

## Targeted lifecycle, helper fence and package inputs

Run `20261128T083831Z-aeb06b28` (harness `7279fa25f0`, full SHA in runner)
passes both development-product controls using Rust source
`856e00e77123a90ceced610d0a8a8a806cf09e8b`. XFS fixture
`/private/tmp/lurker-native-product-zgidek91` and Btrfs
`/private/tmp/lurker-native-product-7y03d1rw` pass actual encrypted Create,
no-overwrite/wrong-password/duplicate/hardlink-alias refusal, four normal opens
(write, append/new file, verify, extra reopen), all five payload hashes, the
reviewed 11-action namespace workload with protected metadata/hashes, deleted
absence, and live native identity at each open. An actual cwd consumer makes
ordinary close fail while storage/data stay live; after its actual termination,
normal close succeeds. A deliberately invalid recorded component digest refuses
close before unmount; restoring only the exact original owned journal permits
normal close. Real old installed helper025f558 rejects each unknown
`NativeGuardianXfs`/`NativeGuardianBtrfs` record without closing its provider.

Foreign-user probing records Darwin nobody UID/EUID4294967294, a successful
public file read through the same searchable fixture ancestors and native mount
admission refusal. The product root remains caller-owned 0700 throughout; no
mounted-root chmod is used. macFUSE hides the mount from nobody with ENOENT.
This proves mount admission privacy; selective inner-file ACL/permission denial
is not inferred. All these encrypted product fixtures are normally closed.

Two earlier supplemental harness failures remain preserved: run
`20261128T083452Z-264ef3f4` used the Linux nobody UID in an assertion after the
namespace/duplicate checks. Its fixture `lurker-native-product-1kinomfj` was
normally closed only after fresh live identity and protected hashes were
verified (`recovery-close.json`). Run `20261128T083648Z-b3672d43` reached all
XFS refusal/recovery checks and normal close, then failed its own pathlib
postcondition (`join` instead of `joinpath`); `lurker-native-product-n6fwym41`
was already unmounted with crypto/session gone. Neither original failure is
relabeled as a complete lifecycle pass.

The FreeBSD behavior owner approved the exact additive Darwin-only helper/core/
desktop hunks in `coordination/freebsd.json` at
`2026-11-28T08:46:21.767359+00:00`. Commit
`34c3389` adds the numeric macOS guardian fence before any Auto/VC operation or
secret stdin, and limits the existing DragonFly selector capability to
DragonFly. The new test covers Create, Auto mount and Auto close, rejects
missing/bool/string/float/wrong-version keys before helper execution, and admits
only integer1. Existing credential-test setup was updated to advertise the new
prerequisite while still testing missing keyfile support. The initial workspace
run `20261128T084945Z-c37e2f6d` reported160/1/12 due that stale mock; corrected
runs `20261128T085130Z-6ba2ab91` and `20261128T085410Z-a1fb9ac7` each passed
**161 tests, zero failures, 12 ignored**, plus workspace check and development
build. The latter compiles the new callback five-hash reporting.

Real released-library worker signal controls use the unchanged installed
native driver30da7fe, actual fresh macFUSE storage and native PID/birth/UID
revalidation before cooperative SIGTERM. XFS run
`20261128T084710Z-58b11b95`, fixture `/private/tmp/lgp-xfs-3d66bhoy`, passes
normal native unmount followed by sticky EIO5, actual owned worker exit1,
repeated negative live replies, RETIRE refusal and exclusive source-flock
custody. Btrfs `/private/tmp/lgp-btrfs-es7y18cl` reports sticky EIO before unmount;
the first harness incorrectly demanded error0 at that intermediate point.
The original failed receipt stays intact. Continuation
`20261128T084945Z-c37e2f6d` normally unmounts that exact owned fixture and passes
the same actual wait/sticky/refusal/flock controls. Neither is a normal-close
pass; both negative guardians intentionally remain live without mounts or outer
crypto. `guardian-custody-after-signal.json` verifies all six retained guardians,
including the original four. New guardian identities are PID20250,
birth1795855633:560778 (XFS), and PID20281, birth1795855635:436490 (Btrfs).
No extra signal, forced unmount, reboot, kernel debug or deep-memory operation
was used to finish the Btrfs continuation.

Package input run `20261128T090317Z-340785cf`, source
`0c97a91b07` (full SHA in runner), passes current native manifest verification.
VeraCrypt uses its existing pinned macFUSE source/object/wx cache and preserves
raw SHA53278679a13f13477cca0ce425a891eee4da7605dd8c25cc8e0046cfd31bd1a0.
The raw gocryptfs FSKit stage was lost with old temporary fixtures; it was restored
through the pinned Go builder/cache, SHA
d22ab83cd6ab89282c6282a34c9ecd807f26d588b87eda6379ceec666f237178.
Corrected CryFS is copied unchanged from the already-tested build, SHA
1c79a33b3dc4774f9cef22ce600284799ddd0ebd42caf7a22981678aee736ffd.
The old Cryptomator cache correctly failed current source-pin checks: it predates
jdk.net/managed-source changes already in the handoff. Only that wrapper/private
runtime was refreshed with the existing Homebrew JDK27.0.1.1/Maven cache; source,
dependency and artifact manifests are verified, manifest SHA
6fc7dc0eeb98a51abca2d2313d1c0ef56244780b831bc50037fd021f54234447.
The original old raw image remains untouched.

Preserved package-preparation failures are: old Java source mismatch in
`20261128T085130Z-6ba2ab91`; unregistered Homebrew JDK discovery in
`20261128T085410Z-a1fb9ac7`; long Darwin Unix-domain test paths in
`20261128T085850Z-b5b3cc95`; and JAVA_TOOL_OPTIONS banner interference with a
synthetic retained-child handshake in `20261128T090137Z-c0e9c45b`. The correction
uses a short owned test temporary directory and explicit Maven/Surefire
properties, without changing Java protocols or product behavior. Failed unit
children have existing actual-wait cleanup; these are no-mount test fixtures.
No stale jar was relabeled as current. The final package is not yet built.

## Next exact work

1. Freeze the source, build the one native DMG from verified inputs and audit its
   exact extracted CLI/helper/desktop/backend/library bytes, dependency closure,
   protected installation, native launch and helper capability contract.
2. Run final installed XFS/Btrfs lifecycle/refusal/recovery/namespace/five-hash
   controls, exact-helper desktop callbacks, APFS ownership/privacy/reopen and
   ext4/noapplexattr + corrected CryFS/exFAT namespace/frontend regressions.
   Run the refreshed Java wrapper's single packaged smoke; do not restart a
   broader completed filesystem/backend matrix.
3. Inspect the rendered macOS selection snapshots, reconcile final resources,
   collect decisive logs and commit the final report. Six intentionally negative
   guardians remain owned. No deep-memory/kernel-debugging stage is queued.
   The goal is active and final delivery/validation remains required.
