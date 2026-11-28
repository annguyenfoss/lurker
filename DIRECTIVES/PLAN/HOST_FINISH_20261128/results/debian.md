# Debian host finish checkpoint

Branch: `host-finish-20261128-debian`.
Handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae`, containing all host plans.
The canonical working tree and index were inspected; unrelated changes remain untouched.

## Task-to-case ledger

| Task | Assigned cases / acceptance | Current state |
| --- | --- | --- |
| NTFS-DEPLOY | Debian native package; CLI/helper/desktop and all bundled engines; trusted installed paths, manifests and package integrity | Done: installed exact candidate, 1,115 manifest files verified |
| NTFS-PRIVACY | Fresh AES LUKS1, LUKS2, privileged VeraCrypt CLI file containers and retained LUKS2 helper file route; caller 1300 and foreign 65534; three payload opens; separate deliberately permissive old-root preservation | Done: four routes, 48 foreign denials; two old-metadata reopens |
| NTFS-NAMESPACE | Native NTFS inner plus gocryptfs, CryFS, Cryptomator plaintext over native NTFS; eleven actions each; protected data, worker zero exit, normal close/reopen | Done: four scopes/44 actions, both-layer persistence |
| HAMMER2-NAMESPACE | Same four roles, file-backed fixtures, actual caller 1300, existing official 7.3.4/matching upstream module cohort | Done: four scopes/44 actions; 6.12 default restored |
| UFS2-UNLINK-DIAGNOSIS | Exact Debian driver/layout/transport evidence to Fedora; disposable equivalent reproduction and actual daemon exit; preserved failed original | Not done: installed and unmodified upstream controls capture the same unlink EIO/daemon panic 101; agreed remedy pending |
| UFS2-REQUALIFICATION | Native plus three directory scopes; affected installed route and payload close/reopen | Held until remedial gate |

No new cipher permutations, device campaign, kernel development or fault campaign
is assigned. Existing device and other frontend/reboot receipts retain their
original narrower source identities. New affected file-container checks do not
relabel them as current-candidate device qualification.

## Current authoritative preflight

At 2026-11-28 07:22 UTC: Debian 13, Linux/x86_64,
`6.12.118+deb13-cloud-amd64`, boot
`c6e2dbbe-6fd7-4224-976d-0b8cb944230e`; login UID/GID 1300.
Passwordless `sudo -n` works. No active test controller, mapped device, loop or
test mount was observed. Current installed package is
`0.1.0+fresh20261127.e927e40`; `dpkg -V lurker` is empty.

The retained evidence disk was unmounted after a later host boot. Verified
domain attachment `/srv/build/lurker-native-fresh-20261127/debian/fixture-storage.qcow2`,
observed virtio serial `lurker-fresh-debian-`, ext4 UUID
`1f49c989-f748-4493-af93-0f0c58037595`, no holders/consumers, then mounted normally
at `/var/tmp/lurker-native-fresh-20261127-debian-storage`. No formatting occurred.
The separate 1 GiB scratch disk remains closed and untouched.

Resources: 3.8 GiB RAM, no swap; root 2.7 GiB free, `/tmp` 2 GiB tmpfs,
evidence disk about 20 GiB free. Use one Cargo worker, existing managed
Rust 1.100.0 / Python 3.15.2 and verified copied cache on evidence storage;
preserve originals and a continuous 2 GiB free-space floor.
APT refresh and full-upgrade simulation: zero upgrades, no held packages.
Both kernel cohorts remain installed; no autoremove or cohort replacement.

The current `linux_workflow.rs` matches the file at
`4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c` exactly. The correction initializes
freshly formatted NTFS roots only; ordinary open remains unchanged.
openSUSE candidate, preservation and namespace receipts were reviewed as shared
implementation references, without claiming an installed Debian pass.

## Evidence and next action

Private evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/debian/`.
Initial inventories, storage/lock checks, maintenance output and prior recipe
inspection are under `preflight/`. Coordination owner/checkpoint is the sibling
`coordination/debian.json`, with atomic claim `coordination/claims/debian`.

## NTFS installed milestone

NTFS-DEPLOY, NTFS-PRIVACY and NTFS-NAMESPACE pass within the assigned file-container
and directory-backing scope. Product source is frozen at
`6b58e2cb2f0ea7344f9ac101d691e39a7ca0ae02`; harness revisions are independently
identified by the jobs below. No product source change was necessary.

| Gate | Run | Actual result |
| --- | --- | --- |
| Workspace check/test/all three products | `20261128T072600Z-046f7650` | Passed; 199 passed, 0 failed, 15 ignored; one worker, managed Rust 1.100.0 |
| Exact-source staging and Debian native package | `20261128T072753Z-00b24c08` | Passed; current stager verifies all backend input provenance, dependencies and notices |
| Installed package, four fresh native privacy workflows, four namespace scopes | `20261128T073208Z-e86bf717` | Passed; actual UID/EUID/GID 1300, native ntfs3 plus independent NTFS superblocks; all 44 namespace actions and four zero-exit workers |
| Both-layer reopens, old-metadata preservation, installed desktop launcher | `20261128T073558Z-7055f97e` | Passed; four scopes retain all five payload hashes and namespace absence after reopening backing and plaintext; two old-fixture reopens preserve all recorded metadata/inodes/hashes; real X11 software-rendered window |

Full harness commits, in the same row order:
`6b58e2cb2f0ea7344f9ac101d691e39a7ca0ae02`,
`5c3a8ec855cc2e239e616fdef262d09277e2ce17`,
`0a4b0e44267801d0db4923e3567a09954e6740f1`,
`bf7352afabcecd8524da0f66ba58f66e914623b4`.

Package: `0.1.0+hostfinish20261128.6b58e2cb2f0e`.
Debian package SHA-256:
`e3c4bcc6601c553a7116ec007f93eafaeeb5840b3db7b6d225cc5cff7f297ff4`.
Staging archive SHA-256:
`9afb4e2a374ca32451fb6faaf9b85888afe8fda0cc01ff6149679239b3e8f859`.

| Installed component | SHA-256 |
| --- | --- |
| CLI | `541a10f8c0daf06debc81f06a6700a622d27aba2125f1a309317d6bcadfa229c` |
| Helper | `42247efaa6db594c12f67ff8f2e9d9cb19daba18688d3812033b812eae4981a7` |
| Desktop | `51cd50080880faf49568b3d7f810e8ce397d533a712048cd2750663238801c6c` |

Native-only VeraCrypt creator, gocryptfs 2.7, stable CryFS 1.0.3 and the existing
exact-source Cryptomator Linux SDK were reused through strict staging validation.
No filesystem driver/FUSE runtime was bundled. All 1,115 installed manifest files
and administrator-controlled ancestors were verified; Rust notices match the
Cargo JSON log and package source; `dpkg -V lurker` is empty. The previous e927
installer is retained, and the new installer was copied into an administrator-owned
prefix before installation. No external/public release was performed.

Four fresh AES routes (CLI LUKS1, LUKS2, privileged VeraCrypt and helper LUKS2)
each passed write/sync, normal close, reopen/verify/append/new file, normal close,
reopen/five-hash verification. Twelve privacy observations show caller 1300:1300,
root mode 0700, successful owner operations before/after **48 actual foreign
denials** (list/read/write/create), UID/EUID 65534, no effective capabilities,
and independently traversed ancestors/public control. No test-side root chmod
or chown supplied the correction. Binary keyfiles retain the approved profiles;
directory engines used generated private passphrases.

The separate disposable old-root clone deliberately sets root 0755, payload
directory 0751, page 0604 and marker 0640 as the ordinary owner, records all
ownership/modes/inodes/data, closes normally, then verifies identical inventories
on two ordinary opens. Its original ciphertext remains hash-identical. This is
preservation-only, with no privacy claim for that permissive old root.

The native inner NTFS and actual packaged gocryptfs/CryFS/Cryptomator plaintext
scopes all passed the frozen `0071bd80c7e9d45e37a163630836b78f6a0d8cf9` namespace
harness. Each protected real PDF/text payload and metadata, ran eleven actual
caller operations, exited zero and closed normally. An additional backing remount
and individual plaintext reopens verified all five hashes and absence of each
deleted namespace. Installed helper responses are strict whole-stdout JSON.

The installed desktop launcher rendered a 1280×860 X11/winit software window
with 1,125 sampled colors, no loader overrides, private authenticated display,
TCP disabled and all owned display resources reaped. Desktop storage callbacks
remain covered only by their prior default-filesystem receipts; the affected
NTFS storage frontend path is the actual installed helper. No new NTFS UI selector
or NTFS-specific desktop callback claim is made.

Limits: the assigned first-four file routes and four namespace scopes were run;
new device, password CLI, other helper-backend/cipher permutations and NTFS reboot
cases were not added. Prior device/desktop/reboot evidence retains its original
identities. The optional unprivileged VeraCrypt route is outside this candidate's
native-only packaging/assignment scope.

Decisive local receipt index: `validation/ntfs-closeout.json` under the private
evidence root. Complete native results/logs/closed fixtures and installer remain
under `/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128/`:
`package-6b58e2cb2f0e`, `install.json`, `ntfs-installed-1`,
`ntfs-installed-1-reopen`, `old-ntfs-preservation-1`, `desktop-window`,
and byte-compared `retained-jobs`. The local runner manifests/results remain in
this worktree's `target/remote-test/` by the exact IDs above.

No NTFS test mounts, mappers, loop devices or backend/display workers remain.
Before the HAMMER2 window, all terminal runner sources/results and desktop
evidence were copied off `/tmp` and compared. A retention inventory's final
GRUB read used the wrong absolute `grub-editenv` path and failed; preceding copies,
comparisons and hashes completed, and the correct installed command was then used.
The failed invocation remains in `preflight/pre-hammer2-retention.txt`.

## HAMMER2 installed milestone

HAMMER2-NAMESPACE passes. Run `20261128T073914Z-741aea2b`, harness
`24658df7787528ab954d6cf2272b0faa8892dbff`, used the same installed product bytes
above on official `7.3.4+deb13-cloud-amd64`, boot
`3856be6f-ac5c-4ed5-9040-a800297388af`. Matching retained upstream module SHA-256
is `73ecf4e8f34870e3a6254256a0d6fd79a6c1b88ba64b8487df5190b4d18621ba`;
source archive SHA-256 is
`a6364d373bf297d58d0dfc51fd1b85f676d7f68e60618f7c35ae286118e2cba4`,
upstream linux_hammer2 `09c130bf8bac021b0bb6a8ed9c9685a5bd9bbbd0`.
Both were freshly rehashed. No new driver/kernel build or patch was performed.
Native writable mount identity plus its eight-byte HAMMER2 volume magic was
verified; Debian's libblkid has no HAMMER2 probe.

Four fresh valid file-backed scopes (native LUKS2 inner, then real installed
gocryptfs/CryFS/Cryptomator over that HAMMER2 backing) each passed all eleven
namespace actions, protected PDF/text hashes and metadata, actual caller 1300,
zero worker exit and normal closes. Each ran the payload write/append/verify
cycle to provide protected data for its namespace scope. Both-layer normal
reopens then preserved all five payload hashes and namespace deletion/absence
for all four scopes. These supplement the previously completed payload matrix;
they do not repeat or relabel the full historical matrix.

`validation/hammer2-closeout.json` holds the complete current receipts and final
native inventory. Remote `hammer2-installed-1/result.json` SHA-256:
`41c66666ef622cb87433218782ba7d7726eec4cd99f5dfec56ef1143bfcd2b46`;
`hammer2-installed-1-reopen/result.json`:
`fb330c90e203cb43838b31e4284916b7f5c1bb4ba6ae0b35432de8110b3517f2`.
All test mounts, mappings, loops and backend workers are closed. The 6.12 default
and its modules were preserved; restoration to the default boot follows this
committed checkpoint.

Default 6.12 restoration was verified independently: boot
`4445b401-a9b1-4b58-876d-7c96a95b5172`, unchanged `/etc/default/grub`, empty
one-shot selection, exact package integrity and no loops/mappings. Terminal
HAMMER2 source/results were byte-compared off `/tmp` before that orderly reboot.

## UFS2 ordinary diagnostic milestone

Run `20261128T074247Z-37668a1b`, harness
`729708ba5cbbb24722b9f63f436b6460199818ba`, reproduced the installed
userspace driver's failure on a new disposable 512 MiB native UFS2 regular file,
using the same makefs geometry 32768/4096 and frozen eleven-action workload as the
failed product case. This isolates userspace behavior; the original product used
LUKS2 mapped block storage, so the transports are explicitly distinct.

Seven actions passed. Strace then records
`unlinkat(5, "child.bin", 0) = -1 EIO` before the following parent fsync.
The actual owned foreground filesystem daemon exits **101**, distinct from the
namespace worker's exit 1. Its existing Rust unwind log identifies
`rufs/src/ufs/balloc.rs:125`, assertion
`bno % bsize / fsize + nfrag <= sb.frag as u64`, with `bno=4176`, `size=32768`,
through `blk_free -> inode_free -> unlink`. This matches Fedora's independently
captured installed-driver failure. At this checkpoint the upstream comparison and
agreed remedy were pending; the subsequent local upstream control is below. No
Debian allocator correction was invented; Fedora retains shared remedy ownership.

The driver automatically unmounted the diagnostic filesystem during panic
unwind. The controller's subsequent unconditional `fusermount3 -u` returned
entry-not-found and made the job fail. The original failed result/logs remain
unchanged. An independent reconciliation confirms daemon PID absent, exact mount
absent in both native mount table and path observation, no loops/mappers, and
driver exit 101 already captured before cleanup. The controller now checks for
an existing mount first; no rerun was needed to establish these facts.

Local decisive evidence: `validation/ufs2-failure-review.txt` and
`validation/ufs2-diagnostic-reconciliation.json`. Remote diagnostic root:
`host-finish-20261128/ufs2-installed-reproduction-1` on the retained evidence disk.
The failed diagnostic image is retained with SHA-256
`5446495ce9364e62ce3accc29be369f9cb424c5d5eff5cc9951cf7c7bd538a5e`;
daemon log `c06d6e3446295779137ef87a6d1f004e5c0ca6a8a00e5feaee785256431b8e64`,
syscall log `8a569b3b08a1759f4c5a233cb171f3a6616ef697e42ba30dc1e5c045519907d7`.
The historical failed ciphertext snapshot was freshly rehashed again and remains
`3fdd8bb48892d51cba4b39c1aac8653bebc5062fca1d3196e3fc9ce1f1cad474`.
Neither original failure was repaired or used as a new qualification fixture.

UFS2-UNLINK-DIAGNOSIS is incomplete pending eligible correction/accepted limitation
disposition. UFS2-REQUALIFICATION
remains held behind that gate. Next: review and consume Fedora's named committed
remedy, validate its native Debian build, then run the four assigned product
scopes. No deep-memory inspection or kernel injection/debugging was used or is
currently queued; logs, strace and existing userspace unwind records sufficed.

The raw scoped normal-stage evidence archive is retained locally at
`validation/normal-stage-evidence.tar.gz`, SHA-256
`ae686b665a3bc55c92bbf5b5816c0038a60c231dde2c15066169b9d7fba05f7c`.
It contains receipts/logs/manifests and the desktop frame, excluding ciphertext,
credentials and build binaries; full originals remain on the evidence disk.
The gated UFS2 scope controllers are prepared in
`79b21629a6cf1402ae62527539c7ac274e38acfe`, requiring an explicit installed driver
digest, independent UFS2 version-2 superblock evidence and actual native driver
process identity. They have not been dispatched against the failing provider.

## Accounted checkpoint inventory

`validation/checkpoint-inventory.json` independently confirms default 6.12 on
boot `4445b401-a9b1-4b58-876d-7c96a95b5172`, empty one-shot GRUB selection,
unchanged default configuration, no running Lurker/backend/compiler/display
worker, no native runner lock, and no test mapper, loop or plaintext mount.
Installed package integrity is clean. The ordinary observer has UID/EUID/GID
1300 and zero effective capabilities. Root retains about 2.61 GiB free and the
evidence disk about 13.0 GiB, above the 2 GiB floor.

Intentional retained state: the identified evidence disk remains mounted; all
terminal source/jobs, package/cache, closed successful fixtures, old-metadata
clone, historical immutable failed ciphertext and new failed native UFS2 image
remain on it. The separate scratch disk is untouched/closed. The trusted
candidate installer and pre-window GRUB backups are under
`/var/lib/lurker-host-finish-20261128`. No new authorization or shutdown hook was
added. The Debian ownership claim is retained solely for safe continuation;
it does not indicate a running host job.

The host assignment is **not complete**: both UFS2 task tags require the agreed
shared remedy (or a user-accepted limitation disposition) and affected local
qualification. The next dependency is the shared remedy under the plan's
ownership rule, or explicit user authorization to transfer that ownership.
No support score changed, and no main merge, external push or public release occurred.

## Unmodified upstream comparison

After the NTFS/HAMMER2 qualification and installed-driver reproduction, the Debian
branch was clean and fresh native inventory again found no jobs, mappers, loops
or test mounts. Fedora had not published a remedy. Its upstream runner was terminal, but
its successful controller exit alone did not establish the filesystem outcome.
Debian therefore completed its own bounded upstream comparison; this neither
changes the installed driver nor develops a competing correction.

Run `20261128T075154Z-2ae0213d`, exact harness
`847f1e567f2e731df22ed099e695f93fefd982de`, used upstream
`ee5c4a447da98220a11edb69a225d51379afc4fb` from the retained source archive,
SHA-256 `b8b75a51a12f05090388f5aeff1f11b53f0482ab8299edfee7ccac40d4923243`.
All extracted source file hashes were identical before/after the build; only two
documentation symlinks were left unextracted, with their archive identities
recorded. No host patches were applied. A separate copy of the small closed
native cache was used with one Cargo worker, managed Rust 1.100.0/Python 3.15.2,
`cargo test --locked --offline -p rufs --lib` (**28 passed, 0 failed, 0 ignored**)
and release `fuse-ufs` with the upstream Linux/FUSE3 feature selection.

Unmodified binary SHA-256:
`fdc908a1557ef92577b603e3774d8730eee4c0b8f738c44ecd71a9064b844c79`.
On a separate fresh 512 MiB regular file, the same formatter, 32768/4096 layout,
UID/EUID 1300, native FUSE transport and eleven-action harness reproduce exactly
the installed-driver control's seven passed actions, `unlinkat(child.bin)` EIO
and daemon panic exit **101** at `rufs/src/ufs/balloc.rs:125`. The following parent
fsync is not reached. The worker exits 1; the daemon automatically unmounts and
is reaped. Thus this captured upstream failure does not depend on the three
Lurker host-driver patches. It does not prove a correction or postfailure data
integrity. The original encrypted product transport remains separately scoped.

The runner exits zero because diagnostic evidence was successfully captured;
the native namespace outcome is explicitly **failed**, not a product pass.
The installed driver remains hash-identical to
`afcb489fdd1e441d418883c71d5abfe45d89d1f9548a1b2fe94479375641c30d`.
Original failed images and source/cache are untouched; the new failed upstream
image is retained, SHA-256
`ebfb86c8ad1ba5734bbd5cf0bc4eb070f0d850a90b051564eb535a513b1bc88c`.

Complete source manifest, commands, actual unit counts, native failure, syscall
and panic excerpts and final native inventory are in local
`validation/ufs2-upstream-comparison.json`. Native build receipt SHA-256:
`7ddc6f184f15b888a5d126c2212495a4a6911a10b6fdbfd1055f4eae26bfa55f`;
native failure receipt:
`f0694bfcc822e58bf64ad79afd9bb20fdaaf82ba206648917980ca2d15c85863`.
Remote directories are `host-finish-20261128/ufs2-unmodified-upstream-1` and
`host-finish-20261128/ufs2-upstream-reproduction-1` on the evidence disk.

A bounded read-only upstream review found current `main` still at the exact
tested pin. The open PR 118 changes 33 files with 19,323 additions and replaces
the allocator substantially; it was not adopted as a minimal correction or
qualified route. This is not a claim that no eligible remedy can exist. API
response identities and the limited review are retained in
`validation/upstream-published-review.json`.

https://api.github.com/repos/realchonk/fuse-ufs/commits/main

https://github.com/realchonk/fuse-ufs/pull/118

The shared owner has the new decisive local evidence through `coordination/debian.json`.
Remaining: review the agreed Fedora userspace remedy, build/verify that native
prerequisite on Debian, then execute four held product namespace scopes and
their affected payload/normal-close/reopen acceptance. No kernel or deep-memory
work is required by the established failure, and none was started.

Raw comparison logs/receipts are collected locally as
`validation/ufs2-upstream-evidence.tar.gz`, SHA-256
`24efc1f07469494eff411daa7c95e51bcb0cf3df92b7a266c47f54b699e1e915`.
The terminal runner source/results were copied to `retained-jobs` on the evidence
disk and byte-compared. `validation/resume-01-terminal.txt` confirms no remaining
driver/compiler/backend worker, mapper, loop or test mount. Root has about
2.6 GiB free and the evidence disk about 12.2 GiB. The ordinary runner lock was
released; only the Debian continuation claim remains. Both UFS2 tags stay open
for the agreed correction and product requalification.

Ownership clarification was requested after the upstream comparison: continue
waiting for Fedora's committed remedy, or explicitly transfer the shared
userspace correction to this instance. The host plan states "Fedora is the shared
investigation/remedy owner" and prohibits competing patches. No correction will
be developed under a transferred role unless that authorization arrives. This
request changes no filesystem, backend, kernel boundary or validation requirement.

## Blocked execution checkpoint

The latest audit still finds no published Fedora remedy/ownership agreement and
no answer authorizing transfer of the shared repair. Fedora's branch remains
`17d82b71066b2721822a7cbba9d1e01d1078d548`, with no uncommitted repair. The
automatic request to continue does not answer the pending ownership question.
The explicit host-plan ownership rule therefore prevents developing a competing
correction, and its remedial gate prevents running the four held product scopes
against the known-failing provider. All independent Debian work is complete.

Fresh `validation/resume-02-blocked-inventory.json` confirms the same restored
6.12 boot, no live runner/driver/compiler/backend/display worker, no runner lock,
no loop/mapper/test mount and clean installed package integrity. Intentional
retained evidence and failed fixtures keep the ownership/next-action records
above. The Debian host claim can be released after this accounted inventory;
continuation must reacquire it and reconcile the host before mutation.

Execution is blocked, not complete. Resume when Fedora publishes the named agreed
userspace correction, or when the user explicitly transfers shared repair
ownership. Then validate that prerequisite on Debian and complete the four held
namespace scopes plus affected installed payload/normal-close/reopen checks.
