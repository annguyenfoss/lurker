# Gentoo NTFS host finish — 2026-11-28

**NTFS-CANDIDATE and NTFS-VERIFY are complete within the assigned retained
scope.** Qualification branch: `host-finish-20261128-gentoo`. The qualification
preceded the user-authorized Git publication and branch retirement.

## Already done

The earlier native container/device/backing payload and normal reboot work keeps
its actual 576/678/e927 identities in `GENTOO_RESULTS.md`. The 36 non-NTFS
namespace scopes keep their e927 identity. These completed cases were not rerun
or relabeled. Established capability findings and ratings are unchanged.

Handoff revision `c8148ab2010aad831da7984e3ccf965fa08d32ae` was verified to contain
all eleven host plans. All edits/commits and runner dispatch used the dedicated
Gentoo worktree; unrelated canonical WIP was preserved. No agents were spawned.

## Work completed in this run

### NTFS-CANDIDATE — delivered and verified

Frozen product source: `89b1215f16f57ae165c9a00cc47023ec196ece58`.
It contains the unchanged shared fix
`4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c`.
`crates/lurker-core/src/linux_workflow.rs` exactly matches that fix at SHA-256
`7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35`.
Only newly formatted NTFS roots are initialized; ordinary open does not rewrite
old metadata. openSUSE's first-four, old-open and namespace receipts were reviewed
as implementation references, without treating them as installed Gentoo passes.

Native Gentoo package: `app-crypt/lurker-0.1.20261128.1`, built using
`scripts/build-linux-package.py` and installed through Portage. The exact bundle
`build-89b1215f16f5/lurker-ntfs-candidate.gentoo.tar.gz` has SHA-256
`d63dcb74dd5d808ee414a1cd252e3c76c3239eca6e2b707a2df4213bf06c2925`.
The stage archive SHA-256 is
`36986fa9ef50ee4874b69dbb9625fdb4c6c108b7d55ae17c3f8648358c8caa89`.

All **1,117 installed manifest entries** passed hash/link and root-controlled
path checks; **1,099 Portage CONTENTS objects** passed their recorded MD5 checks.
The installed CLI/helper/desktop are the native Gentoo Rust build, under
administrator-controlled `/usr/lib/lurker/bin/`:

| Product | SHA-256 |
| --- | --- |
| lurker | `130c765638c9f0da0547ae87aed3c21bb43b35932c61b00323e5511c0806ad57` |
| lurker-helper | `651fc557bbeb47be7bdad62d24a0fde1e4e97f4c78112139c93ebfb1e51e537d` |
| lurker-desktop | `c2b9269a9ea8b997604946a294b9444603d44029514124fd7bc4f1589c3b4cf4` |

Build inputs: rustup Rust/Cargo **1.100.0**, x86_64-unknown-linux-gnu, existing
managed Python 3.15.2, one Cargo worker, debug/incremental output disabled for
workspace checks/tests, release build through the retained Gentoo Cargo cache.
Portage records CHOST `x86_64-pc-linux-gnu`, USE
`abi_x86_64 amd64 elibc_glibc kernel_linux`, CFLAGS/CXXFLAGS `-O2 -pipe`, and
LDFLAGS `-Wl,-O1 -Wl,--as-needed -Wl,-z,pack-relative-relocs`. Complete FEATURES,
source manifests, binary provenance, notices, engine/dependency/source/patch hashes
and native dependency audits are retained in the evidence and package manifest.

The existing private crypto cache was verified and copied before recording its
candidate envelope; original backend bytes/envelope were preserved. The existing
Cryptomator Linux SDK was imported with its **original Debian/e71 provenance**,
not claimed as a Gentoo Java build: source
`e71db1bd6b2d76567fbf0e61cb826a88fa6df817`, archive SHA-256
`2e3ea3d71652932c79c724872fdbec4680eb9440defea6c58fd1c27e39c4657a`, manifest
`221618253157369d50264bedb777b0e48eea159c46a900bfc55d9a7ac7d05325`, helper JAR
`216831ca8a3b8abadf2d5118056768423e20779ea3e788c9c68e3698dde2d65f`.
Its complete manifest, current runtime Java sources/pom and 27 locked dependencies
were verified on Gentoo, then its version/capability probes and installed NTFS
namespace lifecycle passed here. gocryptfs/CryFS and independent crypto caches
retain their original provenance. No foreign Rust package or uncommitted overlay
was consumed; no shared product/builder behavior was changed.

### NTFS-VERIFY — installed acceptance passed

Storage harness revision: `8f681cc03d8fd00f4676285c6f7e8afc2e7378f2`.
Frontend continuation/final audit revision:
`791e3110ae61ddfa95967fe5c99d9256ace782ed`.
Product bytes stayed frozen throughout.

| Case | Role/source/frontend/caller | Result |
| --- | --- | --- |
| LUKS1 AES, binary keyfile | inner NTFS3 / file / installed CLI / UID 1300 | passed |
| LUKS2 AES, binary keyfile | inner NTFS3 / file / installed CLI / UID 1300 | passed |
| privileged VeraCrypt AES, binary keyfile | inner NTFS3 / file / installed CLI / UID 1300 | passed |
| LUKS2 AES, binary keyfile | inner NTFS3 / file / installed strict desktop helper / UID 1300 | passed |
| disposable pre-existing NTFS copy | old metadata/data / file / installed helper / UID 1300 | preserved, not a privacy pass |
| native NTFS3 | candidate LUKS2 file / installed helper / UID 1300 | 11 namespace actions passed |
| gocryptfs plaintext on NTFS3 | directory backing / installed helper / UID 1300 | 11 namespace actions passed |
| CryFS plaintext on NTFS3 | directory backing / installed helper / UID 1300 | 11 namespace actions passed |
| Cryptomator plaintext on NTFS3 | directory backing / installed helper / UID 1300 | 11 namespace actions passed |

The four fresh cases prove native writable NTFS3 mount IDs/sources and independent
NTFS superblocks, write/sync → normal close → reopen/verify → append/new file →
normal close → reopen/five-hash verification. All **12 privacy phases** show root
1300:1300/0700 and caller list/read/write/create success. An unrelated actual
UID/EUID 65534 caller, with recorded GID/EGID/groups, zero effective capabilities
and traversed ancestors/public-control read, received **48 real list/read/write/
create denials**. No mounted root was chmodded by the harness.

Before upgrading, the old e927 helper opened/closed an exclusive byte copy twice
to record root 1300:1300/0777, ACL, file metadata and five hashes. Two candidate
opens of a separate copy preserved those values exactly. Original retained
ciphertext and factor hashes stayed unchanged. This deliberately insecure old
root remains a preservation observation, not a privacy pass or automatic repair.

The unchanged namespace harness
`0071bd80c7e9d45e37a163630836b78f6a0d8cf9`, SHA-256
`9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6`,
proved file/directory/cross-parent rename, unlink/rmdir and synchronization:
**four scopes / 44 actions**, all native worker wait statuses and exit codes zero.
Protected hashes/ownership/modes were unchanged; deleted test names stayed absent
after normal close/reopen in every scope. All native and directory mounts closed
normally, with no unknown worker or forced cleanup.

The actual installed Slint/winit software-rendered desktop opened an X11 window
at **1280×860 with 1,125 sampled colors**. Its binary digest matches the installed
package; no app loader overrides were used. Desktop/Xvfb children were reaped and
private authentication, X lock and X socket were removed. Strict helper storage
requests above supply the affected desktop-helper path; the renderer probe itself
performs no storage operations.

## Runs, checks and preserved failures

| Run | Outcome |
| --- | --- |
| `20261128T072853Z-94a89d5e` | old installed-package metadata baseline passed |
| `20261128T073131Z-f12e201f` | workspace check passed; initial tests 189 passed / 10 failed / 15 ignored: long TMPDIR exceeded Unix socket SUN_LEN |
| `20261128T073515Z-dd291272` | same product source, short TMPDIR: workspace tests **199 passed / 0 failed / 15 ignored**, release build passed; Python checks 100/1 due to symlink-vs-canonical temporary path |
| `20261128T073759Z-95093723` | canonical TMPDIR: **101 Python packaging checks passed**; stage correctly rejected old crypto envelope |
| `20261128T073931Z-606d5228` | copied crypto cache/envelope verified; stage correctly rejected the old Cryptomator source inventory |
| `20261128T074229Z-f10c7b21` | exact-source retained Java SDK verified; full stage and native Gentoo package passed |
| `20261128T074306Z-311d35fd` | trusted Portage upgrade and installed integrity passed |
| `20261128T074340Z-fddb1c06` | all fresh/privacy/preservation/namespace scopes passed; renderer probe rejected an evidence output outside its permitted temporary directory before launching |
| `20261128T074733Z-fb903202` | renderer-only continuation passed; earlier storage results retained under their actual identities |
| `20261128T074750Z-37f037a9` | final exact-receipt, installed identity and normal cleanup audit passed |

Every failed/partial attempt and decisive log remains preserved. The failures
above were harness/input admission issues; no failed product workflow was
relabeled. Neither Rust source nor the candidate binaries were changed to get a
pass. The completed workspace and package checks are distinct from the actual
installed encryption/namespace results.

## Host, cleanup, evidence and limits

Host: Gentoo/x86_64, kernel `7.3.6-gentoo-dist-bin`, boot
`ecef6d5c-1008-4ec7-ba4e-d91f64f4e0a2`. NTFS3 module SHA-256:
`16648e13f94a802fbb92719814387caa3e8ebc40f888b3bc6c76b791ae7df829`.
`mkntfs` v2026.9.28 SHA-256:
`b2ffdf2c62c23e92aa2bdb84bbf0a6f35aae2be694e818e958b829ec800c7bc8`.
No new driver, kernel configuration, debugger or deep-memory operation was needed.

Preflight found no live former controller/session. Previous maintenance receipts
had successful exits; Portage's current world pretend had no updates against the
current repository snapshot. RAM was 4,079,611,904 bytes with no swap. The owned
work disk was verified against domain UUID
`e213747f-89c4-45d3-a430-6130c17ad73b`, serial `lurker-build-gentoo` and ext4 UUID
`0f324a9f-46f2-48d5-8194-67715bfac82e`, remounted, and expanded from 64 to 96 GiB
using normal online resize. Root/work retained their 2 GiB safety floors; final
pre-archive free space was 2,307,207,168 / 34,651,439,104 bytes. The separate 2 GiB
`lurker-fresh-gentoo` scratch disk, its UFS identity and system disks were preserved.
No reboot was requested. Builds never exceeded one Cargo worker here and waited
for the two-host heavy-job capacity using peer status and terminal result evidence.

Final audit and post-collection inventory found no runner lock, encrypted mounts,
loop devices, mappings or backend workers, including root-owned workers. The
pre-existing Portage repository configuration was restored and its temporary
administrator staging bind unmounted normally. No hooks or temporary sudo policy
were added. The updated installed package, root-controlled review scripts,
expanded work mount, raw failed build receipts, closed disposable images/factors,
and private renderer output are intentionally retained under this run's ownership;
no repair/cleanup action is pending. The host claim is released after the committed
report and checkpoint. Earlier unrelated failed fixtures/caches remain intact.

Private local evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/gentoo/`.
Remote root:
`/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128/`.
Decisive receipts: `build-89b1215f16f5/{source-gates,package-build}.json`,
`admin-89b1215f16f5/install.json`,
`acceptance-89b1215f16f5/{privacy,preservation,namespace}/result.json`,
`acceptance-89b1215f16f5/desktop-window/result.json`, and `final-audit.json`.
Runner manifests/results for all ten run IDs are preserved outside the retired
worktree at
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/gentoo/integration/worktree-target/remote-test/`.
The sibling `worktree-target-inventory.json` verifies all 50 archived files
(327,626,298 bytes). The manifests identify each full harness revision. Ready host recipes
are committed under `DIRECTIVES/PLAN/HOST_FINISH_20261128/gentoo-recipes/`.

The collected archive `evidence.tar.gz` is 81,510,209 bytes, SHA-256
`787f13a4acaa4e39d957bc3d5be222531924a7a1fe1474a02b630ef8d2002195`.
Its native package and **244 members** were verified locally against the remote
archive and per-file inventory. `local-evidence-verification.json`,
`final-host-inventory.json` and extracted `decisive/` receipts provide the audit
entry points. A local evidence-extraction naming error was corrected without
rerunning remote work or changing the archive.

Scope limits: the correction follows the retained first-four **file** routes;
no new device/cipher permutation campaign, userspace LKL NTFS qualification,
GUI filesystem selector, reboot or fault campaign is claimed. Previous device
passes retain their historical artifacts. This prepared-host result is not a
new clean-install/offline dependency or public release qualification. Existing
old-root permissions are preserved, not upgraded. No assigned operation required
the final deep-memory/kernel-debug stage.

## Still remaining

None for **NTFS-CANDIDATE** or **NTFS-VERIFY** in the assigned scope. No user
decision, peer implementation dependency or late-stage operation remains. Final
cross-host integration/release is a separate user step.
