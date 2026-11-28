# Debian host finish — six assigned tasks complete after frontend closeout

Current scope clarification and independent plan reread:
`debian-plan-reread.md`. The user excludes GUI testing and accepts helper/native
mounted-filesystem evidence without requiring every operation through `lurker`.
The reread checks all six tags against raw receipts/logs and fresh host identities;
no assigned work remains under that clarified scope. The GUI follow-up below is
preserved as supplemental work, not a current completion requirement.

The desktop/frontend gap identified at 13:53 UTC is now closed by fresh Debian
validation and a strengthened final audit. The earlier unconditional completion
claim was premature; the current completion rests on the additional receipts,
including failed attempts and cleanup, in `debian-frontend-closeout.md` beside
this report. `debian-interruption-audit.md` preserves the actual cybersecurity
interruption and the assessment that led to this follow-up.

Branch: `host-finish-20261128-debian`. No main merge, external push or public
release was performed; unrelated canonical changes were preserved.

Original handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae`.
Latest plan: `321488147f0a3bcb68bba7c6a8026e8b13d0064b`, consumed as
`ad1b529f0689ce7f8e6ebfe2eda8c00dde30bfba`. Its independent implementation
authority supersedes the historical peer-ownership blocker. Final canonical and
branch plan blobs both equal `dde10469730dcd48da9b03a28704fb24535827bb`.

## Task ledger

| Tag | Decisive acceptance | Result |
| --- | --- | --- |
| NTFS-DEPLOY | Native package; trusted installed CLI/helper/desktop and backend provenance; 1,115 manifest files; clean package integrity | Done; installed-helper and current desktop callback acceptance now pass |
| NTFS-PRIVACY | Four fresh native routes, owner payloads and 48 foreign-user denials; two separate old-metadata preservation opens | Done |
| NTFS-NAMESPACE | Four actual scopes, 44 actions, zero-exit workers, protected hashes/metadata, normal closes and both-layer reopens | Done |
| HAMMER2-NAMESPACE | Four actual scopes with the same acceptance on matching official 7.3.4/module cohort; default 6.12 restored | Done |
| UFS2-UNLINK-DIAGNOSIS | Installed and unmodified upstream syscall/daemon failures establish cause; minimal userspace repair passes matching regression | Done |
| UFS2-REQUALIFICATION | Corrected trusted external driver with installed CLI/helper: four scopes, 44 actions, payload cycles and both-layer reopens | Done; affected desktop Auto-open/persistence/close acceptance now passes |

## Exact products, source and validation runs

Application source: `6b58e2cb2f0ea7344f9ac101d691e39a7ca0ae02`, including NTFS
correction `4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c`. Later branch changes affect
the host plan/controllers/report, external UFS2 patch and existing opt-in desktop
test module. The frontend follow-up verifies 140 application/Cargo input identities
against this candidate, hashing only the production prefix of `main.rs` before
its test module. Production code, private engines and installed products are unchanged.
Product, external-driver and harness identities remain separate.

| Gate | Run | Actual result |
| --- | --- | --- |
| Workspace check/test/build all three products | `20261128T072600Z-046f7650` | 199 passed, 0 failed, 15 ignored |
| Exact-source staging and Debian package | `20261128T072753Z-00b24c08` | Passed |
| Installed NTFS privacy/payload/namespace | `20261128T073208Z-e86bf717` | Passed |
| NTFS both-layer reopens, old metadata, desktop launcher | `20261128T073558Z-7055f97e` | Passed |
| HAMMER2 four scopes and both-layer reopens | `20261128T073914Z-741aea2b` | Passed |
| Old installed UFS2 reproduction | `20261128T074247Z-37668a1b` | Actual driver failure captured; cleanup observer error retained |
| Unmodified upstream comparison | `20261128T075154Z-2ae0213d` | 28 unit tests pass; native failure captured, daemon 101 |
| Corrected UFS2 build/native regression | `20261128T081609Z-21eb0d45` | 28 passed, 0 failed, 0 ignored; 11 actions and daemon/worker exit 0 |
| Corrected installed UFS2 scopes and reopens | `20261128T081832Z-afcfcd18` | Passed |
| Final receipt/artifact/resource audit | `20261128T125506Z-6bbd877e` | Implemented gates passed; desktop storage/frontend gate was omitted, as reassessed below |
| Current desktop unit/native callback acceptance | `20261128T140939Z-fc9ae842` | 48 passed, 0 failed, 1 ignored; three explicit native callback cases pass |
| Strengthened final audit and frontend evidence rejection checks | `20261128T141303Z-9ee3059a` | Passed; six invalid evidence variants rejected |

Full harness commits in the same row order:

1. `6b58e2cb2f0ea7344f9ac101d691e39a7ca0ae02`
2. `5c3a8ec855cc2e239e616fdef262d09277e2ce17`
3. `0a4b0e44267801d0db4923e3567a09954e6740f1`
4. `bf7352afabcecd8524da0f66ba58f66e914623b4`
5. `24658df7787528ab954d6cf2272b0faa8892dbff`
6. `729708ba5cbbb24722b9f63f436b6460199818ba`
7. `847f1e567f2e731df22ed099e695f93fefd982de`
8. `215c31b5af0c8f21a959dd56abb1c646d96a66f8`
9. `5e07968b144284c3cdcfe9b9bfd0dd318b635d91`
10. `d1ca87bc98017b0d64ef3feb2090a62a5a33c0fa`
11. `807efa8c8a1db5ec527a720ef95ec159881fe415`
12. `721ca88156c399cf3ffe9e8211a2243d079b2795`

All builds/tests ran on Debian with managed Rust/Cargo 1.100.0, Python 3.15.2,
one Cargo worker, verified existing caches and the evidence disk. Initial APT
refresh/full-upgrade preview found zero updates and no holds. No new toolchain,
authorization or shutdown hook was installed.

Package: `0.1.0+hostfinish20261128.6b58e2cb2f0e`.
The verified 75,256,968-byte installer is also collected locally at
`artifacts/lurker-0.1.0+hostfinish20261128.6b58e2cb2f0e_amd64.deb` under the evidence root.

| Artifact | SHA-256 |
| --- | --- |
| Debian package | `e3c4bcc6601c553a7116ec007f93eafaeeb5840b3db7b6d225cc5cff7f297ff4` |
| Complete staging archive | `9afb4e2a374ca32451fb6faaf9b85888afe8fda0cc01ff6149679239b3e8f859` |
| CLI | `541a10f8c0daf06debc81f06a6700a622d27aba2125f1a309317d6bcadfa229c` |
| Helper | `42247efaa6db594c12f67ff8f2e9d9cb19daba18688d3812033b812eae4981a7` |
| Desktop | `51cd50080880faf49568b3d7f810e8ce397d533a712048cd2750663238801c6c` |
| Corrected external UFS2 driver | `0526e98913c851c8c8781f174f295e57dcdae082c8c1889dbd6c22337e6ec65c` |

Native-only VeraCrypt creator, gocryptfs 2.7, stable CryFS 1.0.3 and exact-source
Cryptomator Linux SDK passed strict staging provenance/dependency/license checks.
Filesystem drivers and FUSE remain external. The final audit reverified all 1,115
installed files, Rust notice provenance, administrator ownership/ancestors and
empty `dpkg -V` after the UFS2 prerequisite update. The application was built at
its exact recorded whole-tree source; the prior single-file overlay is only a
shared implementation reference.

## NTFS

**Already done:** Earlier container/device payload/persistence coverage and the
committed new-root correction retain their original identities.

**Work completed in this run:** Built and installed the package above. Fresh AES
LUKS1, LUKS2 and privileged VeraCrypt CLI file containers plus the LUKS2 helper
route passed write/sync, normal close, reopen/verify/append/new-file, close,
reopen and all five final hashes. Twelve opens show root 1300:1300/0700 and owner
success before/after 48 actual foreign list/read/write/create denials. Foreign
UID/EUID/GID/EGID are 65534, capabilities zero, invoking group absent, ancestors
actually traversed and public traversal control readable. No test-side root
chmod/chown supplies the correction.

The separate old-root clone deliberately records root 0755, payload directory
0751, page 0604 and marker 0640 as the ordinary owner. Two ordinary reopens retain
all ownership/modes/inodes/hashes; original ciphertext stays unchanged. This is
preservation-only, with no privacy claim for that permissive old root.

Native NTFS inner and real packaged gocryptfs/CryFS/Cryptomator plaintext over
NTFS each pass eleven actions and zero worker exit, protecting five PDF/text
payloads and metadata. Both-layer reopens preserve hashes and namespace deletion
absence. Provider is ntfs3 with independent NTFS superblock proof. Helper replies
are strict whole-stdout JSON. The installed desktop launcher renders a real
1280×860 X11/winit software window (1,125 sampled colors), with no loader override
and all owned private display resources reaped.

**Frontend closeout:** The current production callback code with the installed
helper passes Auto-open, three mounted write/persistence phases and three normal
closes for helper-prepared NTFS, observing `ntfs3` each time. A separate current
default-filesystem desktop create/mount/write/reopen/close test passes. Linux's
desktop does not expose explicit NTFS/UFS2 creation; that remains the CLI/helper
API path. The separate installed desktop window receipt stays renderer evidence.
No additional device, cipher, credential or reboot campaign was introduced.
Optional unprivileged VeraCrypt is outside
this native-only candidate's assigned scope.

## HAMMER2

**Already done:** Documented native create/read-write, persistence and caller
qualification on the existing matching cohort were reused as historical input.

**Work completed in this run:** One exclusive official 7.3.4 window completed the
native inner plus three directory-engine scopes: 44 actions, four zero-exit
workers, full protected payloads/metadata, normal closes and both-layer reopens.
Caller UID/EUID/GID/EGID is 1300. Native writable mount identity and eight-byte
HAMMER2 magic were verified; Debian libblkid has no HAMMER2 probe.

Kernel `7.3.4+deb13-cloud-amd64`, package `7.3.4-1~bpo13+1`, boot
`3856be6f-ac5c-4ed5-9040-a800297388af`.
Upstream linux_hammer2 `09c130bf8bac021b0bb6a8ed9c9685a5bd9bbbd0`.
Source archive `a6364d373bf297d58d0dfc51fd1b85f676d7f68e60618f7c35ae286118e2cba4`.
Module `73ecf4e8f34870e3a6254256a0d6fd79a6c1b88ba64b8487df5190b4d18621ba`.
Hashes/vermagic match the qualified cohort; no driver/kernel was rebuilt. The 6.12
default and other modules were preserved, then restored normally.

**Still remaining:** None. Four valid fresh namespace fixtures supplement the
earlier full matrix without relabeling or repeating that entire matrix.

## UFS2

**Already done:** Earlier payload lifecycles retain their narrower identities.
The historical namespace failure and immutable ciphertext remain preserved.

**Work completed in this run:** Strace establishes `unlinkat(child.bin)` returning
EIO before parent fsync. Actual daemon exit is 101, distinct from worker exit 1;
the unwind runs through `blk_free -> inode_free -> unlink` to the assertion at
`balloc.rs:125`. Unmodified upstream reproduces this with equivalent regular-file
transport, 512 MiB size, 32768/4096 geometry, UID 1300 and namespace workload.
The original encrypted product transport remains separately identified. Upstream's
28 passing unit tests do not clear its failed mounted namespace workload.

The address `bno=4176` counts fragments. The old boundary expression combined it
with byte-sized block/fragment sizes and rejected a valid whole-block release.
The minimal repair takes the offset modulo fragments per block, retaining the
bound check. Only `rufs/src/ufs/balloc.rs` changes beyond the existing qualified
Linux patch set. This is an external native userspace Rust driver correction;
no kernel code, ABI or encryption behavior changes.

| Reproducible input | Exact identity |
| --- | --- |
| Upstream fuse-ufs | `ee5c4a447da98220a11edb69a225d51379afc4fb` |
| Source archive SHA-256 | `b8b75a51a12f05090388f5aeff1f11b53f0482ab8299edfee7ccac40d4923243` |
| Existing NOREPLACE patch | `c9d71d6a6c24f69b0e1d64653983ad9995e9fd8e7b0b3409dc8deabdc352dc13` |
| Existing BARRIER patch | `292718aec4842afc10668c293dc5d3137abaad77bae49fed8e539be5325932a7` |
| Existing READDIR patch | `e5749cfe9b04b036843c43d5a75ccdb03af2f28c46add783dccdcca64ee41134` |
| New fragment-boundary patch | `b1d0291ada1389f64ec1822db77da7302aa2b61e582503c6d17349fd3febfaab` |

Ready repair: `215c31b5af0c8f21a959dd56abb1c646d96a66f8`.
Patch: `DIRECTIVES/PLAN/HOST_FINISH_20261128/DEBIAN_FUSE_UFS_FRAGMENT_BOUNDARY.patch`.
Reproduction/build: `debian-ufs2-candidate.json` / `debian-ufs2-candidate.py`.
The controller verifies the reconstructed baseline against the installed cohort's
source manifest, applies the correction, builds with the upstream Makefile using
one worker, runs 28 unit tests and the identical eleven-action regression.
Worker and daemon now exit zero; normal native unmount succeeds. The old installed
driver remained untouched until that gate passed.

The verified binary was installed root:root/0755 at `/usr/local/bin/fuse-ufs`,
with trusted ancestors and an exact old-driver backup under
`/var/lib/lurker-host-finish-20261128/fuse-ufs-before-fragment-<old SHA>`.
Application/private-engine hashes and package integrity stayed unchanged.

The installed CLI/helper then passes native LUKS2 inner and all three directory
backing scopes: 44 actions, four zero-exit workers, five protected hashes/metadata,
normal closes, and backing plus plaintext reopens with namespace deletion absent.
Independent superblock evidence proves UFS version 2. Actual root driver PID/birth,
executable and candidate digest are bound to mapped source/mountpoint; actual
packaged folder engines are identified. This qualifies the named four-scope
repair; no extra cipher/device/fault campaign was added.

Shared impact for later integration: hosts using this exact userspace allocator
may review the named patch against their own pins/patch sets, rebuild and validate
natively. No other-host pass or kernel/native-FFS correction is claimed. The broad
open upstream allocator rewrite was reviewed as optional input and not adopted.

https://github.com/realchonk/fuse-ufs

**Frontend closeout:** Helper-prepared UFS2 now passes current desktop Auto-open,
write/sync, close/reopen, append/new-file, close/reopen, byte verification and final
normal close, observing `fuse.ufs` on all three mounts and using the repaired
installed driver. No active driver or storage resources remain. Ordinary logs,
strace, source comparison and unwind output sufficed; no deep-memory inspection
or kernel injection/debugging was used or remains. Existing historical failed
plaintext integrity remains unproven; those originals were not repaired or used
as passing fixtures. Upstream experimental-write and no-ACL limits are unchanged.

## Evidence, failed attempts and final inventory

Local evidence:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/debian/`.
Remote evidence:
`/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128/`.
Runner manifests/results/source archives remain in this branch's ignored
`target/remote-test/<run-id>/`. Remote terminal sources/results were byte-compared
off `/tmp` under `retained-jobs` and `retained-final-jobs-1`.

Decisive local JSON: `validation/ntfs-closeout.json`, `hammer2-closeout.json`,
`ufs2-upstream-comparison.json`, `ufs2-candidate-summary.json`, `ufs2-closeout.json`
and the original `final-audit.json`. The superseding `final-audit-2.json` also
requires `frontend-storage.json` and `frontend-retention.json`. It independently
checks raw command exits/log hashes, all namespace actions/workers, payload/metadata, both-layer reopens,
foreign identities/denials, old metadata, desktop, installed manifest/ancestors,
driver, boot/defaults and failure hashes. It is receipt/artifact/resource
verification, not another runtime matrix claim.

| Collected artifact | SHA-256 |
| --- | --- |
| Original `validation/final-audit.json` (frontend gate omitted) | `72afa8f2804fca4485cab520ffebaeb72098fe9dd421cbf26b0e27ec924ee05d` |
| `validation/normal-stage-evidence.tar.gz` | `ae686b665a3bc55c92bbf5b5816c0038a60c231dde2c15066169b9d7fba05f7c` |
| `validation/ufs2-upstream-evidence.tar.gz` | `24efc1f07469494eff411daa7c95e51bcb0cf3df92b7a266c47f54b699e1e915` |
| `validation/ufs2-correction-and-final-evidence.tar.gz` | `efa49bc19d2ce8182fb8afe2d07131e84edf22a22120be22d1e9d263a7ece913` |

Failed/partial attempts remain explicit. Old installed and unmodified upstream
controls fail natively with daemon 101; diagnostic runner success means evidence
capture only. The first installed-driver controller attempted an unnecessary
second unmount after panic unwind had automatically removed the mount; its failed
result remains with independent terminal-state reconciliation. The controller was
corrected before subsequent runs. A retention inventory used the wrong absolute
GRUB-tool path; prior copies/hashes succeeded and the correct command was then used.
An initial patch context-form diff check and absolute-directory apply check were
rejected; the zero-context patch and checked working-directory invocation passed
before candidate dispatch. These are preflight invocation corrections, not
filesystem passes. Historical blocked checkpoints remain in Git history; the
latest plan removed that blocker and no approval is pending.

Retained failure hashes:

- Historical encrypted snapshot, mode 0400:
  `3fdd8bb48892d51cba4b39c1aac8653bebc5062fca1d3196e3fc9ce1f1cad474`.
- Old installed-driver native diagnostic:
  `5446495ce9364e62ce3accc29be369f9cb424c5d5eff5cc9951cf7c7bd538a5e`.
- Unmodified upstream native diagnostic:
  `ebfb86c8ad1ba5734bbd5cf0bc4eb070f0d850a90b051564eb535a513b1bc88c`.

Original pre-follow-up final inventory: default kernel `6.12.118+deb13-cloud-amd64`, boot
`4445b401-a9b1-4b58-876d-7c96a95b5172`; unchanged `/etc/default/grub`, empty
one-shot selection. No test worker, runner, mapper, loop, plaintext mount or
private display resource remains. No authorization/hook was added. Evidence and
closed fixtures/caches intentionally remain on the identified 128 GiB ext4 disk,
UUID `1f49c989-f748-4493-af93-0f0c58037595`, serial `lurker-fresh-debian-`.
The separate 1 GiB scratch remains closed/untouched, UUID
`20ed49c0-56a6-4686-aa05-c3f7d38aa2ea`, serial `lurker-fresh-debian`.
Storage remains above the 2 GiB floor: root about 2.6 GiB, evidence about 10–11 GiB.
Old installer, driver backup and pre-window GRUB backups are identified. Failed
fixtures belong to this completed Debian run; next action is preservation for
review, with no active worker or planned repair.

Final inventory: `validation/final-terminal-inventory.txt` and
`validation/final-disk-and-prefix-inventory.txt`. The independent final session
inventory has no folder session or loop-lease directory; only the inert folder
lock file remains, and no native runner lock exists. Its receipt is
`validation/final-session-inventory.json`. The original host claim was released after
those accounted results, then reacquired for the frontend follow-up below. The
13:53 reassessment correctly held completion until that missing gate was closed.

## Superseding frontend completion and inventory

Follow-up details, both failed setup attempts, exact source/artifact equivalence,
raw evidence and acceptance limits are recorded in `debian-frontend-closeout.md`.
The stronger audit requires actual storage callbacks; window-only, no-storage,
missing-UFS2, wrong-helper, incomplete-event and wrong-source receipts all fail its
regression checks. The previous frontend gap is closed; all six assigned task tags
are complete within their recorded scope. Finalized support scores are unchanged.

The post-run inventory at 2026-11-28T14:14:09Z verifies no active test
worker, mapper, loop, plaintext mount, loop-lease directory, frontend fixture root
or remote runner lock. The inert folder lock alone remains. Both failed frontend
fixture trees were copied off tmpfs and byte/mode verified before their original
paths were removed; they remain on the evidence disk. Root free space is
2,800,836,608 bytes and evidence free space is 10,649,755,648 bytes after retention
and archiving. Kernel, boot, disk identities and package bytes are unchanged.
Local `validation/frontend-final-inventory.json` supersedes the earlier live-state
inventory. Cross-host integration/release remains outside this host assignment.
