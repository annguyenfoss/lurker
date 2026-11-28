# macOS host finish checkpoint

Branch: `host-finish-20261128-macos`. Handoff revision:
`c8148ab2010aad831da7984e3ccf965fa08d32ae`, verified to contain all eleven host
plans and this assignment. No main integration or public release is requested.

## Current inventory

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
  **Work completed in this run:** artifact verification and native manual review;
  hdiutil supports `-owners on`, diskutil supports `-mountOptions owners`.
  **Still remaining:** native control, any correction and installed regression.
- **ext4 — Already done:** historical image/directory payload and inner namespace.
  **Work completed in this run:** verified installed baseline; identified missing
  historical remote fixtures after external boot. **Still remaining:** named
  upstream attribution and affected regression using fresh disposable images.
- **exFAT — Already done:** historical payload/frontend/inner namespace flows.
  **Work completed in this run:** verified installed baseline and preserved USB
  state. **Still remaining:** exact CryFS mkdir/chmod boundary attribution and
  affected regression using fresh disposable images.
- **Btrfs — Already done:** older formatter/RW controls and current compile/refusal
  controls. **Work completed in this run:** reviewed guardian contracts and
  requested common-owner agreement through `coordination/macos.json`.
  **Still remaining:** all three named guardian/product/qualification tags.
- **XFS — Already done:** older formatter/RW and current compile/refusal controls.
  **Work completed in this run:** reviewed native launch, worker and mount-identity
  contracts. **Still remaining:** all four named service/pilot/core/installed tags.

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
