# openSUSE host finish — recorded cases passed; completion audit still open

Branch: `host-finish-20261128-opensuse`.
Worktree: `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-opensuse`.
Handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae`; all eleven host plans verified.
Private evidence root (all relative evidence below):
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/opensuse/`.
Historical evidence retains its original identities under canonical
`target/goal-validation/native-fresh-20261127/hosts/opensuse/` and the ten
`DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/opensuse/` reports.

## Task ledger

| Filesystem / assigned tags | Already done | Work completed in this run | Still remaining |
|---|---|---|---|
| NTFS / NTFS-RELEASE | Candidate first-four, six component permissions, old-root preservation, four namespace scopes | Native RPM delivered; installed four routes/28 operations/48 foreign denials; four namespace scopes/44 actions; old-open preservation; desktop window and package integrity passed | Final persistence/identity acceptance below |
| ext4 / EXT4-NAMESPACE | Original lifecycle and representative permissions | Four installed namespace scopes/44 actions; normal reopen, absence and protected data checks passed | Final persistence/identity acceptance below |
| Btrfs / BTRFS-NAMESPACE | Original lifecycle and representative permissions | Same four scopes/44 actions as UID 1300 passed | Final persistence/identity acceptance below |
| XFS / XFS-NAMESPACE, XFS-PERMISSIONS | Original lifecycle | Four namespace scopes/44 actions; owner I/O and sixteen foreign denials passed | Final persistence/identity acceptance below |
| APFS / APFS-NAMESPACE, APFS-PERMISSIONS | Original lifecycle and existing ACL limit | Four namespace scopes/44 actions; owner I/O and sixteen foreign denials passed | Final persistence/identity acceptance below |
| UFS1 / UFS1-NAMESPACE, UFS1-PERMISSIONS | Original lifecycle | Four namespace scopes/44 actions; independent UFS VERSION=1; owner I/O and sixteen foreign denials passed | Final persistence/identity acceptance below |
| UFS2 / UFS2-APPLICABILITY, UFS2-NAMESPACE, UFS2-PERMISSIONS | Twelve 678 container/device lifecycles; held deletion/permission supplements | Applicability resolved positively: local native sample reproduced unlink EIO and daemon assertion/exit 101 with exact retained driver | Consume the now-published remedy; native openSUSE build/control/install, four namespace scopes and representative LUKS1 permission case |
| HAMMER2 / HAMMER2-SUPPLEMENT | Original lifecycle | Four namespace scopes/44 actions; owner I/O and sixteen foreign denials passed | Final persistence/identity acceptance below |
| exFAT / EXFAT-NAMESPACE | Original lifecycle and representative permissions | Four namespace scopes/44 actions passed | Final persistence/identity acceptance below |
| ZFS / ZFS-NAMESPACE | Original lifecycle | Four namespace scopes/44 actions; native pool/backing and caller/ownership observations; normal closes passed | Final persistence/identity acceptance below |

## Frozen artifact and source identity

No new product/backend/kernel implementation was needed for the completed tasks.
The exact native candidate is base `e71db1bd6b2d76567fbf0e61cb826a88fa6df817`
plus overlay SHA-256
`4e9d1aa3704ca341e7c92e002b9bbaa04cce3ed8156bd80a7a6777c6f2e59f6e`.
All 636 retained source files, overlay, archive and three product binaries were
verified before packaging. Linux workflow SHA-256
`7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35`
exactly matches correction `4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c`.
This is not a later whole-tree build. Its original native workspace
check/test/build result remains **199 passed, zero failed, 15 ignored** under
its recorded toolchain/profile. Unrelated historical rustfmt drift remains
recorded in the original receipt; it was not silently relabeled passing.

Native RPM: `lurker-0.1.0.20261128.1.ntfscandidate1-1.x86_64`.
RPM SHA-256: `1df61e84d815adb62cc83b6563f33c51af1fe29a48836dc53e98d0f0258ee3d0`.
Full-six input archive: `d9412f6dc0eacd3981f9aa4f1ef2b45cfd79f2b5796729267175f335340af42f`.
Installed prefix: `/usr/lib/lurker`; root ownership/ancestry, installed binary
hashes and `rpm -V lurker` passed before runtime and again at final inventory.
Only the task's older RPM was upgraded; historical prefixes were preserved.

| Installed component | SHA-256 |
|---|---|
| CLI | `6ee98ef6920c24f353f6391a8071373f56a90b727f430b773b25eba39d4f9642` |
| Helper | `bbf25ea9e8a871e94c8975b9b2c5a5a02939a6d45e3d71dae5b537714c9a01ee` |
| Desktop | `fdf121793c596291b5d02dce144ef8c9ab4816eacb7d59ef36a0ca70485616ed` |
| Private VeraCrypt creator | `c22289d1928f97974ea88c2232f9f206e97d9431ff1f9410d464808aed21aee0` |
| Private VeraCrypt transport | `3451f18f50786498da163fba94766f5b4a632761fc5f97be8cf60f9555a5a534` |
| gocryptfs | `44a9b0430a8fa8b680e7c91707a45f2bd0dfd8d45329cd6e2abb721b529c21c1` |
| CryFS | `2ec7b6f5bd7b999b81750fec75ffb3ca13174f4643d2326ba250143e9f444a14` |
| Cryptomator helper JAR | `216831ca8a3b8abadf2d5118056768423e20779ea3e788c9c68e3698dde2d65f` |

Complete installed manifests, source/patch/license and runtime inventories:
`delivery/installed-provenance/`. The SDK retains its original Debian donor
identity; the Rust products were built natively on openSUSE. Filesystem drivers
and FUSE remain external host prerequisites.

## Decisive runs and validation

| Run | Full harness commit | Result / local evidence |
|---|---|---|
| `20261128T072626Z-85393a38` | `94664928ef97a797ebe7ea681c9b7c050f843d5a` | Native package/install passed; `delivery/delivery.json` and copied runner manifests |
| `20261128T073104Z-07cd4672` | `0cc1fcb099cdede62a8347e585f4e87bdf2877bb` | Four installed acceptance stages passed; `installed/` |
| `20261128T073414Z-d35e18e5` | `b5bbb1991ff7b007818f507cfc6a53b1e00f90a0` | Eight filesystems, 32 scopes, 352 actions, 304 helper operations, 64 foreign denials passed; `supplements/FILESYSTEM/` and copied runner manifests |
| `20261128T074855Z-fd412dfc` | `07fbe3f1a231a5bf90b233ad0676f9a4df4c6b82` | Maintenance refresh found no updates; diagnostic controller captured a failed UFS2 sample, **not a UFS2 pass**; `ufs2-applicability/` |

Installed NTFS: fresh LUKS1/LUKS2/privileged VeraCrypt CLI containers and LUKS2
helper completed 28 operations, twelve payload opens and 48 actual foreign-user
denials. Every new root remained UID/GID 1300 and 0700 through normal reopens,
with owner I/O before/after. The separate old-root clone opened/closed twice with
its deliberate 0777, ACL and data unchanged; original image/key hashes matched.
This is preservation evidence, not a privacy pass for that old root. Four NTFS
namespace scopes passed 44 actions and normal closes. The installed desktop
passed the real X11/winit/software-window probe (`installed/desktop-window.json`).
Earlier six-component permission gates retain their unchanged candidate identity.

Every eight-filesystem scope used the installed helper as UID 1300: one fresh
LUKS1/AES/binary-keyfile container followed by actual gocryptfs, CryFS and
Cryptomator plaintext over that native backing. It passed the pinned three-PDF,
page-text and second-file payload write/close/reopen/append/close/reopen/verify.
The common namespace worker is `0071bd80c7e9d45e37a163630836b78f6a0d8cf9`, SHA-256
`9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6`.
All scopes bind actual caller/provider/mount/backing identities, eleven actions,
worker exit zero, protected byte/ownership/mode preservation, normal close and
reopen, deleted namespace absence after reopen, and final normal close.

XFS/APFS/UFS1/HAMMER2 each additionally passed sixteen real UID/EUID 65534
list/read/write/create refusals with zero capabilities, independently traversable
ancestors/public control and owner access before/after. Directory plaintext
refusals demonstrate owner-only FUSE mount admission, not selective filesystem
ACL support. Existing APFS ACL limits and representative permission scopes on
other filesystems remain unchanged. These custom runtime counts are distinct
from unit tests: the runtime-only recipes correctly record zero Rust unit tests.

Exclusions: no new device, unprivileged FS5, cipher permutation or reboot suite,
and no NTFS-selected GUI callback pass is claimed. The assigned installed
CLI/helper routes, desktop window, package and namespace paths were exercised.
Historical physical/frontend/reboot results keep their own source/artifact and
boot identities. No force import, repair, forced unmount or shutdown hook
supplied a normal-close pass.

## UFS2 finding and precise remaining dependency

The installed external driver remains SHA-256
`6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63`:
upstream `ee5c4a447da98220a11edb69a225d51379afc4fb` plus the retained no-replace,
barrier and pagination patches. Local allocator source hashes match the retained
cohort (`preflight/ufs2-source-identities.json` and coordination record). The new native
512 MiB empty UFS2 fixture used `bsize=32768,fsize=4096` and actual UID 1300.
Seven namespace actions passed; `unlinkat(child.bin)` then returned EIO before
parent fsync. **Worker exit was 1; actual daemon exit was 101.** The daemon log
captures `blk_free(bno=4176,size=32768)` and the assertion at
`rufs/src/ufs/balloc.rs:125`, matching Fedora's observed failure. The daemon's
own unwind removed its mount; this is not a product normal-close pass.

Failed original retained unchanged at:
`/var/lib/lurker-native-fresh-20261127-data/host-finish-20261128-opensuse/ufs2-installed-applicability-1/empty/native.img`.
Post-failure SHA-256:
`4e88d41d9cb4973d18f7626c4bdd420fa769a4781a1f7d04175176ccc5f96f63`.
Raw daemon/backtrace/syscall/namespace receipts are under `ufs2-applicability/`.
The prefill continuation was unstarted after the first known failure.

The shared userspace remedy is now published on the Fedora finish branch:
`e737d049b9b258dff5d17e559d1d3807f6505938` (fragment-unit correction),
`79fb5a8f3ed8630587723c3237f4b7aafe7eab71` (public prerequisite reconstruction),
`91a9de60b3d4394ec67b916f2a445b13bb23d81c` (upstream license).
Fedora has completed its own native qualification. These commits have been
reviewed during this assessment but not consumed or installed on openSUSE.
This is now actionable local work, not a pending peer publication. Build and
qualify the external driver natively, then run the held UFS2 scopes using the
unchanged installed Lurker candidate. No donor pass is an openSUSE pass.
No competing allocator patch, kernel development or support-score change was made.

## Host checkpoint and custody

Leap 16.1/x86_64, kernel `7.3.6-lp160.4.gf857b30-default`, boot
`2bdca963-ae17-4459-90f5-1a9765f79d29`; qualified module/kernel cohort preserved.
Rust/cargo 1.100.0, managed Python 3.15.2. Initial RAM was 3.8 GiB (3.4 GiB
available), no swap. Existing native binaries/caches were reused; no Rust rebuild
or new heavy host job was required. Repositories refreshed successfully and
reported no updates. No reboot, new authorization, hook or host configuration
change was introduced. Initial noninteractive sbin discovery failures were
recorded and corrected with explicit paths before use.

Independent final inventory: `preflight/independent-final-inventory.json`.
No Lurker/backend/build controller, owned plaintext mount, loop, mapper, ZFS
pool or runner lock remains. RPM verification still passes; all product hashes
match. Root has 7.8 GiB free, utility 25.5 GiB, /tmp 1.8 GiB. Utility disk serial
`lkr-build-opensuse` and its original private storage binds remain attached;
no physical scratch disk was touched. Eight closed encrypted supplement images,
private recovery factors, installed acceptance fixtures and the failed native
UFS2 original remain intentionally retained under the owned evidence directory.
No unknown worker remains. All raw logs/large artifacts stay outside Git.

Claim `claims/opensuse` remains owned by this session for the continuation;
all dispatched jobs above are terminal. No deep-memory inspection or kernel
injection/debugging was required or queued. The host assignment remains active
because local UFS2 integration, its product supplements and final acceptance
checks are incomplete. No user scope decision or new owner permission is needed
to consume the published correction. No main merge, push or public release occurred.


## Requirement-by-requirement completion audit — 2026-11-28

**Conclusion: the host assignment is not complete.** The earlier case-level
passes stand, but the previous "only the peer remedy remains" description was
too broad. The remedy is available and the following local work remains.

### Verified case results

A fresh remote audit re-read all eight filesystem receipts and rehashed **716**
raw command stdout/stderr files. All **32** scopes, **352** namespace actions,
**304** helper operations and **64** foreign access denials matched their
recorded outcomes. Namespace workers had actual UID/EUID/GID/EGID 1300 and exit
zero. Each inner reopen check verified namespace absence and the five payload
hashes/metadata. No failed action, log mismatch or unknown worker was found.
Evidence: `audit/requirements-evidence-audit.json`.

Installed NTFS receipts independently confirm four workflows, 28 operations,
48 foreign denials, four namespace scopes/44 actions, preserved old-root
metadata on two opens, and unchanged original ciphertext/key hashes. The actual
installed binaries still match the frozen candidate. `rpm -V lurker` passes.
Evidence: `audit/ntfs-acceptance-audit.json` and `installed/desktop-window.json`.
These are the retained candidate's installed paths, not a later whole-tree pass.

### Open requirements and bounded follow-up

| Requirement / gate | Evidence finding | Work still needed |
|---|---|---|
| UFS2 remedy integration | Host still runs failing driver `6ca60980…`; published correction has not been consumed here | Review/cherry-pick the named ready commits; reconstruct exact public sources/patches, build and test on openSUSE; prove native empty/prefilled controls, trusted install, old-driver backup and provenance |
| UFS2-NAMESPACE | No passing product supplement receipt exists | Run native encrypted UFS2 plus gocryptfs/CryFS/Cryptomator on UFS2: eleven actions each, exact driver/layout identity, protected payload, zero worker exits and normal closes/reopens |
| UFS2-PERMISSIONS | Prepared representative 128 MiB LUKS1/UFS2 sample is unstarted | Complete owner I/O and actual foreign-user denial with traversable ancestors, capabilities and explicit process identity |
| Prepared permission controller inputs | Both `foreign-uid-proof-20261127-v1/controller-v2.py` and `plan-ufs2-v2.json` are absent at the wrapper's current remote paths | Correct/stage the hash-pinned historical inputs; validate the adapter before launching the product sample. The guard/input-check attempt ended in FileNotFoundError; it is not a passing positive qualification |
| Full-backing reopen persistence | Supplement folder vaults reopen while the encrypted outer backing stays mounted; the batch closes the outer backing only at the end, without subsequent verification | Reopen the retained complete backing and each inner vault; verify native/inner protected bytes and metadata, removed namespace absence, then close normally. For NTFS the installed namespace controller records mount/unmount but no namespace reopen. Use narrow reopen acceptance, not a repeated namespace/cipher/device matrix |
| Literal UID/EUID/GID permission evidence | Foreign probes record actual/effective UID, supplementary groups, zero capabilities and access denials, but not explicit real/effective GID fields | Record real/effective GIDs in targeted actual permission checks for NTFS and XFS/APFS/UFS1/HAMMER2. Owner GIDs already appear in namespace receipts. This is an identity-recording gap, not an observed access-control failure |
| Final installed/host/report closeout | Current package integrity and clean host inventory pass; final UFS2 and follow-up work have not run | Recheck affected installed paths, unchanged package/source/engine identities, failed originals, hooks/auth/mounts/devices/resources after the last job; reconcile all receipts, commit final results/checkpoint and release the owned claim when finished |

The persistence follow-up closes the complete storage hierarchy actually used
by these fixtures. Existing inner-reopen results remain valid within their
recorded scope; no final both-layer proof is inferred from a clean unmount.
The general benchmark's actual GID and close/reopen requirements are at
`opensuse.md` lines 449–461. The eight-filesystem controller ends after its
outer unmount; it has no final complete-hierarchy reopen. No namespace actions
need repetition solely to add that acceptance observation.

### Corrected upstream comparison provenance

The earlier independent review of Fedora comparison v1 is **invalid as an
unmodified-upstream comparison**. Source files matched the pin, but Cargo built
into the runner target while Make copied the retained driver from another
target. Matching that copied binary to its receipt did not prove its source.
Runs `20261128T073210Z-eafb50c2` and `20261128T125159Z-181f24b8` must not supply
upstream attribution. Their raw records are preserved as invalid attempts.

The corrected comparison is v3 in run `20261128T125332Z-527e9c34`, with explicit
Cargo/copy target binding and actual binary SHA-256
`49741d1b11fc49337d24ea508563f0bdab655903d248732d51c47f8a53cb47fc`.
Its empty-layout receipt records unlink EIO, worker exit 1, daemon exit 101 and
normal driver-owned endpoint removal. Fedora's corrected candidate then passed
two native controls with worker/daemon exits zero. These owner receipts and the
published minimal patch establish remedy readiness; they do not establish an
openSUSE installed pass. Evidence: `audit/shared-remedy-readiness.json` and the
named committed Fedora result report `8aa2ba94bc8ff477078da4cc14570b627227d2b1`.

### Current state and scope

The current remote audit confirms the original boot and installed RPM, failing
external driver still present, no active controller/backend, no runner lock,
no loop/mapping/ZFS pool or owned plaintext mount. Both prepared permission
input paths are absent. This assessment ran read-only receipt/provenance/host
checks; it did not install a driver or rerun filesystem workflows.

No additional filesystem/backend, cipher permutation, device/reboot campaign,
novel kernel work or deep-memory/debugging stage is required by this audit.
Earlier accepted product/device/reboot qualification is preserved under its
original identities. Remaining work is the existing UFS2 assignment plus
narrow final validation/reporting gaps above. Capability ratings are unchanged.
