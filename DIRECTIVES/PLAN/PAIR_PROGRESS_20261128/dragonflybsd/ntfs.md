- DragonFly BSD
  - NTFS
    - Completion: **3/5**
    - Completion judgement: The native LUKS1/VeraCrypt NTFS disk routes are complete in their recorded scope. Substantial retained directory-engine port, privilege/broker and provider integration remains, followed by NTFS-backing product qualification. This is engineering work, not documentation-only closeout.
    - Filesystem support: **5/5**, immutable finalized capability score.
    - Remaining works:
      - **NTFS-GOCRYPTFS-PORT:** Finish the retained DragonFly userspace port and trusted FUSE transport/readiness/close integration; 27 draft files remain uncompiled and unapplied on the host.
      - **NTFS-CRYFS-BROKER:** Complete confined caller-I/O integration around native memory-lock and mount privileges, precise identities and checked close.
      - **NTFS-CRYPTOMATOR-PROVIDER:** Resolve retained native FUSE/JVM provider integration and product/package admission; current DragonFly selection is absent.
      - **NTFS-DIRECTORY-QUALIFICATION:** Qualify admitted directory engines on NTFS backing through packaged CLI/helper workflows, caller payload persistence and applicable lifecycle cases.
    - Complexity:
      - **NTFS-GOCRYPTFS-PORT — High:** Native dirent/stat/wire differences and an intentionally refusing draft transport require real implementation and qualification; C ABI preparation does not prove an engine build.
      - **NTFS-CRYFS-BROKER — High:** Both UID 1300 memory locking and native FUSE mounting fail EPERM. Safe privilege separation, caller confinement and trustworthy completion must be integrated.
      - **NTFS-CRYPTOMATOR-PROVIDER — High:** Native FUSE/JVM ABI and lifecycle integration remain beyond an existing qualified package or launcher option.
      - **NTFS-DIRECTORY-QUALIFICATION — Medium:** Reuse the working NTFS prerequisite and existing payload harness, then establish product-level backing-store behavior after the shared engineering gates pass.

## Evidence and current source

Independent read-only SSH observations ran on `adjutant@dragonflybsd-core-01`
and the existing authorized root SSH account at **2026-11-27 19:01:38–19:03:14 UTC**
(2026-11-28 local). Each SSH command held the required host lock. Exact private
observations are `target/goal-validation/pair-progress-20261128/dragonflybsd/ntfs/ssh-observation.json`,
`ssh-root-observation.json` and `ssh-final-observation.json` in that directory.
The private `local-review.json` records selected source hashes, receipt contents
and local/remote comparisons.

Source snapshot when the review was recorded: `fb4aa480c5e7599c4df76f4c3478c4d41ea703d9`;
pre-round product/source baseline: `25d480a92052551cc7b61a7ca9bef9417a4af684`.
The installed qualified package remains at `8ca1a4e26d5f3701c379bb256382a72b388e2078`.
The NTFS formatter/mount adapter and DragonFly tcplay inputs have no changes
between that candidate and the pre-round baseline. Current `folder.rs` still
excludes all three directory engines on DragonFly; `stage-unix.py` likewise
admits only LUKS1/VeraCrypt there. `build-cryptomator.py` and Java
`Main.providerSuffix` do not select a DragonFly provider. Relevant inspected
source files are clean; unrelated dirty FreeBSD/NetBSD/directive work was preserved.
Current HEAD was not built or runtime-qualified during this assessment.

All evidence paths below are relative to
`target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/`:

- The four `cases/final-8ca1a4e/cell-{luks1,veracrypt}-ntfs-receipt.json`
  and `device/final-8ca1a4e/cell-{luks1,veracrypt}-ntfs-receipt.json` records
  independently show successful create, three ordinary mount/close cycles,
  real/effective UID/GID 1300 writes, append and reads, matching five final hashes,
  verified NTFS superblock/FUSE mount identity, private synthetic root mode 0700 and
  unrelated UID 65534 denial. All four complete receipt SHA-256 values freshly
  match their remote copies. Their raw operation logs were read, including
  container LUKS1 creation and final close and physical VeraCrypt final close;
  fresh remote log reads corroborate the retained outputs.
- `validation/ordinary-reboot-result.json` contains the NTFS VeraCrypt/keyfile
  file fixture: Auto reopen after the ordinary reboot, UID 1300 payload checks,
  append/new file, another normal close/reopen and final closure all passed.
  Its receipt hash freshly matches the host. This is representative reboot
  coverage, not every backend/device combination or abrupt power loss.
- `validation/final-package-install.json`, the canonical stage log and
  `validation/final-desktop-user.json` identify the installed package and actual
  helper callbacks. Those callbacks are shared physical-backend evidence,
  not NTFS-specific desktop cases. Fresh CLI SHA-256 is
  `9d6fb4e4a24ab192ec7dfcb8a3720035969517276c312354f4b0f622d6e3e93b`;
  helper SHA-256 is `b8900e3e975f06eb30aa6bd49029174ba77d3fe514db83cc5f1ecf03c5d89b8e`.
  Both match the installed candidate. The canonical package archive recorded in
  the installation receipt is `74d9cf04e30897a263406d3bcec465694f878b3ac84fc6dcaa89f196e69890db`.
- `build/gocryptfs-native-build.log` contains actual pristine native compilation
  failures: missing DragonFly protocol/dirent definitions, stat timestamp fields,
  fallocate and renameat providers. `build/gocryptfs-abi-002/` retains 27 local
  unvalidated adapter-file drafts, including a transport that explicitly returns
  “DragonFly FUSE transport is not qualified”. Its extracted
  `evidence/inputs.json` and `evidence/native-abi.json` prove only the successful
  native C ABI preparation. Fresh reads of their remote counterparts at
  `evidence/build/gocryptfs-abi-002/{inputs,native-abi}.json` match the local
  hashes. The native workspace contains pristine engine/Go-FUSE sources and the
  C probe; the new DragonFly adapter files and engine executable are absent.
  Commits `d1789f5` and `fd7c756` freeze/protect that preparation, not admission.
- `build/cryfs-native-controls/cryfs-native-control-_th9ls3v/failure.log` records
  UID 1300 startup failing `mlock` with errno 1. `build/mlock-control-uid1300.json`
  reproduces EPERM with unlimited limits; `build/fuse-user-mount-control.json`
  records the separate inherited-FD mount EPERM despite vfs.usermount=1. Native CryFS
  compiled, and `build/cryfs-native-controls/cryfs-native-control-50_22tmt/receipt.json` records three
  successful root-only HAMMER2 phases and zero backend/normal-unmount exits.
  Its logs retain protocol/socket-close messages; this is a protected diagnostic,
  not a caller/product or NTFS-backing pass. Fresh root SSH corroborated the
  receipt and its closed mount/process state.

## Completed scope and prerequisite

LUKS1 and private tcplay VeraCrypt NTFS creation/read-write persistence are
preserved for containers and the verified qcow2 GPT data partition. These use
host-installed `fusefs-ntfs 2026.2.25_1`, `fusefs-libs 2.9.9_3` and stock native
FUSE/device-mapper facilities. Current source formats using `mkntfs` with explicit
512-byte sectors/mapper length and mounts NTFS-3G with invoking-user uid/gid and
umask 077 behind a root-owned identity label. The retained userspace raw-device
lock adjustment and upstream/Ports pins are in `build/ntfs-native-inputs.json`
and `build/ntfs-dragonfly-raw-lock.patch`; they do not introduce kernel behavior.
Fresh NTFS-3G/mkntfs/libfuse hashes match the qualified receipts. The finalized
support 5/5 ceiling is unchanged by incomplete directory-engine admission.

## Active and stopped state

No relevant positive-PID build/test/directory-engine/LKL worker was present in
the fresh process observation. All four vnode units are idle, `dmsetup ls`
reports no devices and `/var/run/lurker-bsd` is empty. No encrypted fixture or
NTFS mount is active. The retained HAMMER2 work disk remains mounted at
`/var/lurker-native-fresh-20261127/lkl-work`; its name is not a running LKL job.
The host is actually stock `e17b9176-DEVELOPMENT`, DragonFly 6.5-DEVELOPMENT,
boot epoch 1795770750. Kernel SHA-256 remains
`dbc7827922fed75bf63ef0678fd5884f007c178ecc610d5a1ffe467d92ba3d62`.

The invented LKL `timer_quiesce` ABI/shutdown route remains **CUT** under
`KERNEL_SCOPE_RECONCILIATION_20261128.md` and
`native/dragonfly-filesystems/lkl/SCOPE_CUT.md`. It contributes no remaining
engineering task or support credit. The retained directory work above is
ordinary userspace integration with existing native facilities.

## Limits

No tests, builds, probes that launch backend work or host changes ran here.
The earlier 6.4.2/read-only NTFS reports are historical; current native read-write
receipts and the actual 6.5 host supersede their practical route descriptions.
No NTFS-specific directory-engine mounted product receipt was found because
those engines remain unadmitted. The prior audit's unlocated direct NTFS
rename/deletion receipt is an evidence-review limit; it does not create a new
namespace task or reopen the completed disk route. ACL behavior, deep journaling
and CoW were explicitly unexercised in the selected receipts. The first SSH
attempt used an incorrect helper/ABI receipt path; subsequent exact-path reads
resolved both. A process-header parsing error in the first root query was
resolved by the final successful process observation. This review is bounded to
retained named artifacts and the current sources, not a complete cache search.
