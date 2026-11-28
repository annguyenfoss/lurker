# FreeBSD host finish results

Branch: `host-finish-20261128-freebsd`. Handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae`; all eleven host plans and manifest verified in that tree. Only the three explicitly authorized guardian WIP files were adopted after exact retained-manifest comparison and source review; canonical originals remain unchanged.

All 29 assigned tasks are complete within the requested native/configured scope.
The fresh audit identified two delivery/documentation omissions, both now closed:
the installed replacement package includes the measured shutdown-watchdog guide
(F1), and CODEBASE.md describes the qualified physical guardian route (F2).
See `../AUDIT_FREEBSD_20261128.md` and the final delivery addendum below. Earlier
package identities and intermediate audit findings retain their historical scope.

Frozen product `7c919a7ea6f3641449c204e33f4c5baabc08cbaf`, current canonical package
`fdb290e9876cd1397b36025f3da9345085c88e5b83149a770c9bd6dbf3473104`,
installed CLI/helper, actual desktop callbacks/window, and both configured
ordinary-reboot cohorts pass. The ledger and final inventory below retain their
artifact/result evidence; the final addendum closes the audit's delivery work.
Chronological checkpoints retain their original failed/partial results and
earlier next actions. Historical installed d601bc5 results retain
their original scope. No capability score or support-matrix rating changed.
The historical damaged ext4 image and both diagnostic copies were deleted after
qualification at the user's explicit request. Their diagnosis, recorded hashes
and test results remain. The cleanup addendum below supersedes earlier retention
statements.

## Fresh inventory

SSH and `sudo -n` succeed. Host: FreeBSD/amd64 15.1-RELEASE-p7 GENERIC; boot `1795847045.698451`; physical RAM 8,541,143,040 bytes, swap 1 GiB. Root/tmp free at first observation: 2,176,905,216 bytes. Buildpool is mounted. Base pools only; no MD or native sessions and no engineering worker observed. The existing runner active-job directory is absent. Historical failed fixtures and shutdown target files remain untouched; shutdown activation is absent. The Rustup-managed Rust1.100.0 toolchain is reused. A later refreshed maintenance check found no pending dependency/OS upgrades; the local product/package-name collision and its scoped lock restoration are recorded below.

Evidence root (absolute): `/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/freebsd/`. Initial read-only collector stopped at an incorrect `/usr/local/bin/pkg` path; corrected tool collector uses discovered `/usr/sbin/pkg`. Both observations are retained under `preflight/`.

## Task-to-case ledger

Cryptomator rows share one native ZFS pilot, followed by individual encrypted backing/caller/privacy/namespace/persistence cases. Btrfs/XFS share guardian composition and lifecycle, then GELI/VeraCrypt containers before owned devices and frontend delivery. Both configured shutdown cohorts and the preserved-image native/product comparison now pass their assigned checks. Affected remote workspace/native/package/CLI/helper/desktop checks are complete. Deep-memory/kernel-injection/debugging operations: none queued.

| Filesystem | Assigned tag | Final evidence |
| --- | --- | --- |
| ext4 | FREEBSD-CRYPTOMATOR-EXT4 | Done: GELI file and owned-device Cryptomator caller/privacy/namespace/inner+outer persistence; canonical package/helper/desktop and both configured reboot backing source kinds pass |
| ext4 | EXT4-SHUTDOWN | Done: configured43+18 cohorts pass nonforced writable reopen, all five hashes/new caller writes; damaged original native refusal precisely reconciled and preserved below |
| ext4 | EXT4-DELIVERY | Done: package661d30f5 install/remove/reinstall verifies all1220 entries; actual Slint/helper lifecycles and installed winit window pass |
| btrfs | BTRFS-SERVICE-COMPOSITION | Done: reviewed three-file adoption, native composition11 + six primitive regressions; receipts below |
| btrfs | BTRFS-CUSTODY-LIFECYCLE | Done: reviewed native05 composition, real workers, native READY/absence, sticky failures, caller transition, terminal ACK and file/device custody controls pass |
| btrfs | BTRFS-CORE-ADMISSION | Done: persisted Create/open/close/recovery and helper fence pass for GELI/VeraCrypt containers and guarded data partitions; admitted7c919a7 |
| btrfs | BTRFS-PRODUCT-QUALIFICATION | Done: installed GELI/VeraCrypt file/device CLI/helper payload/privacy/namespace/failure controls plus both configured reboot source kinds pass |
| btrfs | BTRFS-RELEASE-FRONTENDS | Done: package661d30f5 install/remove/reinstall verifies all1220 entries; actual Slint/helper lifecycles and installed winit window pass |
| xfs | XFS-GUARDIAN | Done: reviewed native05 composition, real workers, native READY/absence, sticky failures, caller transition, terminal ACK and file/device custody controls pass |
| xfs | XFS-CORE-CUSTODY | Done: persisted Create/open/close/recovery and helper fence pass for GELI/VeraCrypt containers and guarded data partitions; admitted7c919a7 |
| xfs | XFS-ENCRYPTED-QUALIFICATION | Done: installed GELI/VeraCrypt file/device CLI/helper payload/privacy/namespace/failure controls plus both configured reboot source kinds pass |
| xfs | XFS-PACKAGE-FRONTENDS | Done: package661d30f5 install/remove/reinstall verifies all1220 entries; actual Slint/helper lifecycles and installed winit window pass |
| ufs1 | FREEBSD-CRYPTOMATOR-REAL | Done: refreshed resources and genuine shared pilot03, normal close/persistence/busy retry; UFS1 backing remains the separate product tag |
| ufs1 | UFS1-CRYPTOMATOR-PRODUCT | Done: GELI file and owned-device Cryptomator caller/privacy/namespace/inner+outer persistence; canonical package/helper/desktop and both configured reboot backing source kinds pass |
| ufs1 | FREEBSD-SHUTDOWN | Done: configured43 eligible native/directory mounts plus18 file-stack mounts pass ordinary reboot, five hashes/new caller writes and exact configuration restoration; receipts below |
| ufs2 | UFS2-CRYPTOMATOR | Done: GELI file and owned-device Cryptomator caller/privacy/namespace/inner+outer persistence; canonical package/helper/desktop and both configured reboot backing source kinds pass |
| ufs2 | UFS2-PRODUCT | Done: package661d30f5 install/remove/reinstall verifies all1220 entries; actual Slint/helper lifecycles and installed winit window pass |
| ufs2 | UFS2-SHUTDOWN | Done: configured43 eligible native/directory mounts plus18 file-stack mounts pass ordinary reboot, five hashes/new caller writes and exact configuration restoration; receipts below |
| hammer2 | HAMMER2-CRYPTOMATOR | Done: GELI file and owned-device Cryptomator caller/privacy/namespace/inner+outer persistence; canonical package/helper/desktop and both configured reboot backing source kinds pass |
| hammer2 | HAMMER2-CANDIDATE | Done: package661d30f5 install/remove/reinstall verifies all1220 entries; actual Slint/helper lifecycles and installed winit window pass |
| hammer2 | HAMMER2-SHUTDOWN | Done: configured43 eligible native/directory mounts plus18 file-stack mounts pass ordinary reboot, five hashes/new caller writes and exact configuration restoration; receipts below |
| ntfs | NTFS-CRYPTOMATOR | Done: GELI file and owned-device Cryptomator caller/privacy/namespace/inner+outer persistence; canonical package/helper/desktop and both configured reboot backing source kinds pass |
| ntfs | NTFS-DELIVERY | Done: package661d30f5 install/remove/reinstall verifies all1220 entries; actual Slint/helper lifecycles and installed winit window pass |
| ntfs | NTFS-SHUTDOWN | Done: configured43 eligible native/directory mounts plus18 file-stack mounts pass ordinary reboot, five hashes/new caller writes and exact configuration restoration; receipts below |
| exfat | EXFAT-CRYPTOMATOR | Done: GELI file and owned-device Cryptomator caller/privacy/namespace/inner+outer persistence; canonical package/helper/desktop and both configured reboot backing source kinds pass |
| exfat | EXFAT-SHUTDOWN | Done: configured43 eligible native/directory mounts plus18 file-stack mounts pass ordinary reboot, five hashes/new caller writes and exact configuration restoration; receipts below |
| exfat | EXFAT-CANDIDATE | Done: package661d30f5 install/remove/reinstall verifies all1220 entries; actual Slint/helper lifecycles and installed winit window pass |
| zfs | ZFS-CRYPTOMATOR | Done: GELI file and owned-device Cryptomator caller/privacy/namespace/inner+outer persistence; canonical package/helper/desktop and both configured reboot backing source kinds pass |
| zfs | ZFS-SHUTDOWN | Done: configured43 eligible native/directory mounts plus18 file-stack mounts pass ordinary reboot, five hashes/new caller writes and exact configuration restoration; receipts below |

## Work completed in this run

### Resource/fixture custody

First two runner snapshots exhausted the narrow root margin; guardian dispatch `20261128T072908Z-8c05e962` refused at 2,141,360,128 bytes, before tests. The two owned terminal source trees were copied and every hash/type/mode/UID/GID compared before relinking/reclaiming their original copies. The first copy attempt refused a GID mismatch before original mutation; the corrected copy preserves GIDs. No historical source/fixture was reclaimed.

Future runner jobs now use `/srv/lurker-fresh-20261127/host-finish-20261128-run-storage`, reached through the original `/tmp/lurker-matrix-1300/runs` path. All 47 pre-existing job directories remain under `/tmp/lurker-matrix-1300/runs-root-preserved-host-finish-20261128`, with per-job links from the new run storage. These early job paths resolved on the buildpool, which also relocated the runner's resolved lock. The later native-dataset correction below restores the original logical and resolved lock namespace. Exact receipts: `preflight/source-relocation.json` and `preflight/run-storage.json` under the evidence root. No resource floor was lowered.

`EXT4-SHUTDOWN`: `3d3b651cc29f25fb7e035c7664158a0a4a8cd6d5`, run `20261128T073344Z-6f5f3fff`, preserved the actual failed encrypted provider `/dev/vtbd3p1` (start2048/count786432, parent serial `lurker-fb-final-data`, 8GiB parent; libvirt UUID `04179a0f-f945-4351-bb07-c4235a9e60c7` and current vdd qcow verified). Copy is `/srv/lurker-fresh-20261127/host-finish-20261128-ext4-preserved/failed-geli-ext4-original.img`, 402,653,184 bytes, mode0400, SHA256 `5fd8501bddb4c4e52c0f9812326beba77c82e10663ce67012b67f05ab1c2b9a7`. Original-before, copy and original-after match. No attach, mount, fsck or repair ran. The original writable-reopen failure and three directory backings remain unresolved technical work.

### Genuine native Cryptomator pilot

The initial pilot source changes were test-only; later ordinary model/core/builder/stager admission is recorded below. The existing pinned Java/provider/runtime was reused without rebuilding it: image manifest `2bd353c5cdac7e83002e620bee9b0b78d48ce4f8216d508025591e11c9271f92` (291 entries,21 links); helper JAR `216831ca8a3b8abadf2d5118056768423e20779ea3e788c9c68e3698dde2d65f`; launcher `a13692eba8f3bf576e2fefe65bf6da7b7085d842fd4ebd6f5737fc9d1a664381`. Administrator-owned FUSE3 provider `/usr/local/lib/libfuse3.so.3.18.3` hashes to `2c308940715c493cf2c646f2f76534cf3144062030c9b6bf02d3cfb0876781dd`; automatic module/device/user-mount prerequisites pass.

- Attempt01, source `067a2c802446c4ced9f3e50f0c7d6450ab21c727`, run `20261128T072701Z-89ad43bb`: old pinned controller preparation fails because tempfile creates the mount parent as0755 under the host umask. No Java/mount. Fix `8ab0011f77faa76649f8223d325dffa1bc879498` requests0700 at directory creation.
- Attempt02, source `3d3b651cc29f25fb7e035c7664158a0a4a8cd6d5`, run `20261128T073417Z-35155b0a`: remote rebuild and 12 managed tests pass (3 ignored). Real init, first native mount, caller write/file+directory fsync/close and hash, live authenticated CLOSED, native worker0 and JVM wait0 pass. Second startup observation fails; JVM2130 and its actual native mount were retained without signal/unmount fallback. Controller source requested STATUS before observing whether its socket had been published, so a bind between those operations could convert pre-publication absence into failure. Exact timing of the old failure is not proven; it is retained as failed.
- Fix `bf8188e99a977918dbc47578d0564eb3dbdfce34` observes caller-owned private socket publication before the first RPC. No failed authenticated request is retried. It adds a narrowly scoped ignored recovery controller for exactly the retained attempt02 session; only live protocol CLOSE is allowed, with original process/source/boot/session and native mount identities checked.
- Attempt03, run `20261128T073628Z-4e39e25c`, source `bf8188e99a977918dbc47578d0564eb3dbdfce34`: remote Rust1.100.0, locked/offline core-test rebuild, debug0/incremental0, two Cargo workers, existing `/srv/lurker-fresh-20261127/cache/cargo/2cdf04fe079cd0fda5b5/target`. Test binary SHA256 `0e93299e119ef490c8eaf7f1a6c51f379900d8da53a32a6c23698bce43d887ef`. Managed unit subset12/0/4 ignored; operational recovery1/0; complete genuine pilot1/0. Root/tmp free2,176,258,048 bytes and free+inactive after288MiB heap allowance6,426,783,744 bytes at preflight. Same boot throughout.

Attempt03 actually mounts twice as UID/EUID1300 on native ZFS backing. The 59-byte nonce payload is written/read/synced with checked file and directory closes, then survives normal close/reopen. Mounts have distinct positive FSIDs, nonce sources and caller owner with writable flags. First close and second close after busy retry each return live bound CLOSED, restore the held underlay and independently emit strict closed stdout; both owned JVM waits are0. A held-cwd consumer produces native EBUSY16, same live mounted JVM and successful retained payload read. FIFO RELEASE and consumer wait0 precede a fresh successful close. Worker index independently correlates request/reply nonces, PID/birth, UID, FSID/source/target: worker2204 normal0, worker2220 EBUSY16, worker2222 normal0. The earlier retained mount closes via worker2196 and authenticated recovery, reported separately because the original controller's owned JVM wait is unavailable. The helper/provider source closes loop/adapter/CryptoFS before CLOSED; natural JVM waits and worker receipts corroborate completion, with no force/signal path used.

Private remote roots: `/srv/lurker-fresh-20261127/host-finish-20261128-real-pilot-{01,02,03}`. Provider receipts remain under `/srv/lurker-fresh-20261127/cryptomator-real-runtime-review-1/java-tmp/`. Canonical safe receipt archive: `validation/pilot-guardian-preservation-receipts.tar`, SHA256 `5d2dffaf29f58c8febaa883a13d94be066a93d2e86cc2f8035a5ac44d9a1a74f`; 103 regular files with per-file hashes in `validation/receipt-index.json`. Passwords/session tokens and special files are excluded. `validation/worker-receipt-index.json` contains sanitized decoded worker identities/results and raw receipt hashes. An initial index parser expected one extra field; it stopped without changing receipts; corrected parser matches the actual protocol's10 request/14 reply fields.

Limits: pilot uses a small payload and the base ZFS backing. It does not qualify full PDF/namespace/privacy/metadata, individual encrypted backing rows, physical devices, installed package, CLI/helper/desktop, shutdown or ordinary product admission. Formatting-only follow-up `00b38b6a3a028f3c24129e6262ec172b01c86a15` does not change the tested behavior.

### Guardian phase-A composition

Authorized WIP adoption compared canonical SHA256 values with retained `build/guardian-service-phase-a-1/source-inputs-2.json` before copying/reviewing exactly service/platform/control. Original hashes: service `4ec63e39d426abe0dedc786fe77813ab6de7687f22b49e1b95b1095d5f352509`, platform `1f04054a3a0fe16720a61f1e92ac620137b34f9b76883aa12a24cdac78335398`, service control `3844db69d8e0e36d673c4de71caed5c02c08c76587a8423c837e523a7e5464f3`. Adoption receipt is `preflight/guardian-adoption.json`. Shared `native/lkl/*` stays unchanged (v2 contract).

Commit `749267497fe2d79ce91a25a61e354fc0c2db9911` composes the service. Actual native run `20261128T073118Z-4561fa2b` at `b02e3f5d8af99eb2943db479e2df4ccd4360184b` compiles with C11/O2/Wall/Wextra/Werror/libmd. Service:11 cases,2064 checks pass. Regressions: identity29, IPC663/10 cases, status570, public646/6 cases, endpoint75 pass. Spawn initially fails linking pthread_create; no spawn regression executes in that attempt. Recipe fix `339b723f87342e2ad7b337e27b62d71f4741304f` adds `-pthread`; targeted native run `20261128T073158Z-89f54cee` passes spawn41. No header/source change invalidates the other passing receipts. Remote results: `/srv/lurker-fresh-20261127/guardian-phase-a-43xtobhe` and `guardian-phase-a-ukcs2lyz`.

These are regular-file/dummy-worker controls, with explicit test-owner finalization after owned waits. No real guardian/LKL/FUSE/GEOM/crypto route, standalone ACK, privileged transition, core session, package or frontend admission is proved. `BTRFS-SERVICE-COMPOSITION` is complete; broader `XFS-GUARDIAN` remains incomplete.

### Native terminal retirement contract

`0d9c661b9f7c840aaaac2227d435e9a54e1b409f` adds opt-in FreeBSD terminal retirement while preserving default
phase-A RETIRED replay and unchanged common native/lkl v2. The caller must
already have obtained live RELEASED_CLEAN and confirmed outer detach before
RETIRE. The service checks final persistence, held executable/status/progress
closes, exact socket unlink, directory sync and listener/directory closes.
Close errors remain sticky and uncertain closes are not retried.

FreeBSD kqueue EVFILT_PROC/NOTE_EXIT is registered while the exact authenticated
guardian PID/birth/boot is live, before RETIRE is sent. The client requires the
matching terminal RETIRED reply, acknowledges it with the identical authenticated
RETIRE frame on that connection, then requires the native event's actual
wait-format exit0. The server waits for that ACK so native per-write/live-peer
authentication completes while the service is alive. The final ACK send uses
the registered exit event for its subsequent lifetime proof. A vanished process,
socket EOF, released flock or final file cannot substitute. This is ordinary
native userspace lifecycle work; no deep-memory/kernel-debug stage is involved.

Native run `20261128T085044Z-4cd6c393` compiles with C11/O2/Wall/Wextra/Werror,
pthread/libmd and passes all affected platform regressions: identity29, spawn41,
IPC663/10 cases, status570, public646/6 cases, endpoint75, service2065/11 cases.
Its initial terminal control passes7 cases/1889 parent checks: parent and sibling
clients, stale birth, actual-close-then-EIO, exit1, missing ACK and delayed exit.
All actual dummy-worker/guardian waits and credential-bearing IPC are native;
the filesystem outcomes and regular sources are explicitly fake.

`7e2e52515541bfdb6ee4370a02a2c4355d015a63` adds signalled exit and wrong-ACK controls and leaves terminal reply
output unchanged unless the entire exchange, queue close and native exit proof
succeed. Focused native run `20261128T085225Z-80d95294` passes all9 terminal
cases/2399 parent checks. The signalled guardian exits by actual SIGTERM15 after
its terminal exchange; the client rejects that event. A mismatched ACK yields
nonzero service exit. The delayed-exit client times out and refuses success even
though the explicitly controlled dummy service later exits0. Both parent and
sibling successful clients observe actual exit0. No service/worker remains.
The isolated terminal-function change does not alter earlier primitive behavior.

Safe archive `validation/guardian-terminal-receipts.tar`:77 regular receipt/log
files, SHA256 `64f54519f14ba9632a58d1414b5674b29b388e05a883aaadf3949334c506c678`;
per-file hashes are in `validation/guardian-terminal-index.json`, with both
run/source identities under `validation/runs/`. Binary status/context frames
are excluded. Native fixtures remain private beneath
`/tmp/lfg-a-{cv78wja1,shtyt3o2}`; outputs are
`/srv/lurker-fresh-20261127/guardian-phase-a-{w58r_p3c,keuaxkky}`.

This closes the terminal component gate only. Trusted standalone bootstrap,
real LKL worker/native READY and complete global mount-absence callbacks,
character-provider geometry/flush/custody, root-to-caller transition,
persisted core/recovery, affected package and frontends remain incomplete.
Product Btrfs/XFS guards stay enabled. The frozen Cryptomator product/native
image are unchanged by these external-driver component changes.

### Actual regular-file guardian and real LKL worker

`d9d6ffa416fb1f86f7620eb129826ad9d678e535` composes the standalone login-user
guardian, native mount callbacks and real-worker binding/progress. It retains
the exact inherited source4 without reopening it and keeps status guardian-only.
Self executable hash, native parent/worker birth/boot, source identity and private
SCM_CREDS2 channel authenticate BIND before LKL/FUSE startup. Native INIT reply
and actual mount-helper wait0 precede READY. Both worker and guardian independently
capture the exact native FSID/source/target/type/owner/read-write flags.

The native callback rejects incomplete cached tables by comparing the copied
row count with raw counts before/after, plus truncation/duplicate checks. It
checks global source/FSID/target absence and the held original underlay, separately
from actual owned worker wait and source flush/close. Existing credential reset,
filesystem sync/read-only fence/inner unmount, host flush, checked existing halt,
source close and error/signal outcomes supply all ten common completion bits.
Common v2 and the pinned embedded kernel remain unchanged. Root/provider/product
admission is deliberately disabled at this regular-file stage.

Native run `20261128T091039Z-7d38a734` passes strict C11/O2/Wall/Wextra/Werror
adapter controls57: real native self-image hash/held underlay/cached mount query,
plus injected userspace incomplete/error/duplicate-query results. Builder policy
tests14 run,11 pass/3 skipped; runtime mount authority is not attributed to those
unit controls. The generic diff whitespace checker flags context prefixes in
the initial unified patch; `228d1d5019fc4dc02efdbda8357625352256de2a` rewrites
context as equivalent explicit minus/plus lines, keeps the resulting C identical,
updates its digest and passes diff-check before the build.

Build run `20261128T091244Z-3585908b`, source228d1d5, passes policy tests and the
one-worker native userspace build. Image
`/srv/lurker-fresh-20261127/host-finish-20261128-guardian-image-01` has ELF SHA256
`26eb18b27d60487492941d9c527fb49111fe51c3f7d8fed251ccdc88ceeed4a8` and
manifest SHA256 `48457a39bf95ddbc1d7864a954ff5192b1b8db6aaa12eb3c4601d7edfa1705ff`.
The manifest binds all seven guardian headers and the userspace-only patch.
The reused audited Ports kernel object is SHA256
`98681326ca8288d4102d41234564a77efcbf4f7f9d95829f65611660683a75cb`,
configuration `2251866a011d7ad4ed9924e2fba26d0bc8f090766e24e14742faccff555fea0f`,
cache manifest `58bf12a322681810c4843f79b64c0cf5b4ad6f47d53e053eedd0df86d8ee9fdf`.
Only permitted host/client paths and seven named userspace headers differ from
that cache; no kernel source, shutdown hook, ABI slot or generated kernel header
changes. Administrator FUSE2 remains external; provider SHA256
`982c9bbb908166ab4d16acce148e65c549648e72f21586e8c9fc1d0345bec6ad`.

Real pilot run `20261128T091903Z-61b2e211`, source
`086d974a2be2b4af19b3fb6b9cf6282302883d69`, passes XFS and Btrfs on new copies
of the already formatted final12 regular-file controls. Both original seed hashes
are verified unchanged before/after. Their original native control had initialized
the filesystem root UID1300/mode0755; this new pilot changes no mounted-root
permissions. It proves the existing-filesystem regular route, not new Create or
encrypted/provider product ownership initialization.

Each filesystem passes three genuine mount/normal-drain/reopen phases with the
pinned PDFs/page/append/second-file hashes. Both11-action namespace probes pass
and deletion stays absent after normal reopen. A real held-cwd consumer causes
native umount refusal; live guardian CLOSE reports RUNNING without wait/clean
flags, the same native FSID and retained payload remain, and source custody is
held. After the controller's actual consumer wait0, normal unmount succeeds.
Each of six phases obtains live RELEASED_CLEAN with all127 flags, all1023 checks,
and the guardian's actual owned worker exit0, followed by terminal ACK/native
exit0 and the controller's own guardian wait0. No file, released lock or missing
process substitutes for those live results. The regular sources have no outer
encryption/provider to detach, recorded explicitly before RETIRE.

All workers/guardians and mounts are gone after this pilot. XFS guardians/workers:
7365/7366,7411/7412,7422/7423; Btrfs:7461/7462,7507/7508,7518/7519.
Actual native FD tables and fresh FSIDs are retained. No MD/native session exists.
Safe archive `validation/guardian-native-real-pilot-receipts.tar`:115 regular
files, SHA256 `686c451175d58fcfa314c14f9683199ce6d7ceaf987bee7093f254fbcd172456`;
per-file hashes are in `validation/guardian-native-real-pilot-index.json`, with
all three run/source manifests under `validation/runs/`. Raw binary status frames
are excluded. Private fixtures remain beneath
`/srv/lurker-fresh-20261127/host-finish-20261128-guardian-real-pilot-01`.

Next gates: root-controlled executable installation, trusted native character
provider geometry/flush/custody, full root-to-caller credential transition,
encrypted container/device/core/recovery and final package/frontend/shutdown.
Existing product Btrfs/XFS guards remain enabled; no product qualification is
claimed from this regular-file component pilot.

### Actual root guardian and encrypted native character providers

Commit `31c821251115a4198968288ee8263e563b7d4d87` separates root guardian/public RPC custody from the payload
UID in unchanged common v2. The same native worker PID seals inherited3/4,
verifies its administrator-controlled ELF, resolves native account groups,
closes account-service descriptors, then drops all real/effective/saved UID/GID
values before BIND/LKL/FUSE. The guardian measures that native transition before
binding. Its held GEOM descriptor supplies native capacity, sector geometry,
flush and checked close; regular-file locks and sizes are not substituted.
The prototype accepts only root-owned non-group/other-writable `/dev/mdN.eli`,
512-byte logical sectors, unknown physical-sector size0, and an unjailed host.

Native controls `20261128T093717Z-1493160e` pass all nine compiled groups:
phase-A11 cases/2062 checks, terminal9 cases/2456 checks, native adapter66 checks,
and identity/spawn/IPC/status/public/endpoint controls. Dummy/fault controls retain
their limited scope. Build `20261128T093754Z-efb60073`, source
`ce3669b1ab94910157cade15d1ee6a8b6f4c2bda`, passes builder policy14 tests
(11 pass/3 skip) and the one-worker userspace build. Audited kernel object/config
and external FUSE2 hashes remain exactly those recorded above. New image02 ELF
SHA256 `ce5cc8a8763f56d9e7ffda8f3860e4586a201661a831be556a32d0d130c260c8`,
manifest `3287827a150358389fabab5867f0d9501e49423cb50e96f82513205f1695ea60`,
marker `freebsd-lkl-guardian-2`. Its verified native ELF was installed mode0555 in
root-controlled `/usr/local/libexec/lurker-host-finish-20261128-guardian02/bin/`
before any sudo execution; historical final12 and image01 remain unchanged.

First pilot `20261128T094739Z-f7b2a723` reaches genuine encrypted XFS RUNNING
and proves all six native worker IDs1300. A harness assertion incorrectly
rejected the intentionally inherited stdout/stderr worker.log descriptors.
No payload or force/cleanup was attempted. Source
`44f9dd3bac5e24d23699582a2820ed4d9aa8a473` corrects that assertion to reject status/socket custody instead.
Run `20261128T094859Z-bedbc704` first revalidates the exact retained FSID,
guardian8253/worker8257 and live binding, then normally unmounts, obtains live
RELEASED_CLEAN/all127 flags/all1023 checks/worker-owned wait0, detaches GELI/MD,
and completes native terminal ACK/guardian exit0. Original failed receipt stays
unchanged; a separate recovery receipt makes no newly owned sudo-wrapper wait
claim after the original Python parent exited.

The same run then passes the full new XFS512MiB and Btrfs2GiB encrypted pilots.
Native GELI uses the existing fixed AES-XTS256/PBKDF2-600000/512 profile on new
owned file providers; prepared final12 filesystem seeds are copied into those
providers and verified unchanged before/after. This is an existing-filesystem
component control, not new product Create. Mounted-root permissions never change.
All six write/append/verify phases prove native mount owner1300, exact native
FSID/source/read-write mode, actual worker source4 and absence of status custody,
and native real/effective/saved UIDs/GIDs1300. Root remains guardian/public peer0;
the payload UID stays1300. Native nonforced GELI detach refuses while live,
retaining the same provider, mount and correlated RUNNING reply in all six phases.

Both11-action namespace probes and all pinned PDF/page/append/second-file hashes
pass with caller credentials. Held-cwd consumers cause ordinary umount refusal,
live CLOSE remains RUNNING without release flags, payload remains readable, and
retry succeeds only after the owned consumer exits. All six normal closes require
live RELEASED_CLEAN, all127 flags/all1023 checks and actual owned worker exit0.
Only then do ordinary GELI and MD detaches succeed, followed by native terminal
ACK/exact-live-guardian kqueue NOTE_EXIT exit0 and owned sudo-wrapper wait0.
Python's wait is explicitly attributed to sudo, not the root guardian child.
XFS guardian/worker pairs:8485/8489,8691/8697,8863/8867;
Btrfs:9111/9115,9313/9317,9487/9491. No mount, MD or worker remains.

Safe receipt archive `validation/guardian-provider-pilot-receipts.tar`:287 files,
SHA256 `dad5bf3e87aa206d568429940f11b9d6934f85074daa80e1508bff9760ecc27a`;
run/source archive `validation/guardian-provider-runs.tar`:30 files, SHA256
`8cd5f51c07e83d79053004ce0e7ebafcdbd086601a7bce1d11e7c6a168ef74d2`.
Corresponding per-file indexes and `guardian-provider-summary.json` are retained.
Archives exclude passwords, raw nonce-bearing status frames and filesystem images.
Private fixtures/status directories remain on the guest. Final free space:
root2,644,960KiB, buildpool36,546,940KiB. Product Btrfs/XFS guards stay enabled;
independent persisted session binding, core/Registry/recovery, new ownership,
VeraCrypt/physical-device and final package/frontend/shutdown gates remain.

### Independently saved native RPC binding and core bootstrap preparation

Native commit `7ba0b04e377d6847b7e795b569562625f889eef4` adds
`--rpc-root-bound-v2`: one independently saved512-byte RUNNING frame plus EOF on
stdin, with a5-second deadline. The full session/source/status/component/process/
boot binding and all four native identity words must match current status before
any request reaches the guardian. Partial, oversized, malformed, completed or
foreign contexts refuse without output. Live peer/request authentication and
terminal ACK/native exit0 remain mandatory. Common v2 and kernel inputs do not
change. Native adapter controls140 and builder tests14 (11 pass/3 skip) pass in
`20261128T095435Z-10651fa4`. Build `20261128T095458Z-bef41085` produces native
marker3/image03, ELF SHA256
`096ecce6e190a5bb2c1f7dd6ddbbf2ef25f16a480efc85624634338af4bc973c`,
manifest `9f8b5d8280063d07aa2c8d447ffee2170e2ff4562e2634c9e5c82c404ce7881e`.

Pilot `20261128T095707Z-a412380e`, source
`b400ad44cf93e88818ffcccd3110651357c7c103`, installs image03 in a new protected
administrator prefix and reopens the prior encrypted XFS/Btrfs controls. Each of
19 malformed/stale contexts refuses both CLOSE and RETIRE, without changing the
actual native FSID or correlated live RUNNING state:76 refusals across both
filesystems. All five caller payload hashes pass. Valid independently supplied
bindings then obtain live all127 flags/all1023 checks/worker exit0, ordinary outer
detach, terminal ACK/native guardian exit0 and owned sudo-wrapper wait0. Guardian/
worker pairs10147/10153 and10440/10444 are closed. Root native `stat` succeeds;
this is metadata access only, and does not establish directory-open permission.
Archive `validation/guardian-bound-rpc-receipts.tar`:316 files, SHA256
`09e901809b658f1f0ad504beaabbaa0573f446d76c7fc61a0cb515bbe3100174`.

Core preparation `a9866f9619b17a48ecc86f71c52c65f2378c2743` journals a private
lease, actual launched guardian birth/boot, independently captured native provider
geometry, target underlay and component hash, then the checked RUNNING context.
Root Registry data retains the nonce; public API/output does not expose it.
The native client verifies the saved binding for every operation. Existing
sessions deserialize without the optional new field. Guardian-owned sessions
cannot fall through legacy mapping-only cleanup while actual core close/recovery
hooks remain pending. Remote workspace check/test
`20261128T100400Z-d76b43d0`:178 pass/0 fail/17 ignored, including the actual native
process ABI and schema/retention tests. Public Btrfs/XFS guards remain unchanged.

Privileged core pilot `20261128T101205Z-b1ce888f` installs a verified test ELF
before execution and stops before MD/session acquisition because Rust tempfile's
unmounted target is0755. `44af6ace3bc2d3c4abf180a543fb5492e43135eb` explicitly
protects fresh, unmounted directories0700; it changes no mounted filesystem root.
Run `20261128T101330Z-25572494` then natively creates fresh GELI512/XFS, passes
actual core bootstrap/READY and journal publication, but root directory open
returns EPERM before ownership assignment or payload. The failed new filesystem
remains UID0/mode0755: no harness ownership repair manufactures a product pass.
The caller worker mounted with strict native FUSE policy. The previous successful
root-stat observation cannot stand in for this failed root-open operation.

Recovery `20261128T102058Z-7c4f5232`, source
`f6e8d8bf81c189c27d7dc72e0dda6783e9f23d5b`, installs a new root-controlled test
ELF (SHA256 `63d08e4a5491631a9c369d5f246a8deb572937e772e74d48160cbb5b2e84d8b4`),
loads the exact root journal and its saved RUNNING context, verifies source/mount
and live guardian11174/worker11175, normally unmounts, obtains all release proofs,
detaches GELI/MD, and completes terminal native exit0 before removing only that
session record. The new parent makes no owned-wait claim for the old guardian.
Original failure reports/files remain unchanged. No MD, mount, worker, guardian
or native JSON session remains. Root free2,622,836,736 bytes; buildpool36,826,705,920.
Archive `validation/core-guardian-bootstrap-receipts.tar`:75 files, SHA256
`80bff08091794c427c273a5b1b2065fab1f3e6e7b83a940ea684061b023fd557`.

Next native fix is the documented root mount-helper operation while the real
filesystem worker remains unprivileged. FreeBSD's installed mount_fusefs(8)
requires root for allow_other; upstream FUSE2 implements allow_root by combining
the native allow_other permission with its owner/root userspace filter. Relevant
primary source:
https://raw.githubusercontent.com/freebsd/freebsd-src/releng/15.1/sys/fs/fuse/fuse_vfsops.c
and https://raw.githubusercontent.com/libfuse/libfuse/fuse-2.9.9/lib/mount_bsd.c.
No kernel change, permission-mask fiction or ownership change on an existing
filesystem is authorized by this finding. New-format caller ownership, actual
core close/recovery hooks and public admission/fencing still require proof.

### Root native mount helper and fresh-filesystem core pilot

Native commits `34ed7ed3c50c6011ccc6aae8eb7a663c67ec8575`,
`6ed95d509955156140b8ceecd49d19d0ce262e4e`,
`9947ac9efb7c6241bd97a946f4a0d1d8bdf1ad84` and
`2386b422b6ec16a6582d5d25a9a1b0ae832ddedd` implement the root mount bootstrap.
Root opens only a native RW FUSE connection as optional FUSE5 alongside private3/
source4. The worker seals it, drops all host IDs before BIND/LKL, then requests
the fixed mount operation after constructors/LKL startup. Existing common-v2
HELLO(request)/REPLY(STARTING) travel only on the authenticated private channel;
full binding/nonce/sequence checks fence the acknowledgement. No worker wait
flags stand in for the native helper. Root owns `/sbin/mount_fusefs -S`, verifies
its actual wait0 and native mount before acknowledging; both watchers then
independently require owner0/nosuid and exact native FSID/source. The original
payload/underlay UID stays1300. The worker's libfuse allow_root filter and root's
native allow_other operation use the documented upstream mechanism. Checked
FUSE-custody close precedes crypto-source close; uncertainty stays sticky.

Privileged pathname mounting requires root-controlled nonwritable ancestors and
an empty caller-owned0700 leaf, preventing caller replacement of the mount path.
A direct caller-owned leaf in writable `/tmp` is refused for this role. The core
pilot provisions a root0711 parent under `/var/run` with caller0700 leaves. Old
regular/root-v2 prototype defaults remain unchanged. No common native/lkl or
kernel source/ABI/hook changes occur. Native controls
`20261128T102907Z-c72b9ee0`, `20261128T103355Z-afd4e08c`,
`20261128T103728Z-b598e28b` and `20261128T104421Z-4a61ec69` pass the affected
native descriptor, bootstrap, source/status/IPC/service/terminal/default-role
regressions and builder policy checks.

One-worker userspace build `20261128T104650Z-0757e1fc` freezes marker4/image04
from2386b42, reusing the same audited kernel98681326/config2251866 bytes.
ELF SHA256 `faf953f516d30643ce21e4351413056781d22314419c56257f22e2a8d41ab45c`;
manifest `bd825b9974d8c8be7ff3f3601831b4ba2f1ce89ab1ec5aed5045fae6a7d07f7d`.
With no active session/MD/worker, the controller preserves protected image03,
stages/verifies image04 in administrator ancestry and atomically publishes it at
`/usr/local/sbin/lklfuse-host-guardian`. No user-owned executable is elevated.

Core pilot `20261128T105208Z-731f3b13`, source
`4af8a0d4b51160d57db063cb20f8c65e0650fde5`, installs a verified root test ELF
(SHA256 `5e8ba2959c333e703a198349319cbf8c6a1c0871de83892800f1d632f9a1f456`)
and passes its actual native test1/0 in93.53s. It freshly formats approved native
GELI512/XFS512MiB and GELI512/Btrfs2GiB; root directory open now succeeds. Only
the first new-format phase calls the normal `new_filesystem::assign_root` API:
UID0 becomes1300/GID1300/mode0700. Append/verify reopen starts UID1300 and makes
no mounted-root permission changes. The actual root Registry lease is discarded
from memory and reloaded for every phase, and all caller PDF/page/append/second
hashes pass through actual UID/EUID1300 payload processes.

All six closes obtain live bound all127 flags/all1023 checks/owned worker exit0,
then nonforced GELI/MD detach, authenticated terminal native guardian exit0 and
the test's independently owned guardian wait0. Native helper PIDs with owned
wait0:12210,12250,12285,12357,12392,12432. Guardian PIDs:
12208,12243,12283,12340,12390,12425. No MD, native JSON session or live mount/
guardian/worker remains. Source fixture
`/srv/lurker-fresh-20261127/core-guardian-new-fs-UytPAy` and closed root-private
metadata/logs remain for evidence. Root free2,613,248,000 bytes; buildpool
36,242,810,368. Archive `validation/native-root-helper-core-receipts.tar`:87
files, SHA256 `8e38d8e1863e59ffafa38ba44e17f8c7cae2d52e80bfc9a3c103574743cf7026`;
raw status nonces/keyfiles/images are excluded and per-file hashes are indexed.

This passes native new-format ownership and saved-lease/core RPC primitives.
Actual public Session cleanup/recovery hooks, create-init target publication,
helper fencing/admission, new-role namespace/foreign/busy and final encrypted
GELI/VeraCrypt/device/package/CLI/helper/desktop/shutdown qualification remain.
Public Btrfs/XFS guards remain enabled.

### Product helper capability fence

Commit `4adf933995aa1185f8a8e017b9ac37c92ed729a0` adds additive `cryptomator_managed_close_protocol: 1` to the FreeBSD helper and requires the strict numeric capability before desktop explicit Cryptomator or Auto requests. Auto is fenced before format/session detection. Missing, boolean, string, float,0 and unsupported2 values refuse before sending the request/password; exact1 succeeds. Other OSes do not request this new contract, and the independent macOS fence remains unchanged. At that commit, core/model/backend admission was still disabled; the subsequent admission and actual CLI validation are recorded below.

Native run `20261128T074352Z-549d563b` passes `cargo check --workspace --locked --offline` and `cargo test --workspace --locked --offline`:175 passed,0 failed,17 ignored. Actual new core Auto-policy and desktop secret-input tests pass; the pre-existing macOS fence test also passes. Same Rust1.100.0/native cache, debug0/incremental0, two workers. During desktop linking rustc RSS was about2.03GiB; free+inactive remained about5GiB, root/tmp about2.03GiB, pool about39.6GiB free. No local build/test ran. Raw logs, exact manifest/result/source hashes: `validation/workspace-managed-capability/` under the canonical evidence root. This is build/unit coverage, not installed encryption qualification.

The pinned image's `source/pilot-shared-managed-inputs` Main.java/ManagedClose.java/module-info.java hashes match current tracked source exactly (`dd41522a...`, `4937962a...`, `ea8a151b...`). Next packaging work can reuse the actual tested image after complete derivation/source verification; do not rebuild seven runtimes or consume the obsolete helper sources also retained in the image's historical provenance.

### Ordinary native image, core admission and CLI validation

- `0471fef109cb898d71f2ac0c7373e65861f1affb` adds the relocatable native launcher/standard manifest, complete source/input and internal-link inventory, strict reviewed jar derivations, and actual administrator-owned FUSE3 ABI verification for Unix staging. The shared builder dispatches to native FreeBSD/amd64 ABI/provider generation. No FUSE library or driver is bundled.
- Maintenance run `20261128T075220Z-2e780ed0` stopped before any engineering test/build because refreshed repositories offered `mail/lurker-2.3_4` (“Mailing list archiver”) as an upgrade for the unrelated installed local `security/lurker-0.1.0` (“Encrypted storage manager”). No upgrade ran. The initial script's result file still says running because its assertion preceded a terminal-status update; the remote runner and original process state prove it terminal.
- `5459dc4522c23442ae1864e861487eed57c8c015` verifies both origins, temporarily locks only the installed local test package, repeats the fresh native dry-run, and restores the original unlocked state. Run `20261128T075331Z-5d8d4fce` finds no other pending dependency/OS updates. Kernel/module/driver cohorts and installed product bytes are preserved.
- The same run passes59 staging policy tests,15 native builder tests,16 Java helper tests (zero failures/errors/skips) and all18 native ABI/helper/module/JRE/provider/launcher stages. These build gates do not mount storage. Native image: `/srv/lurker-fresh-20261127/host-finish-20261128-cryptomator-image-01`,283 entries, manifest SHA256 `4a7576746b484a1da7bf42b4c95cccf3ba5847718c5ce4c2ddddedf42033c8a5`; native platform JAR `7108f9d84be58ce23fbd1faca89316992e745732b7cd305056d598edbb531247`. This is the one image to reuse across the next compatible backing batch. Logs/controls remain in its sibling `host-finish-20261128-cryptomator-image-01-freebsd-build`.
- `be2d05e097be7a6be6a9e53a2f761e94e5b52232` enables FreeBSD Cryptomator in the core/model and uses private endpoint publication scheduling before any managed RPC. Held-directory/socket/process/peer/nonce authentication remains mandatory. A focused native socket test covers bind-before-chmod, absent endpoint and wrong node type. No cipher, KDF, format or workflow crypto profile changes.
- Harness `a3ad8321e20c3ac4ee9c2daa1f2de1158a44a24b` first validates the actual native image against the exact source, then checks/tests/builds the workspace and runs the reviewed CLI payload harness. Run `20261128T075812Z-6d4d5f5f` passes real-image verification and workspace check, then fails a stale desktop test count (five formats expected, six now available). No encrypted fixture started in that failed run. `361d3c411d6f105dd39580821f8c7b9a7273cf65` updates that expectation.
- Run `20261128T075953Z-0687de85`, source `361d3c411d6f105dd39580821f8c7b9a7273cf65`, passes actual-image verification, `cargo check --workspace --locked --offline`, `cargo test --workspace --locked --offline` (176 passed,0 failed,17 ignored), CLI/helper build, and the actual development CLI/core lifecycle. It creates a real vault, performs three Auto opens and three normal closes, writes/syncs the pinned Bitcoin/Ethereum/Transformer PDFs and page, reopens/verifies, appends and creates second.txt, then reopens and verifies all five final hashes. Seven CLI commands return0; no mount remains. UID/EUID1300; base native ZFS backing only. This does not qualify encrypted backing rows, privacy/namespace, canonical installed package, helper callbacks or shutdown.
- Actual native close-worker request/reply identities are retained independently: workers3418,3433,3453 have distinct positive FSIDs, caller UID1300, nonce sources and the exact tested mount target; each identity check and normal unmount returns0. The core's live authenticated managed close and supervisor's natural-exit/closed-ACK checks govern success; receipt bytes alone are not release authority.
- Frozen CLI/helper copies are in `/srv/lurker-fresh-20261127/host-finish-20261128-cryptomator-product-01/binaries/`, with build provenance for source361d3c4. CLI SHA256 `b7cf5a21dbe9095a03555712ecc879fb2a5ff8ca91f3ebb1af7bd797a0916c29`; helper `2a4346b7ab289eb758a85ec0859d21be6d56776b0614a82cea3f770e0ec70525`. Both copied bytes match original built bytes before/after copying; no later Cargo job intervened. These are development-profile artifacts; the subsequent root-controlled-prefix installation is recorded below and canonical package qualification remains separate.
- `d650b8405bb0218e30a211f571aef4d671a27b80` completes native automatic build dispatch/cache inputs and explicit host FUSE3 dependency recording. Java FFM loads FUSE dynamically, so the native package must declare the owning FUSE3 package rather than relying on ELF NEEDED. Run `20261128T080528Z-f80e76cc` passes96 affected pure policy tests: orchestration20, native BSD package7, stager59, shared Cryptomator builder10. Core/Rust and the tested image are unchanged by this packaging-only commit.

Safe private receipt archive under the canonical evidence root:
`validation/native-cryptomator-product-receipts.tar`,59 files, SHA256
`4d4089446f38c5f78474f8edae13702a3f1a675e50285692cf900fe57a74f024`.
Per-file hashes are in `validation/native-cryptomator-product-index.json`.
It includes original failed maintenance output, restored package locks, native image
manifest/build logs, both final binary identities, CLI payload receipts/logs and
the sanitized native worker identity index. Password files are excluded. Full
run/source manifests and results are in `validation/runs/RUN_ID/`.

### Encrypted Cryptomator backing qualification

`91956db395b394c842980cd34a288f6d96fe4fe2` adds a bounded FreeBSD
getfsstat/MNT_NOWAIT snapshot and held-FD fstatfs identity adapter to the existing
payload/namespace probes. It records native FSID, source, target, type, owner and
flags; exact mounts and component-bounded backing ancestors are distinguished.
Positive snapshots never authorize release from absence. Native run
`20261128T081655Z-6292854a` passes three real held-descriptor cases and20 Python
regressions (snapshot4, namespace4, payload12). Linux defaults are unchanged.

`2601b877c0196eebacf636eba6e30efb9060167c` adds the fresh container controller,
private recoverable credentials, foreign-user controls and outer-container
reopen. Only native tools and binaries beneath the verified administrator prefix
are elevated; the directory engine remains UID/EUID1300. The installed prefix is
`/usr/local/libexec/lurker-host-finish-20261128-361d3c4/bin/`: both frozen hashes
above match before/after install and after qualification; every prefix ancestor
is root-owned, nonsymlink and nonwritable by group/other. Primary installed d601
package files are untouched. The helper is installed and hashed, but its actual
frontend callbacks have not yet been qualified.

- `20261128T082012Z-b4c9e691`: prefix install succeeds; the controller passes a
  relative sudo executable to the PTY helper's execv and exits127 before creating
  any storage. `014338284c53510893ce24ba40d23e25c25dbb91` uses the absolute path.
- `20261128T082049Z-95121d35`: actual GELI/ext4 create/open and caller-owned0700
  root pass. The harness incorrectly expects dumpe2fs feature `extents`; its real
  token is `extent`. No inner vault starts. Fixture02 is retained mounted.
  `33a163ecee0b06e53fe959e9f3ca6cc4d2e90956` corrects that token and ignores the
  persistent native registry lock file when counting live session JSONs.
- `20261128T082241Z-4c2a76b1`, source33a163e: first verifies the exact retained
  fixture02 native identity and closes it through the installed CLI without
  force. This is recorded as ordinary recovery of a harness assertion, not a
  qualification pass. It then qualifies a new512MiB GELI/ext4 fixture03.
  Native GELI/MD identities, file superblock identification and dumpe2fs features
  establish the encrypted ext4 backing behind the native ext2fs mount. The
  product initializes its root UID/GID1300 mode0700; no harness chmod touches the
  mounted root.

Fixture03 passes the three pinned PDFs/page/append/second-file phases, three
normal inner close/reopen cycles and11 namespace operations with protected
hashes/metadata unchanged. The deleted namespace remains absent after normal
reopen. Actual unrelated UID/EUID/GID65534, groups[65534], receives EPERM for
listing root, reading owner payload and creating a directory. The plaintext
mount is directly beneath root-owned1777 `/tmp`; private external ancestors
cannot manufacture the denial. This proves the native FUSE owner gate, not
selective per-file ACL semantics.

After the inner closes normally, the outer container closes/reopens normally;
all ciphertext hashes match. A fourth inner open then verifies all five final
payload hashes and deleted-namespace absence. Both layers close normally. Final
MD inventory and native session JSON inventory are empty; no Java process
remains. Frozen source361d3c4 binaries and native image01/manifest4a757674 are
unchanged throughout. Original failed shutdown ext4 ciphertext remains untouched;
this fresh fixture does not resolve that separate failure.

Safe archive `validation/cryptomator-ext4-backing-receipts.tar` contains66 regular
receipt/log files, SHA256
`1dbe9042a08b64f5d9a6d81bca85a64f47d813b7c8942c339c31fa83aa943909`;
per-file identities are in `validation/cryptomator-ext4-backing-index.json`.
Both passwords remain private0600 files on the guest and are excluded. All four
run/source manifests and terminal results are retained under `validation/runs/`.
Run `20261128T082419Z-6ca668fb`, source
`3c1db8350e04fbcc2f1761608225d2dff2049618`, passes all six remaining encrypted
backing rows sequentially with the same frozen product/image. Each passes the
same three payload phases,11 namespace operations, actual foreign-user denial,
three inner normal closes, outer normal close/reopen, unchanged ciphertext,
fourth inner open/all five final hashes/deletion absence, then both normal closes.
UFS1/UFS2 are independently distinguished by native dumpfs and file output;
HAMMER2 has its native type and superblock; NTFS has a native NTFS header behind
the generic FUSE label; ZFS has the native pool and exact single GELI provider.

The exFAT file classifier returns only DOS/MBR and its native mount type is
generic fusefs. Additional run `20261128T082740Z-0ba33ebd`, source
`863ff38c98bcc1059fecef1bf4da84eb868b398a`, normally opens that same outer
container and correlates its MD file/provider/native mount. A bounded native
4096-byte read proves OEM `EXFAT   `, boot signature55aa, revision256, sector
shift9 and cluster shift6. Header SHA256
`a0df57b1e9100c11491e396689ea00573f0d8eab53399a001e66f5cab7b83b9f`.
It then closes normally, with no MD remaining. No filesystem is inferred solely
from a generic FUSE label.

Across seven encrypted backing rows:77 namespace actions pass with protected
payload hashes/metadata unchanged;21 unrelated-user list/read/mkdir attempts
are denied. All35 final payload hashes after outer reopen match. Caller remains
UID/EUID1300, foreign user65534; each actual backing root is UID/GID1300 mode0700
without harness permission changes. Native format features and mounted-type
limitations remain distinct from the directory engine's owner gate; no new
selective ACL, journal replay or CoW claim is made.

The six-row receipts and exFAT supplemental proof are in
`validation/cryptomator-native-backing-receipts.tar`,171 regular files, SHA256
`793ea52b7cbafcbe11500dc5f8d054d13c040be2c2e63b98f2f73ad20b4fdeb6`;
per-file hashes are in `validation/cryptomator-native-backing-index.json`.
`validation/cryptomator-seven-backing-summary.json` reconciles all seven complete
receipts and records per-row native identities and final hashes. Password files
are excluded; encrypted containers and private credentials remain on the guest.
These are fresh GELI file-container backings with protected development-prefix
CLI binaries. Final installed package/helper/desktop, affected physical backing,
additional lifecycle controls and broader shutdown remain separate work.

### Native runner storage/lock correction

Source review found that the runner resolves its job directory before taking its
native `active-job` lock. The earlier runs symlink consequently placed the actual
lock at `/srv/lurker-fresh-20261127/active-job`. All those jobs used that same
resolved lock and the independent FreeBSD owner claim; current process/result
inspection proved every job terminal and both possible locks absent before the
correction. This is a corrected bookkeeping statement, not evidence of a second
controller or permission to remove an old live lock.

The normal native ZFS dataset
`lurkerfresh20261127/host-finish-runs-20261128` now mounts at the original
`/tmp/lurker-matrix-1300/runs` directory (mode0700, UID/GID1300; exec on,
setuid/devices off). New job paths resolve to that original path, and the actual
runner lock is again `/tmp/lurker-matrix-1300/active-job`. The first new job's
owner record, PID2927, independently confirmed the restored namespace. Existing
56 run/evidence entries remain linked to the prior preserved storage; no source
or fixture was removed. The original storage link is retained as
`runs-before-native-dataset-host-finish-20261128`. Evidence:
`host-finish-20261128-lock-storage-correction/{preflight,result}.json` on the
buildpool, also retained in the archive above. This dataset is intentional owned
build storage, not a test filesystem/product pass.

At the seven-backing checkpoint, root/tmp headroom fell to2,157,686,784 bytes,
only about10MiB above the unchanged2GiB floor. Source
`ca12f045dc49b636015bfe1da822bb36b4f2e0e7`, run
`20261128T083001Z-1419bc00`, preserved two terminal passed historical run trees
(`20261119T200542Z-3b2501de-freebsd`, `20261119T204122Z-30b37113-freebsd`) under
`/srv/lurker-fresh-20261127/host-finish-20261128-historical-run-storage`.
All956 entries' content, mode, UID/GID, mtime and symlink targets match before
and after native cp-a; the original path now links to its exact preserved tree.
Only verified duplicate copies were reclaimed; historical source/results remain.
The current native runner lock stays at `/tmp/lurker-matrix-1300/active-job`.

That run fails only its final assumption that immediate ZFS space reclamation
would exceed400MiB: the immediate sample gains about278MiB, while the next sample
shows about557MiB reclaimed. Its operation receipt prematurely says passed;
the authoritative runner failure is retained. Source
`866397da922c7d7243b3a16edad4eb7b3286011b` adds a read-only revalidation path and
checks the actual2GiB floor plus256MiB margin rather than an assumed immediate
allocation delta. Run `20261128T083057Z-60d23a27` rechecks all956 preserved
entries and both original aliases; it passes at2,741,248,000 bytes free. No
second copy/reclamation ran. Safe manifest/receipt archive:
`validation/storage-headroom-receipts.tar`,4 files, SHA256
`42c4684896148998b9c5ef8b23ba68ada21fc3b517a79a88c8265e948e627d15`.

## Final per-filesystem results

Earlier passes are carried under their actual unchanged identities, not relabeled
as results for new binaries. New delivery is frozen7c919/package661d30. The 29-tag
ledger above and detailed run/commit/archive references below supply the evidence.

| Filesystem | Already done | Work completed in this run | Still remaining |
| --- | --- | --- | --- |
| ext4 | Installed native/container/device and admitted directory methods | Real Cryptomator file/device backings; package/CLI/helper/desktop; all eligible directory methods in configured broader reboot; unchanged native/product diagnosis of damaged original | None assigned; old image files purged after validation at the user's request |
| btrfs | Native formatter, final12 external driver and primitives | Reviewed guardian composition/custody/recovery; GELI/VeraCrypt file/device admission, payload/privacy/namespace/failure controls; package/frontends and both reboot source kinds | None assigned |
| xfs | Native formatter, final12 external driver and primitives | Same guardian, persisted core, GELI/VeraCrypt file/device, installed delivery and both reboot source-kind qualifications | None assigned |
| ufs1 | Installed native/container/device and admitted directory methods | Shared pilot; actual Cryptomator file/device backings, caller/privacy/namespace/persistence; installed delivery and configured broader/file-stack reboots | None assigned |
| ufs2 | Installed native/container/device and admitted directory methods | Cryptomator file/device backings; helper-created native file; installed delivery and both configured reboot cohorts | None assigned |
| hammer2 | Installed native/container/device and admitted directory methods; PEFS placement guard | Cryptomator file/device backings; installed delivery and configured native/directory/file-stack reboots with PEFS plaintext on its own HAMMER2 backing | None assigned |
| ntfs | Installed native/container/device and eligible directory methods | Cryptomator file/device backings; installed delivery and configured native/gocryptfs/Cryptomator/file-stack reboots | None assigned; established PEFS/CryFS restrictions unchanged |
| exfat | Installed native/container/device and eligible directory methods | Cryptomator file/device backings plus native format identity; installed delivery and configured native/gocryptfs/Cryptomator/file-stack reboots | None assigned; established PEFS/CryFS restrictions unchanged |
| zfs | Installed native/container/device and directory methods; small configured VC/ZFS+gocryptfs reboot | Cryptomator file/device backings; installed delivery and broader native/directory/file-stack reboots with pre-import observations | None assigned |

### Original ext4 failure: unchanged native and product copy controls

Source `6feba4169d201e47f9e93aebc91cb8ec31c65b7e`, native run
`20261128T083530Z-a32434a3`, creates two fresh384MiB copies of the protected
failed image. The first is initially exposed through native read-only MD and
read-only GELI. Its actual superblock has the retained UUID
`8c4dabb3-d19f-4fe5-9a24-2da69eb29267`, unclean state and the same ext4 features.
Native e2fsck-n returns4 with inode-bitmap/free-inode-count errors, declining
every repair. Both native providers close normally; the encrypted copy's hash
still matches the protected source.

That copy is then attached normally read/write. Direct native
`mount -t ext2fs -o rw` returns1/Operation not permitted. Nonforced GELI and MD
detach succeed. The second untouched copy is separately opened through the
root-controlled frozen CLI: one credential prompt, exit1 and the identical
native mount refusal. Product failure cleanup leaves no MD or native session.
No mounted-root permission change, forced option, fsck repair, kernel injection
or deep-memory inspection occurs. Every native/product copy before/after and
the protected original before/after has SHA256
`5fd8501bddb4c4e52c0f9812326beba77c82e10663ce67012b67f05ab1c2b9a7`;
the original remains0400. The original physical provider is not attached or
modified by this diagnosis.

The matching kernel source revision bb03631fe3b7 explicitly returns EPERM for
an unclean nonforced writable ext2fs mount, while allowing the read-only branch.
The matching native manual documents journaling as unsupported. These sources
explain the refusal; they do not establish how the earlier multi-layer shutdown
produced the inconsistent bitmap, nor repair it. No ordinary writable-reopen
pass is claimed. The retained ext4 shutdown requirement and its three blocked
directory backings remain unresolved technical work.

Primary sources (full hashes retained in `validation/ext4-upstream-source-index.json`):

https://raw.githubusercontent.com/freebsd/freebsd-src/bb03631fe3b7/sys/fs/ext2fs/ext2_vfsops.c

https://raw.githubusercontent.com/freebsd/freebsd-src/bb03631fe3b7/share/man/man4/ext2fs.4

Private safe receipt archive `validation/ext4-copy-diagnosis-receipts.tar`
contains42 regular log/receipt files, SHA256
`c50b1f9f91bfc7481aa0cff6219df0c78f2253e1631d09e1999cffcc1ea421fb`;
per-file hashes are in `validation/ext4-copy-diagnosis-index.json`. The two
unchanged ciphertext copies remain under
`/srv/lurker-fresh-20261127/host-finish-20261128-ext4-copy-diagnosis-01`.
The private original credential stays in its existing root-owned0600 file and
is excluded from collected evidence. No live worker, MD, native session or
fixture mount remains after this run.


### Persisted public cleanup and recovery: six native cycles

Commits `ec798ccd85` and `fedf51553c141a3fa7ff148c1ce5454a8a55be5c`
bind the saved guardian lease to its original encrypted source identity, backing,
provider, target and session. Public cleanup queries the live bound peer before
reconciliation, requires complete live worker release before crypto/MD detach,
and requires terminal retirement before removing the session. Dead or stale
state cannot substitute a drained file or vanished process for that proof.

Remote workspace run `20261128T110602Z-22244b38` passed cargo check/test workspace:
178 passed, zero failed, 19 ignored. The preceding ec798cc-only build
`20261128T110532Z-9450c63b` caught a numeric boolean expression during compilation;
no native fixture ran, and fedf515 fixes it explicitly.

Native run `20261128T110810Z-b453cd69` passed the installed core test (one passed,
zero failed, 119 filtered) against source fedf515, frozen native image04
`faf953f516d30643ce21e4351413056781d22314419c56257f22e2a8d41ab45c`.
Root-controlled core test ELF SHA256:
`9a99716eae2908ffb614b1d5eb51b1ec909acf96b7f7bff97736ff4082301100`.
Both fresh native GELI512/XFS and GELI512/Btrfs complete write, append and verify
cycles through actual public cleanup. The tests reload the real root Registry,
reject an altered original-source inode without mutation, refuse a real caller's
busy working directory then close after its owned consumer exits, adopt only the
exact live FSID after missing mount publication, and recover normal unmount before
the journal update. All worker real/effective/saved UID/GID fields are 1300;
payload operations run as that caller and all five final hashes match. Each
cycle completes terminal native retirement and independent owned guardian wait0.

Fixture `/srv/lurker-fresh-20261127/core-guardian-new-fs-ODRyRq` and private keys
remain intentionally preserved, closed. Final MD and native-session inventories
are empty. Root free 2,604,691,456 bytes; buildpool free 36,136,813,056 bytes.
Safe private receipt archive `validation/public-cleanup-core-pilot05-receipts.tar`
contains ten files, SHA256
`3ec7899174ef544179002c1b127af6edb3563f63b6142f7a5e50d8d455651737`;
per-file hashes are in `validation/public-cleanup-core-pilot05-index.json`.
No raw nonce-bearing frames, Registry records or keys were collected.

This advances BTRFS/XFS core/recovery tasks only. Public product admission guards
remain enabled. Production Create initialization, helper fencing, installed
CLI/helper/desktop/package, VeraCrypt and applicable owned-device cases, broader
shutdown and the preserved ext4 writable-reopen failure remain required work.

### Production Create initialization and helper fence

Commit `ce0380059641648abc64c49a625e18b7be227027` adds a root-controlled0711
initialization parent and journals the caller-owned0700 empty leaf, its identity
and owner. The production new-filesystem path invokes the guardian before its
existing new-root ownership initialization. Cleanup removes only the exact empty
unmounted leaf and its saved record; existing filesystem ownership is preserved.

Workspace `20261128T111541Z-30fb9aad` passed178/0/19. Installed core pilot
`20261128T111711Z-670fff8f` passed all six XFS/Btrfs cycles and one ignored native
test (zero failed,119 filtered), using actual production initialization on both
fresh formats. Its first-phase pre-initialization UID is deliberately not inferred
by the harness; the preceding native04 pilot independently observed formatter
UID0. Subsequent reopen observes UID/GID1300/0700 unchanged. All six public cleanup,
recovery, busy/source-binding and payload controls remain passing, and both
production initialization leaves and records are removed normally.
Core test ELF SHA256:
`0c37e98ec3d21f6eaa68e7d1872d66002ed6ee3a675fc9362b48efbcc50f8478`.
Fixture `/srv/lurker-fresh-20261127/core-guardian-new-fs-eakdoq` is closed and
preserved. Final root free2,596,151,296 bytes; buildpool free36,058,994,176 bytes.
Private safe ten-file archive
`validation/production-create-core-pilot06-receipts.tar` SHA256
`aa4ace1b86f5b3b969f949ff4920820164dfcdc2bf261df709f4053b09ac31c4`;
per-file hashes in `validation/production-create-core-pilot06-index.json`.

Commit `2f491307c3` introduces the separate FreeBSD native guardian helper key
and request predicate. Native/Auto open and close, plus selected XFS/Btrfs Create,
require integer protocol1 before desktop serializes credentials or invokes `run`.
The Cryptomator key remains independent. Its actual desktop helper boundary test
covers absent, boolean, string, floating, zero and future versions, accepting only
integer1; both fresh-filesystem Create selections and GELI/VeraCrypt/Auto
open/close are exercised. The old DragonFly filesystem-selection check is scoped
to DragonFly. Remote workspace `20261128T112009Z-e3404183` passed179/0/19.

After these gates, commit `c6dafda` routes writable GELI file-container XFS/Btrfs
through persisted guardian custody. VeraCrypt and physical-provider admission
remain guarded; physical Create refuses before destructive formatting. No cipher
profile changes: the already prepared explicit filesystem selection retains
GELI512; other selections retain4096. Documentation records the protected,
traversable target ancestry requirement and external marker4 installation.

Installed product build/test run `20261128T112502Z-92a9ca37`, source
`e95cd316487aa87cd64f28ff738872b171328c73`, passed workspace179/0/19 and built and
installed CLI/helper under protected prefix
`/usr/local/libexec/lurker-host-finish-20261128-guardian-product01`.
CLI SHA256 `fd2638b794ba598b90263c30490965a1320236deefa96a6931991135f5e52072`;
helper `6bc9f2072717a8fa56b4675bf26c466beded7aae83aff057962791081e600bbd`.
Its controller failed before credential-file creation/storage acquisition because
Path.open does not accept opener. No MD/session was acquired; the private
unmounted xfs01 leaf and original failed receipt remain. Commit `c116f02` fixes
exclusive0600 descriptor creation. Run `20261128T112712Z-d7a1a219` retries with a
fresh02 fixture and the same hash-pinned installed e95cd31 product, without
rebuilding unchanged Rust. Product workflow results are pending this checkpoint.

### Installed GELI XFS/Btrfs CLI and helper qualification

Run `20261128T113103Z-a12eb062` passed both rows with frozen e95cd31 product
binaries and external image04. It carries the completed XFS CLI row from
`20261128T112839Z-9de31732` and executes its remaining helper controls, then a
fresh Btrfs row. Each CLI row performs actual create, three Auto opens and three
normal closes, caller UID/EUID1300 payload write/append/new-file/reopen verification,
all five final hashes, namespace operations with owned worker exit0 and deleted
namespace absence on reopen. Fresh filesystem roots are1300:1300/0700 and images
are caller-owned0600. An actual nobody UID/EUID65534 is denied root listing,
owner-payload reads and root creation through traversable root-controlled parents;
this proves the native FUSE owner gate, not selective per-file access semantics.

For each row the installed helper additionally rejects wrong credentials with
the real native GELI Wrong-key error and no retained mapping, opens the closed
source through an alias, refuses the duplicate canonical source, verifies all
five hashes and deleted namespace, refuses a real caller-held working directory,
then closes after that consumer's owned wait0. CLI overwrite refusal leaves the
ciphertext hash unchanged. Final MD and native Registry inventories are empty;
root free2,578,477,056 bytes, buildpool free35,890,081,280 bytes.

The first two controller-only failures remain: run112502 Path.open error before
storage, and run112712 missing explicit sudo before storage. Run112839's XFS CLI
passed; its helper actually rejected wrong credentials and normally cleaned up,
but the harness incorrectly expected a nonzero helper transport exit. The helper
contract reports operation failure through JSON ok:false and transport exit0.
Commit `02c9b81` corrects that assertion and reuses the completed XFS row rather
than repeating it. `9531e77` additionally checks protected CLI ancestry before any
future harness sudo invocation. No product behavior was changed by these harness
corrections. No failed controller fixture was force-removed.

Private136-file archive `validation/installed-geli-guardian-product-receipts.tar`
SHA256 `bf451f5116151501e6277393df79ec457ac4c7dab342da37a4c769ee84ed93e0`
contains safe receipts/logs from all four attempts plus next native05 build
provenance; per-file hashes are in the corresponding `-index.json`. Images,
passwords, raw Registry and nonce-bearing frames are excluded. Closed encrypted
fixtures and private credentials remain on the guest. This is development-profile
installed CLI/helper qualification, not the final canonical package or Slint
interactive validation. VeraCrypt, applicable devices and broader shutdown remain.

### Next native character-provider candidate

Commit `8e98a0d` adds only native provider pathname preparation and controls for
raw canonical mdN (private VeraCrypt's documented transport) and single-component
GEOM .eli nodes. Actual root character identity, canonical path, native geometry,
held descriptors, checked flush and all common v2 custody rules remain mandatory.
No embedded-kernel source/configuration or common native/lkl contract changed.

Remote run `20261128T113326Z-6af7757b`, source
`9531e772a265f9a90f9c1c356c71d93175428abd`, passed all nine native control groups,
external builder policy checks and the userspace-only native05 build. Image
`/srv/lurker-fresh-20261127/host-finish-20261128-guardian-image-05`:
ELF SHA256 `be6c28fd3f5830e692181fa7f514db4b242d6c0f22349ba0b184e5931de22681`,
manifest `0d1a6b892f88b194149ff0d7932efb25f40d73f796e0ea25abfa197411d4ce77`,
marker `freebsd-lkl-guardian-5`, patch
`19552a495f841b3f0b86ec8ef5e16f0ecf1a1c0419a96f3f59c413a336cfeacb`.
The audited kernel object remains byte-identical98681326 and configuration2251866
(full identities above). At this checkpoint image05 is user build output only;
installed native04 remains unchanged, and no new transport is product-admitted.


### Native05 persisted core and both installed container backends

Commit `5391149ff83a4e3524b0fe01410b03f774e256b2` binds the optional VeraCrypt
lease to the original encrypted source plus a digest of its existing auxiliary
mount-generation/native-md recovery proof. Wrong source or cached proof cannot
fall through generic cleanup. Live completed drain plus independent native
recovery verification supports an interrupted outer close; file disappearance
alone still authorizes nothing. Optional backing serialization preserves legacy
GELI records. Physical providers remain guarded at this checkpoint.

Run `20261128T113912Z-5d28d2a9` passed workspace179/0/19 and both installed native
core controls: GELI attempt07 and VeraCrypt attempt08, six cycles each, twelve
total. Core test ELF SHA256
`f9cc575c57d04184ac300d2a7300251ba758d3cee0d85f0d7f626c663ad66213`.
The actual native05 ELF was installed only after empty MD/session/process
preflight; native04 remains hash-verified under protected prefix
`/usr/local/libexec/lurker-host-finish-20261128-guardian04/bin/lklfuse`.
Both fresh XFS/Btrfs formats, production new-root initialization, caller payload,
all five final hashes, saved Registry reload, actual worker real/effective/saved
UID/GID1300, wrong-source refusal, real busy cwd/retry, interrupted publication,
normal close and owned guardian wait0 pass for each backend. VeraCrypt also
rejects altered recovery-proof digest and recovers after normal outer close
before its journal update. Fixtures `core-guardian-new-fs-{2pcNZa,bwG3hp}` are
closed and preserved. Private42-file archive
`validation/guardian05-core-transports-receipts.tar` SHA256
`2bdbf19b22b53c7dbd83bc6652b00d7aded521be63704eb8316656294bae49f0`
includes those safe receipts and the preceding native05 control logs.

Commit `d497e15` then enables the proved VeraCrypt file path while retaining both
physical Create and mount guards. Run `20261128T115003Z-7ddbc656` freezes product
`b3022bec46ceec2e36b06f95951dcbdeca4a5378` and passes workspace179/0/19 plus all
four installed GELI/VeraCrypt XFS/Btrfs file-container rows. Protected prefix:
`/usr/local/libexec/lurker-host-finish-20261128-guardian-product05`.
CLI SHA256 `23bcfe546c369d0cd5dfd4d7287c4dbf5cb4d4f499ea5c8774f51d93837e3f2d`;
helper `e993e920cc601a1d61211756b9f16caec707b69231634240752c8968ec60bb88`.
All four Create/three Auto opens/three normal closes, caller payload/five final
hashes, namespace/delete persistence/owned worker exit0, unrelated-user privacy,
helper alias/canonical-duplicate rejection, real wrong-credential errors without
retained maps, busy refusal/retry and unchanged overwrite refusal pass. Images
are caller-owned0600 and new roots1300:1300/0700. The helper is exercised directly;
Slint interactive and final canonical-package qualification remain separate.

Final MD/session/worker inventories are empty. After both backends, root free
2,511,872,000 bytes; buildpool free29,995,263,488 bytes. Those closed encrypted
fixtures and credentials remain on the guest. Private206-file archive
`validation/native05-installed-containers-backend-receipts.tar` SHA256
`9d0d010f68dd25e8fca8630ab5763e299f131c62063b0823082a7dd4f0c0760f`
contains safe installed-row receipts/logs plus the later private backend build
receipts. Keys/passwords, images and raw nonce-bearing state are excluded.

### Physical preparation and explicit native device flush

`1cce7d3` adds a fingerprint of the original physical GPT/serial/geometry proof,
checks source and mapping before guardian reserve, and revalidates the physical
proof during recovery. Public device Create/mount stays guarded. Opt-in native
device controls in `fbea745` require a protected plan naming exactly the new
24GiB disk with serial `lurker-hf28-freebsd`; no other disk is a fixture.

Review of the pinned VeraCrypt File::Flush and matching FreeBSD fsync/vnode code
found the character path used only fsync's vnode-buffer synchronization, without
the explicit GEOM device write-cache request. `e29efb9` extends the existing
FreeBSD userspace adapter: fstat the held descriptor, DIOCGFLUSH for character
sources, fsync for regular ciphertext files, and propagate errors through the
existing FUSE path without fallback. Physical runtime requires integer
freebsd_device_flush_protocol=1. The matching patched-input inventory includes
File.cpp only on FreeBSD; OpenBSD behavior is unchanged. No kernel/crypto
primitive or common native/lkl contract changes.

The first build run `20261128T121025Z-be3d5bb9` passes workspace179/0/19 and
builder/stager policy but rejects a patch context before compilation. The pinned
archive's original File.cpp SHA256 is
`76e0180a652fb1d1b68eef192deb7e2d08e90fa109f25974e5c8d03faf220ab5`.
`f90f32c` corrects that include context. Run `20261128T121500Z-d4a06a1b` applies
and verifies all source inputs, then stops on a controller comparison of a cache
alias with its resolved path; no compiler runs. `8d82dad` resumes that exact
verified prepared tree with fresh output; neither original failed receipt changes.

Run `20261128T121627Z-835062a8` builds the complete native SDK successfully.
Image `/srv/lurker-fresh-20261127/host-finish-20261128-veracrypt-device-image-03`:
ELF `c4d8aba5f7f75c30f354aa0692ef5a6f3e62d61e17403b5bc62693d702d0e711`,
manifest `97e1206022018dd753935ea3421ce5882a116072ecff6a900030b82be33ad91c`,
reviewed patch `5358ba352aa59823be58e386d64888e55a7c69db5d60b848ba85a9c6a239c130`.
New engine source/object files live on the buildpool through a new cache alias;
the old source tree and static wx output remain intact. Verified wx stamp
`14e65ccaf50fc76abd7c4cc7fdb37b318eab39fee02ecef342a3357c5f0ed12a`
is byte-identical before/after, and the linker uses its original absolute prefix.
Root free2,511,495,168 bytes and buildpool free29,704,830,976 bytes afterward.
Actual physical runtime remains the next gate, not a result of this build.

### New owned VM disk

After container qualification, the owner creates a new backing file
`/srv/build/lurker-host-finish-20261128/freebsd/native-data-01.qcow2`, qcow2v3,
24GiB/no backing file/lazy-refcounts off. Domain `freebsd-core-01`, UUID
`04179a0f-f945-4351-bb07-c4235a9e60c7`, is rechecked; free target vdf and unique
serial `lurker-hf28-freebsd` are attached live and persistently. Guest positively
matches `/dev/vtbd5`,512 bytes,24GiB, idle r0w0e0, absent partition scheme and
zero first/last blocks. Old root/build and retained data disks remain unchanged.
No existing disk is expendable. Hypervisor XML/identity receipts are under
`preflight/new-device-01.json` and its sibling current-disk snapshot.

Run `20261128T122438Z-90f56910` creates18 GPT partitions only on that matched new
disk: four XFS/Btrfs GELI/VeraCrypt native cases, seven Cryptomator GELI backings,
and seven directly affected other-filesystem VeraCrypt device regressions.
Root-protected plan `/var/run/lurker-host-finish-device-plan-20261128-01.json`
SHA256 `b47c8864bae35031544b097bc549f026c56965dc127737284820b6ecc377dbd4`.
The whole disk is not formatted/encrypted as a test target. Run
`20261128T122750Z-b0082184` now validates current workspace, installs the complete
hash-verified private device SDK and runs core device controls09/10 under that
serial/GPT plan. Their runtime outcome remains pending this checkpoint.

### Native05 owned-device core qualification and public admission

Run `20261128T122750Z-b0082184` passes workspace179/0/19 and installs the
complete device SDK03 under its protected root prefix, verifying every private
file before publication/execution. Native test09 then stops before fixture or
resource acquisition: its whole-disk preflight incorrectly calls the product's
format-target API, which correctly rejects a partitioned whole disk. This is a
test error, not a failed format or a reason to weaken that safety check.
`21d8cf1ce0f57fac0468df7c973c4624859dd736` uses read-only native diskinfo/GEOM
inspection for the test disk while retaining normal per-partition capture/idle
checks. The original failed receipt and protected test ELF remain intact.

Run `20261128T123330Z-86f923a9` passes workspace179/0/19 and native core
controls11 GELI and12 VeraCrypt: both XFS/Btrfs rows pass three phases each,
twelve device cycles total. The installed core-test ELF SHA256 is
`edfcdff68198215f4e19a290e27e50dbce7a1329557578e50c62682a8248619d`;
external guardian05 and private SDK03 identities are unchanged from above.
Fixtures `core-guardian-new-fs-9huuJS` and `core-guardian-new-fs-SwQnXN` retain
receipts, credentials and closed device bindings on the guest. These are only
p1..p4 of the positively matched new vtbd5 disk. Every phase rechecks the saved
GPT/serial/geometry proof and verifies wrong source/physical bindings refuse
without mutating the journal. The native worker runs with all host UID/GID
identities1300, and final owned guardian waits return zero. Production new-root
initialization, persisted lease reload, busy refusal/retry, interrupted mount
publication, external normal unmount recovery and VeraCrypt outer-close-before-
journal-update recovery all pass. Final MD inventory and root session JSON
inventory are empty. Root free2,479,177,728 bytes; buildpool free29,617,156,096.

Safe receipts: `validation/native05-core-devices-receipts.tar` SHA256
`97ef5ba12778710d18026f39f2bc2052273ad92d958d3adc4c76d34d7f3305e6`
(98 files; exact per-file index beside it). Credentials, ciphertext and raw
nonce-bearing live state are excluded. `7c919a7` enables the existing guarded
physical Create/mount path only after these native/core controls; source,
physical proof, trusted native provider and live guardian checks remain required.
Installed product validation is a separate current batch,
`20261128T124320Z-ee9b6778`, frozen source `7c919a7`: one protected candidate07
and SDK03, containers before devices, then the other seven directly affected
VeraCrypt device flush regressions. The later section records all fifteen passes.

### FreeBSD desktop filesystem selection

`ea10796` adds the missing FreeBSD GELI/VeraCrypt filesystem selector to the
existing Slint Create form, preserves UFS2 as its default and sends the actual
selection to the internal helper. Directory forms retain their own request
shape. Pure command tests cover both native backends, files/devices, all nine
assigned filesystems and rejection of unrelated/invalid choices. Native-scale
software-renderer snapshots cover both backends and source kinds. `6298e6f`
extends the existing real Slint callback fixture to accept protected FreeBSD
mount targets, explicit filesystem choices and owned character partitions.
These changes await the current workspace/render batch and later installed
helper/canonical package/desktop qualification; a unit/render pass alone will
not be reported as a native encryption lifecycle pass.

### Installed candidate07: containers, devices and all affected flush rows

Run `20261128T124320Z-ee9b6778`, frozen source
`7c919a7ea6f3641449c204e33f4c5baabc08cbaf`, passes workspace181/0/19 and
all fifteen installed CLI/helper rows: GELI/VeraCrypt XFS/Btrfs containers first,
the four corresponding owned device partitions, then VeraCrypt ext4/UFS1/UFS2/
HAMMER2/NTFS/exFAT/ZFS device regressions for the changed native flush branch.
One protected candidate07 and the exact SDK03 closure are reused. CLI SHA256
`203b5ebea91532cd9a1aa15f540730b5bd2d6bb605a2eb04d0670254cbdc72ae`;
helper `ca51f147963727a00095449c2bbad0775ffdcf45927938e1c880495e86171aae`.
Every row passes three payload phases/all five final hashes, caller namespace
operations, foreign-user privacy denial, helper alias open, wrong-credential and
duplicate-source refusal, held-cwd busy refusal/normal retry and non-forced
close. Overwrite refusal leaves ciphertext unchanged (full files; bounded device
ends for device controls). Native filesystem type/superblock proofs distinguish
the seven non-LKL device rows. The final owned inventories are idle.

FreeBSD selector software-renderer views from this same workspace batch were
collected under `validation/desktop-filesystem-01/`; the native120% partition
view was visually inspected. This is layout evidence, not a mounted GUI pass.

### Seven Cryptomator physical backings

Run `20261128T135425Z-ecc977a9`, harness `c7c52398e6`, passes all seven
Cryptomator backings on the positively matched new disk p5..p11. Frozen product
361d3c4 and provider image01 are reused under their previously recorded exact
hashes; no new Cryptomator runtime build is substituted. Each actual GELI
physical backing is created through the installed protected CLI, positively
identified, written as caller1300, and normally closed/reopened around the
Cryptomator ciphertext. All five plaintext hashes, caller namespace operations,
foreign-user denial, ciphertext inventory across outer reopen and final managed
close pass independently for ext4/UFS1/UFS2/HAMMER2/NTFS/exFAT/ZFS. No repair,
force-unmount or old data disk is used.

### Canonical package and exact product bytes

The first package batch `20261128T135738Z-32e24564` stops at a deliberate byte
comparison before staging: adding desktop to one Cargo build unifies a different
dependency feature graph into CLI/helper. No canonical install occurs. The
qualified protected CLI/helper remain unchanged. `77929d5` retains the complete
desktop build and then builds CLI/helper separately with their qualified graph;
both real Cargo logs supply the notice catalog. Their bytes exactly match
candidate07. Run `20261128T135914Z-d41aeffa` passes package policy tests, staging,
native dependency/license audit and native package construction. Desktop SHA256
`0fa6e506b8be76a109e4db57a212e17751482a9238bd191f6d6687e1b4e8e161`.
All three products have the same frozen source7c919 and dev/debug0/incremental0
profile; distinct per-product dependency features are explicit.

Package `/srv/lurker-fresh-20261127/host-finish-20261128-canonical-package-02/lurker-0.1.0.pkg`
SHA256 `661d30f5b82d1046b66116144ebca6cd176068c01645326120fd7dee96843103`;
staged archive `c9c43a8fdfff894e6a84e93165704092e91f310159061b92f636b84ce6617ebb`;
manifest `2e735b58c786df5e6a54d574056ab270cd9eea45ec9f69c493afca2e7ebe580f`.
Selected backends are GELI/PEFS/VeraCrypt/gocryptfs/CryFS/Cryptomator; both external
FUSE ABIs and the matching PEFS kernel package remain declared host dependencies.
The guardian filesystem driver is external.

Run `20261128T140257Z-e73f25dd` preserves the original native package and its
three product hashes under `/var/backups/lurker-host-finish-20261128-package01/original`,
installs a hash-verified new archive from protected ancestry, verifies native
pkg checks plus every installed payload hash/link/owner/mode, removes it and
reinstalls normally at `/usr/local`. All1220 package entries and both additive
helper protocol capabilities pass; native resources remain idle. Root free
2,426,667,008 bytes afterward. The new canonical package remains installed.

Safe archive `validation/installed-files-devices-and-package-receipts.tar`
SHA256 `00f8f1b36e1c7dfaeed758d164163fdc76c32fd5518736f0b66bc4b3f590ed97`
has914 files with per-file hashes in its index. It excludes credentials,
ciphertext, binaries, raw guardian state and administrator configuration content.

Initial actual-desktop controller01/run `20261128T140514Z-141e298e` fails before
any fixture/resource acquisition because it expects Cargo target lurker_desktop;
the real target is lurker-desktop. `e813bc7` corrects that lookup and uses fresh
attempt02. Run `20261128T140759Z-8f185cce` is current, invoking real Slint
callbacks as UID1300 through the canonical package helper for eight native
file/device cases and seven Cryptomator backing cases. Only completed rows may
be counted; this checkpoint does not claim the whole batch passed. A separate
configured broader shutdown recipe is committed, gated on this desktop batch,
and has not yet run. The original ext4 failure stays preserved and unresolved
until that engineering track is reconciled.

### Completed canonical desktop/helper qualification

Actual GUI attempt02 passes GELI XFS/Btrfs files and VeraCrypt/XFS, then its
VeraCrypt/Btrfs2GiB creation is rejected with Incorrect volume size on the
space-constrained system/tmp. Native sessions and MDs are empty afterward.
The original failed receipt/password remains. `e3d0529` provisions a new owned
data-only ZFS dataset on the buildpool at
`/tmp/lurker-host-finish-desktop-storage-20261128` (exec/setuid/devices off),
with a private caller-owned child workspace. No mounted product root is changed.
Attempt03/run `20261128T141411Z-d1202179` carries the three exact completed
rows and passes the same2GiB VeraCrypt/Btrfs GUI request on the buildpool in
93.56 seconds, then all four physical GUI rows and Cryptomator on ext4/UFS1/
UFS2/HAMMER2. Installed product/runtime bytes remain unchanged throughout.

On NTFS the GUI completes create/write/sync/normal close/reopen/verify/normal
close, then its out-of-band recursive fixture deletion raises DirectoryNotEmpty.
That original attempt is retained as failed, with its partially deleted fixture.
Only its outer GELI/NTFS backing remains mounted. After confirming exact saved
sourcep9/mapping/FSID/target and canonical CLI SHA203b5eb, the ordinary public
unmount closes it; no repair/force is used. This cleanup failure is not relabeled
as a successful original test or a failed managed-close contract.

`ae3ebf9` adds a test-only opt-in to retain successfully verified fixtures. All
production crates/apps and Cargo inputs are compared to frozen7c919; the sole
main.rs difference is inside cfg(test), outside every production callback.
Run `20261128T142645Z-fd6c2037` passes desktop47/0/1 ignored, carries the twelve
completed GUI rows under their original receipts, and freshly passes NTFS,
exFAT and ZFS with retained fixtures. Aggregate actual GUI coverage is eight
native GELI/VeraCrypt XFS/Btrfs file/device lifecycles plus seven Cryptomator
physical-backend lifecycles, all UID1300 through the canonical helper. Every
GUI case writes/fsyncs1MiB and reads identical bytes after normal reopen. Each
Cryptomator row also opens its pre-existing canonical vault, verifies the full
five benchmark payload hashes/deleted namespace, and closes normally before the
GUI lifecycle. Final outer/native/folder resources are idle.

The real installed desktop also passes the existing native X11/winit software
renderer probe as UID1300, without loader overrides:1280x860,1090 sampled colors,
frame SHA256 `6f76a22736d37d9c6f6b156f6837211a916c35f334540973c6457c9b5e3d41f7`.
The actual window was visually inspected. Owned desktop/Xvfb children are reaped,
authentication cookie removed, and display socket/lock removed. This is separately
recorded from the real-helper callback lifecycles.

Safe archive `validation/canonical-desktop-receipts.tar` SHA256
`16ad05995ad5293464a3e4d345fa12f048d4dbf44f114ec03c14ce45ebeb8027`
has278 indexed files. It excludes passwords, ciphertext and the X cookie.
`validation/canonical-native-window.png` is a lossless view of the actual frame.

Configured broader shutdown is the current remaining functional track. The first
preparation dispatcha0f135f0 rejects an uppercase stage label before host mutation;
`c8768f6` uses the existing lowercase runner contract. Current run
`20261128T142946Z-49eb15db` passes the real installed window check and is preparing
the explicit cohort. It will exercise the existing opt-in administrator service,
measure normal close before requesting one ordinary VM reboot, verify all
postboot writable payloads and restore the exact prior rc.conf/owned hook state.
No reboot or full-cohort result is claimed at this checkpoint.

### Configured broader shutdown:43 mounts passed

Preparation run `20261128T142946Z-49eb15db`, harness
`c8768f61cc5d9046149bf0567dc3dc197a951924`, and postboot run
`20261128T145220Z-ac1a73e6`, harness
`3788c7818b7df44955a6716a1348c84553b7b90e`, both pass against unchanged
canonical product7c919/package661d30. The cohort is19 native mounts (both
GELI/VeraCrypt for all9 filesystems, plus one helper-created GELI/UFS2 file)
and24 directory mounts: PEFS5, gocryptfs7, CryFS5, Cryptomator7. The latter
use GELI encrypted physical backings. PEFS/CryFS on NTFS/exFAT remain excluded
under the established limitations; HAMMER2 PEFS plaintext remains on that same
HAMMER2 backing.

All43 mounts pass five payload hashes and actual UID/EUID1300 operations before
an explicit ordered normal close. That close takes110.96794182 seconds; the
administrator's documented `rcshutdown_timeout` is set to251 seconds for this
batch, providing measured margin beyond the stock90-second watchdog. All43
then normally reopen and verify before the ordinary VM reboot. The service
closes folder mounts before native filesystems, then crypto and file providers.
No force, pool import, repair, kernel change or deep-memory operation is used.

Boot changes from1795847045.698451 to1795877439.374241. Before fixture imports,
base pools, mount/MD/session absence and non-importing `zpool import` observations
are recorded. Actual rc.shutdown `faststop` exits0 with24 native close messages
(including PEFS5) and19 directory close messages. Service log SHA256:
`4d939dc06f902bef5e21e21c9000f22981ac3d5bc397fdb2047834dce7f4c152`.
All43 postboot mounts are writable; the actual caller verifies all five hashes
and writes/fsyncs/reads a new file in every mount. Final ordinary service close
leaves no fixture mount, MD or native session. The exact previous `/etc/rc.conf`
is restored by hash, and only the owned rc.d hook and targets are removed.
Root free afterward:2,312,196,096 bytes.

Safe evidence `validation/configured-shutdown-43-receipts.tar` contains833 files,
SHA256 `5ba8c633b037e2f0fc0a3c6c3f5fda778896adf1199fdd561580c4cb6afe3d94`;
per-file hashes are in `validation/configured-shutdown-43-index.json`. Passwords,
ciphertext, raw guardian registry state and prior rc.conf content are excluded.
The preserved original ext4 ciphertext remains hash5fd8501b before/after.
This configured pass does not relabel the earlier failed stock33 shutdown or
the small configured VeraCrypt/ZFS+gocryptfs result.

Completion audit identified that this batch proves the new physical guardian
routes and Cryptomator physical backings, while the new file-container source
kinds still need their own ordinary reboot. `3fa3829` adds a finite18-mount
variant using the already-qualified four GELI/VeraCrypt XFS/Btrfs files plus
seven GELI file backings and their seven Cryptomator vaults. It reuses the same
canonical products, payloads and documented service, and has separate evidence,
mountpoint, backup and log paths. Run `20261128T150738Z-aa283d40` is preparing
that final batch. This is directly required source-kind coverage, not another
filesystem/backend campaign.

### Final configured file-stack reboot: 18 mounts passed

Preparation run `20261128T150738Z-aa283d40`, harness
`3fa3829b0525c866943635085230ebb87cf32dcf`, and postboot run
`20261128T151312Z-9382d58f`, harness
`117f82f46c04bde498e0c0bf12bd0691d4081e40`, pass with unchanged canonical
products. Four previously qualified GELI/VeraCrypt XFS/Btrfs files, seven GELI
file backings (ext4/UFS1/UFS2/HAMMER2/NTFS/exFAT/ZFS), and their seven existing
Cryptomator vaults pass initial hashes, explicit normal close, preboot normal
reopen/hashes, actual configured shutdown and postboot normal writable reopen.
Every actual UID/EUID 1300 postboot operation verifies the five payload hashes
and writes/fsyncs/reads a new file. No container is recreated to hide a failed
reopen. Existing encrypted vaults and deleted-namespace expectations are reused.

Measured explicit close: 45.845447105 seconds; documented administrator watchdog:
121 seconds. Boot changes 1795877439.374241 -> 1795878767.637375. Actual `faststop`
exits 0 with 11 native and 7 directory normal-close messages; service log SHA256
`389e438442e96af9dac4852c4f372a534ed8bc7e1815d98d43e1646c95fab466`.
Postboot pre-import observations, final normal close, empty native resources and
exact old rc.conf restoration pass. Owned service/targets are removed; original
ext4 hash is unchanged. Root free afterward: 2,313,031,680 bytes.

Safe archive `validation/configured-shutdown-18-file-receipts.tar` has 387 files,
SHA256 `b57063c468b268c2e127d4f29229b22d2d5113af06b790d3e37bf596d2487cf7`;
per-file hashes: `validation/configured-shutdown-18-file-index.json`. The combined
`validation/final-shutdown-summary.json` independently reconciles both result
sets, all row statuses, writable native records, actual caller IDs, new writes,
configuration hashes and the final inventory. The same evidence exclusions as
the 43-mount archive apply.

### EXT4-SHUTDOWN final reconciliation

The demonstrated cause of the preserved image's ordinary writable refusal is
the matching native ext2fs unclean-filesystem policy, with actual bitmap/count
inconsistencies confirmed by nonrepairing e2fsck-n. Unchanged native and product
copies reproduce the same EPERM, normal cleanup and original ciphertext hash.
This is not a product-only admission restriction that can safely be removed.
The original image has not become writable, been repaired, or been counted as a
successful ordinary reopen. The initiating suspension in the older stock 33
shutdown is not established by the retained logs; no stronger causal claim is
made about that historical event.

Track C explicitly permits resolution or precise reconciliation through eligible
application/configuration work. Its current workflow requirement is satisfied
by the documented administrator service/dependency order and measured shutdown
watchdog: the broad configured cohort normally closes all affected ext4 native
and eligible directory chains, then normally reopens them writable with all five
hashes and a new actual-caller write after reboot. The second cohort also proves
the encrypted file backing. This closes the previously blocked directory-chain
qualification without substituting read-only recovery, force, pool import or
repair for writable acceptance. The original damaged-image refusal remains a
separate demonstrated native limitation and historical failed result; it is not
silently discarded. Manual recovery of that preserved historical image is not
part of the successful current workflow claim.

### Final inventory and delivery handoff

Final boot 1795878767.637375; canonical products still have exact qualified hashes:
CLI 203b5ebea91532cd9a1aa15f540730b5bd2d6bb605a2eb04d0670254cbdc72ae,
helper ca51f147963727a00095449c2bbad0775ffdcf45927938e1c880495e86171aae,
desktop 0fa6e506b8be76a109e4db57a212e17751482a9238bd191f6d6687e1b4e8e161.
All are root-owned 0755. Canonical native package 661d30 and external guardian 5
remain intentionally installed; original package backup, private runtime/source
manifests and closed fixtures remain available. Later watchdog documentation is
a docs-only follow-up; the immutable 661d30 archive retains its recorded 7c919
source and bytes. No production-code change follows the qualified candidate;
the sole later Rust difference is inside cfg(test), independently desktop-tested.
Remote workspace 181 passed/0 failed/19 ignored and desktop 47/0/1 ignored remain
the applicable checks. No local engineering build/test ran.

`preflight/final-inventory.json` SHA256
`e94da734a3d3aa2737df88101a183fafa43ff2f089e95947f8a8bb7436f223a8`
records all commands/exits, packages/modules, resources, base pools, devices,
processes and installed hashes. Public helper listing succeeds with zero native
volumes. MD, GELI mappings and native session JSON are empty; no fixture mount,
Java/guardian/native crypto/folder engine, GUI/Xvfb, Cargo or rustc worker remains.
Both runner lock namespaces are absent. Only the accounted base pools/datasets
are mounted. The owned 24 GiB disk serial/domain/geometry is unchanged, including
all other VM disks; `preflight/shutdown-file-domain.json` retains the hypervisor
observation. No Buran reboot/shutdown, forced cleanup or kernel debugging ran.

Both cohorts restore exact rc.conf SHA256
`e6947fa7254b6a758f03e57d4106aabb6a1375f70239d5dcd948b385fbcd5b88`.
The owned rc.d service and targets are absent. No temporary authorization rule
was added; existing sudoers files remain. Owned X11 cookie/socket/lock and child
processes are gone; retained window output contains only logs/frame/results.
Stock fusefs/FUSE access and the previously authorized persistent user-mount
prerequisites remain accounted host configuration.

`preflight/final-retained-state.json` sanitizes the retained states without
copying raw guardian nonces. Four current guardian evidence directories are
terminal RETIRED 7, all 127 flags/all 1023 checks, wait-exited 0 and no error; their
workers are absent and no session/provider remains. Thirty historical failed
folder evidence directories and two old session journals remain preserved. Both
old journals name the earlier failed ext4 directory backings, carry a different
kernel boot identity and have no current mount or live original process. They
are historical recovery metadata, not live mounts or permission to detach a
current resource. Owner: this FreeBSD qualification branch; next action for
those damaged-image artifacts is to retain the original/copies and failed receipts
for any future separately authorized manual recovery. No stale evidence directory is removed
merely because its recorded PID is absent.

Intentional scratch retained: the owned runner ZFS dataset, data-only desktop
fixture dataset, closed successful/failed fixtures, administrator package/config
backups and safe native receipts. Empty protected mountpoint parents and terminal
guardian logs are retained as evidence. They are not active product sessions.
The final host claim is released only after this inventory/report checkpoint.
Every 29-tag requirement is matched to its actual source/artifact/run above;
no required late-stage operation or dependency remains. No external push or merge
was performed.

### User-requested purge after qualification

On 2026-11-28 at 15:22:11 UTC, the user explicitly requested: "then purge it".
After confirming both runner locks absent, no MD/GELI providers or native session
JSON, and no mounted image, all three exact files were verified as regular,
UID1300-owned, 402,653,184-byte files with the recorded SHA256
`5fd8501bddb4c4e52c0f9812326beba77c82e10663ce67012b67f05ab1c2b9a7`.
They were deleted and their absence verified:

- `/srv/lurker-fresh-20261127/host-finish-20261128-ext4-preserved/failed-geli-ext4-original.img`
- `/srv/lurker-fresh-20261127/host-finish-20261128-ext4-copy-diagnosis-01/native.img`
- `/srv/lurker-fresh-20261127/host-finish-20261128-ext4-copy-diagnosis-01/product.img`

Total logical image bytes removed: 1,207,959,552 (1.125 GiB). Logs, recorded hashes,
source and completed test receipts remain; working ext4 fixtures were unchanged.
This operation deletes the three image files; it does not wipe block devices or
ZFS snapshots. Evidence: `preflight/ext4-purge-receipt.json`, with the same receipt
on the guest at `host-finish-20261128-ext4-preserved/purge-receipt.json`.
Earlier preservation/possible-recovery statements describe the pre-purge state;
these three files are no longer available for recovery or replay.

### Final delivery: audit F1 and F2 completed

`6175118` corrects the current CODEBASE.md guardian description: the inspected
physical route is qualified with its source/provider/physical-proof and live
completion checks, not pending implementation. No admission code was changed.

Run `20261128T153622Z-803415ce`, harness/documentation source
`c098b12e96816cab27879bfa2222e2abdef223bb`, passes the documentation-only package
refresh and the existing native install/remove/reinstall checks. The verified
old staged archive c9c43a8f is reused; no product/runtime is recompiled. Exactly
one manifested payload file changes, `share/lurker/host-setup/freebsd/README.md`;
all other 1,218 entries retain identical contents, modes and symlink targets.
The manifest records the separate documentation source. Direct old/new package
comparison independently confirms that only the guide and Lurker manifest change
among payload files; native package checksum metadata changes accordingly.

- Product source remains `7c919a7ea6f3641449c204e33f4c5baabc08cbaf`; CLI/helper/
  desktop hashes are exactly the qualified 203b5ebe/ca51f147/0fa6e506 identities.
- Current package: `/srv/lurker-fresh-20261127/host-finish-20261128-canonical-package-03/lurker-0.1.0.pkg`,
  SHA256 `fdb290e9876cd1397b36025f3da9345085c88e5b83149a770c9bd6dbf3473104`.
- Staged archive SHA256 `307f54e1057f82727023376775ac40ac6491b514df440da08e32c9303086bc41`;
  installed manifest SHA256 `b17bc8601090b36539fbd0344077fa4664c19c4f1915b4465da15e060584a7c2`.
- Actual installed guide: root-owned0644, SHA256
  `5daf71f2e92dd705b5051986dc041dc3058fa7cbce058eb4d200d5935bea5278`, with the
  measured `rcshutdown_timeout=251` instructions verified after both installs.
- Native builder verifies all 1,220 package payload entries (1,219 manifested
  entries plus the manifest). Install and reinstall each verify every manifested
  hash/link/owner/trust constraint, exact product hashes and both helper keys.
  Removal confirms the package and its three public executables are absent.
- The prior canonical archive661d30 remains in the existing root-controlled
  `/var/backups/lurker-host-finish-20261128-package01/lurker-0.1.0.pkg` backup.
  The new protected archive is under `...-package02/lurker-0.1.0.pkg`. Reusing
  the already verified old archive avoids an unnecessary root-disk duplicate;
  the unchanged2GiB floor plus the actual new copy and32MiB margin is checked.
  Root free after the install cycle:2,353,377,280 bytes.

Safe receipts: `validation/package-guide-refresh-receipts.tar`, 46 regular files,
SHA256 `81114fe16fefa10cc63450d97b6df97aed313752b7b008948a5adcf6077c1535`,
with per-file hashes in `validation/package-guide-refresh-index.json`.
`validation/package-guide-refresh-comparison.json` records the direct archive
comparison. The downloaded, hash-verified replacement is at canonical evidence
`artifacts/package-guide-refresh/lurker-0.1.0.pkg`.

`preflight/package-guide-refresh-final-inventory.json` supersedes the earlier
inventory for the installed package/guide identity. Boot1795878767.637375 and
the original rc.conf hash are unchanged; MD/GELI mappings, native session JSON,
matching engine/build/GUI workers and both runner locks are absent. Only accounted
base/storage mounts remain. The owned shutdown service/targets are still absent,
and all three purged damaged-image files remain absent. The refreshed package
and protected backups are intentional retained delivery artifacts.

These are packaging/install checks, not additional Rust unit tests (runner test
counter0/0/0). Prior workspace181/0/19, desktop47/0/1 and native/frontend/reboot
receipts remain applicable to the unchanged product/runtime bytes. No additional
storage campaign, reboot, host-policy change, push or merge ran. Both audit
findings and all assigned delivery work are complete; no required task remains.

### Further failure/skip review

The second review in `../AUDIT_FREEBSD_20261128.md` accounts individually for
all 22 failed and two blocked dispatches among 78 terminal FreeBSD runner results,
all 19 default-suite ignores, and the older blocked v5 FUSE/Java state. It rehashes
all 24 receipt archives / 4,392 regular files and refreshes the host read-only.
No additional unfinished assigned task was found. The historical stock-shutdown
cause remains unknown and the old ext4 image was never repaired; the documented
configured 43+18 reboot alternative and the later user-authorized purge remain
their explicit dispositions. No stock-shutdown or historical-image-repair pass
is claimed, and no new engineering test or host mutation ran for this review.
