# openSUSE host finish — execution checkpoint

Branch: `host-finish-20261128-opensuse`.
Handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae` (all eleven host plans verified).
Worktree: `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-opensuse`.
Private evidence: `/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/opensuse/`.

## Preflight, 2026-11-28

SSH and `sudo -n true` pass. Leap 16.1/x86_64 runs packaged
`7.3.6-lp160.4.gf857b30-default`, boot `2bdca963-ae17-4459-90f5-1a9765f79d29`.
No active Lurker/Cargo/controller process, plaintext mount, mapper or loop was
observed. Historical utility binds remain retained storage, not product sessions.
Utility disk serial `lkr-build-opensuse`, 64 GiB, has 35 GiB available; root has
8 GiB; /tmp is an empty 2 GiB tmpfs. RAM is 3.8 GiB (3.4 GiB available), no swap.
No heavy build is admitted yet. Read-only `zypper list-updates` reports no updates.
Existing qualified module/kernel cohort is preserved. Native runner lock is absent
following reboot; the exclusive shared `claims/opensuse` record is owned by this run.
Full preflight output retains command-discovery failures (noninteractive PATH
omitted sbin); explicit PATH subsequently located all four module providers.

Installed RPM remains `lurker-0.1.0.20261127.3.e927e40-1.x86_64`; `rpm -V`
passes. All three retained full-six candidate hashes match their build receipt.
Its exact identity is base `e71db1bd6b2d76567fbf0e61cb826a88fa6df817` plus overlay
`4e9d1aa3704ca341e7c92e002b9bbaa04cce3ed8156bd80a7a6777c6f2e59f6e`.
Its Linux workflow bytes match committed correction
`4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c`; this does not establish a later
whole-tree build. Repackaging this exact native candidate preserves its original
source and component identity. Its existing 199/0/15 native workspace result and
fresh-root/component/namespace gates remain candidate results until installed
acceptance passes. No new product code is presently required.

## Task-to-case ledger

| Filesystem / tags | Already done | Work completed in this run | Still remaining |
|---|---|---|---|
| NTFS / NTFS-RELEASE | Four fresh-root routes, six permission scopes, four namespace scopes, old-root preservation on exact candidate | Native RPM delivered; installed four routes/28 operations/48 foreign denials; 44 namespace actions; old-open preservation; desktop window and RPM integrity | None within the assigned installed scope; final inventory remains part of host closeout |
| ext4 / EXT4-NAMESPACE | Original lifecycle and representative permissions | Four installed namespace scopes, 44 actions, normal reopen/absence/protected payload passed | None; final host inventory pending |
| Btrfs / BTRFS-NAMESPACE | Original lifecycle and representative permissions | Four installed namespace scopes as UID 1300, 44 actions and normal reopen checks passed | None; final host inventory pending |
| XFS / XFS-NAMESPACE, XFS-PERMISSIONS | Original lifecycle | Four installed namespace scopes/44 actions; owner I/O and 16 foreign denials; normal reopen passed | None; final host inventory pending |
| APFS / APFS-NAMESPACE, APFS-PERMISSIONS | Original lifecycle, existing ACL limits | Four installed namespace scopes/44 actions; owner I/O and 16 foreign denials; normal reopen passed | None; final host inventory pending |
| UFS1 / UFS1-NAMESPACE, UFS1-PERMISSIONS | Original lifecycle | Four installed namespace scopes/44 actions; owner I/O and 16 foreign denials; normal reopen passed | None; final host inventory pending |
| UFS2 / UFS2-APPLICABILITY, UFS2-NAMESPACE, UFS2-PERMISSIONS | Twelve original container/device lifecycles | Installed driver hash matches retained cohort `6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63` | Fedora shared gate/input comparison, bounded disposable sample; then 4 namespace scopes and prepared LUKS1 permission case |
| HAMMER2 / HAMMER2-SUPPLEMENT | Original lifecycle | Four installed namespace scopes/44 actions; owner I/O and 16 foreign denials; normal reopen and final closes passed | None; final host inventory pending |
| exFAT / EXFAT-NAMESPACE | Original lifecycle and representative permissions | Four installed namespace scopes/44 actions, normal reopen/absence/protected payload and final closes passed | None; final host inventory pending |
| ZFS / ZFS-NAMESPACE | Original lifecycle | Four installed namespace scopes/44 actions, caller/ownership observations, normal reopen/absence/protected payload and final closes passed | None; final host inventory pending |

Supplement batch uses retained container sources, installed helper, UID 1300,
existing pinned payload and shared namespace harness
`0071bd80c7e9d45e37a163630836b78f6a0d8cf9`. Each scope must bind actual native
provider/mount/backing identity, preserve protected bytes and metadata, require
worker exit zero, close/reopen to prove deletion persistence, then close normally.
Uncovered permission checks use real UID 65534, zero capabilities and traversable
ancestor controls. Never chmod mounted roots in the harness. No completed broad
cipher/device/reboot matrix is repeated. UFS2 remains independent and held until
its shared applicability gate is understood; no openSUSE daemon failure is assumed.

## Limits and next action

All tasks remain open at this checkpoint. First deliver the exact qualified
candidate as a native RPM, preserving overlay provenance and package inventory;
then execute affected installed routes and the compatible supplements. No deep
memory inspection or kernel injection/debugging operation is presently required.
No shared code, capability rating, user installation on the workstation or
unrelated canonical working-tree changes were modified.

## Native RPM delivered

Delivery recipe commit `94664928ef97a797ebe7ea681c9b7c050f843d5a`, runner
`20261128T072626Z-85393a38`: package and install stages passed. All 636 retained
source files, overlay, archive and candidate product hashes matched before the
native build. Installed RPM is now
`lurker-0.1.0.20261128.1.ntfscandidate1-1.x86_64`, SHA-256
`1df61e84d815adb62cc83b6563f33c51af1fe29a48836dc53e98d0f0258ee3d0`.
`rpm -V lurker` and all installed CLI/helper/desktop hashes pass. Administrator
ownership/ancestry was verified before execution. Native package generation
reuses the unchanged, locally built application binaries and full-six archive;
it does not claim a fresh build of this branch's later source tree.

Installed acceptance is running as `20261128T073104Z-07cd4672` at harness commit
`0cc1fcb099` (full SHA in the runner manifest). It uses hash-pinned historical
controllers with new fixture roots and `/usr/lib/lurker` binaries. First LUKS1
fresh-root case has passed; subsequent cases remain unproven until terminal
receipts. Supplement controller is committed separately as `496b39b`; it uses
the existing payload and namespace workers, with explicit normal reopen/absence
and protected metadata checks. No source/backend/kernel fix was introduced.

Fedora's shared ordinary UFS2 investigation now records actual daemon exit 101,
an assertion at `rufs/src/ufs/balloc.rs:125`, and unlink itself returning EIO
before parent fsync. Unmodified-upstream comparison and agreed remedy are still
pending; this is Fedora evidence, not a locally reproduced openSUSE failure.
Exact openSUSE allocator hashes/layout/driver identity were published in our
coordination record for the behavior owner.


## NTFS-RELEASE passed

Installed acceptance run `20261128T073104Z-07cd4672`, full harness commit
`0cc1fcb099cdede62a8347e585f4e87bdf2877bb`, passed all four required stages:

- Fresh LUKS1, LUKS2 and privileged VeraCrypt CLI NTFS containers plus LUKS2
  helper: 28 product operations, twelve payload opens, 48 actual foreign-user
  denials and owner I/O before/after. Every root was UID/GID 1300 and 0700.
  No mounted-root chmod/chown was performed by the harness.
- Separate disposable clone: two normal installed-helper opens/closes preserved
  deliberate old root 0777, ACL and recorded data. Original image and key remained
  unchanged. This is preservation evidence, not a privacy pass for the old root.
- Native NTFS plus the three actual directory engines on NTFS: four scopes,
  44 actions, worker exits zero, protected bytes/metadata unchanged, normal closes.
- Exact installed desktop executable passed the X11/winit software-window probe;
  the helper route above is the affected frontend protocol acceptance.

Private decisive receipts: `opensuse/installed/installed-fresh4.json`,
`installed-old-open.json`, `installed-namespace-ntfs.json`, and runner
`20261128T073104Z-07cd4672/result.json` beneath the evidence root. The desktop
probe retains `/tmp/lurker-desktop-window-m598z0ro/result.json` on the host;
its copied receipt is retained with installed evidence. Source/package provenance
remains the exact base-plus-overlay identity above. Earlier six-component
permission gates are carried under that unchanged binary/engine identity.

Explicit scope exclusions: no new physical-device correction suite, unprivileged
FS5 NTFS suite, cipher permutation matrix, reboot or NTFS-selected GUI callback
is claimed. The assigned fresh-root container CLI/helper routes, installed
window, package integrity and installed namespace routes passed. Historical
physical/device/frontend results retain their original identities.

The compatible eight-filesystem supplement is running as
`20261128T073414Z-d35e18e5`, frozen harness source
`b5bbb1991ff7b007818f507cfc6a53b1e00f90a0`. Its script syntax was checked on
openSUSE before dispatch; runtime results remain pending.


## First supplement milestone

ext4, Btrfs and XFS completed all four installed scopes in run
`20261128T073414Z-d35e18e5`: native LUKS1/AES/keyfile container, then gocryptfs,
CryFS and Cryptomator plaintext on that filesystem. Each filesystem passed all
44 namespace actions with actual UID 1300, worker exit zero, protected bytes and
metadata unchanged, normal close/reopen, removed namespace absent after reopen,
and final normal closes. Each scope also passed pinned five-file payload
write/close/reopen/append/close/reopen/verify.

XFS additionally passed owner I/O before/after sixteen real UID/EUID 65534 access
denials across the four scopes, with zero capabilities and verified traversable
ancestors/public control. Existing ext4/Btrfs representative permission receipts
remain credited; those permission matrices were not repeated.

Decisive local receipts and raw command logs are under private
`opensuse/supplements/{ext4,btrfs,xfs}/`, each with `result.json` and four
namespace receipts. The remaining batch stages are still running. All native
formatters and five module files were independently identified/hashed in
`opensuse/preflight/native-providers.json`; no tool prerequisite was missing.


APFS also completed all four supplement scopes in the same frozen batch: 44
namespace actions and sixteen foreign denials with owner success before/after,
normal close/reopen, deletion persistence and all five protected payload hashes
and metadata preserved. The existing native APFS module and ACL limitation are
unchanged; no kernel/driver change or broader feature claim was introduced.
Private decisive receipts/raw logs: `opensuse/supplements/apfs/`. UFS1 is now
running, followed by HAMMER2, exFAT and ZFS.


UFS1 completed all four supplement scopes: 44 namespace actions, sixteen foreign
access denials, owner I/O before/after, full five-file payload checks, normal
close/reopen, removed namespace absent after reopen and protected metadata
unchanged. Independent `blkid` records confirm UFS VERSION=1; the native kernel
UFS provider is distinct from the held UFS2 FUSE driver. Evidence is copied under
`opensuse/supplements/ufs1/`. Directory-engine denials demonstrate their actual
owner-only FUSE mount admission; they do not claim selective filesystem ACL
support. Native and directory observations remain separately identified.


HAMMER2 completed the native plus three directory-engine supplements in the same
batch: 44 namespace actions, sixteen foreign denials with owner I/O before/after,
zero worker exits, protected data/metadata preservation, deletion absence after
normal reopen and final normal closes. The existing pinned native module was
reused without changes. Decisive receipts/raw logs: `opensuse/supplements/hammer2/`.


exFAT completed all four installed namespace scopes and 44 actions, with worker
exit zero, actual native backing and plaintext identities, five-file payload
persistence, protected metadata unchanged and removed namespace absent after
normal reopen. All final closes were normal. Existing representative permission
coverage remains credited. Decisive receipts/raw logs: `opensuse/supplements/exfat/`.


## Eight-filesystem supplement batch passed

Run `20261128T073414Z-d35e18e5` is terminal passed: 32 scopes, 352 namespace
actions, 304 successful installed-helper operations, and 64 foreign denials for
the four assigned permission supplements. These custom case counts are distinct
from Rust unit counts (the runner correctly records zero unit tests for this
runtime-only recipe). ZFS passed its final four scopes with native pool/provider
and directory-backing identity, caller/root ownership observations, normal
close/reopen and protected bytes/metadata preservation. No force import, repair,
forced unmount or shutdown hook supplied a pass.

All eight filesystem result files are copied under
`opensuse/supplements/FILESYSTEM/result.json`, with raw commands and namespace
receipts. The terminal runner manifest/result/source manifest are copied under
`opensuse/supplements/20261128T073414Z-d35e18e5/`. Every final case records no
remaining mount; an independent final host inventory will follow UFS2 work.

The native UFS2 applicability job is now `20261128T074855Z-fd412dfc`, with the
reviewed Fedora reproduction adapted only for this host, source depth and exact
retained driver hash. It first refreshes maintenance metadata in its exclusive
runner window. Product UFS2 namespace and permission work remain held pending
applicability and the agreed shared remedy.
