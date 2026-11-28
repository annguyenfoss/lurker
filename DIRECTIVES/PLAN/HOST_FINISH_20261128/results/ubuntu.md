# Ubuntu host finish — NTFS qualified; independent UFS2 repair resumed

Branch: `host-finish-20261128-ubuntu`. Handoff baseline:
`c8148ab2010aad831da7984e3ccf965fa08d32ae` (all eleven handoffs verified).
Frozen Ubuntu product: `33b45aa2f7967027f245da9bbeb7e2b74498c06a`.
No main merge, push or public release was performed. The full assignment remains
incomplete because both named UFS2 tasks remain open.

## NTFS

**Already done:** Historical Ubuntu container/device payload and normal
close/reopen/reboot qualification retains its original 678/e927 identities.
Shared create-only NTFS correction:
`4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c`. Source review confirmed that fresh
formatting calls the private-root initializer, while ordinary open does not.
The openSUSE first-four, old-open and namespace receipts were reviewed as
implementation references; they are not counted as Ubuntu installed results.

**Work completed in this run:**

| Assigned tag | Result and decisive evidence |
| --- | --- |
| NTFS-CANDIDATE | Done. Native Ubuntu Rust workspace check/test/build passed: 199 tests passed, zero failed, 15 ignored. Native package built, installed through dpkg and all 1,117 manifest entries verified against actual bytes/root ownership. CLI/helper/desktop, public launchers, private engines, source closure, notices, native dependencies and `dpkg -V` passed. |
| NTFS-VERIFY | Done within the retained first-four scope. Fresh AES binary-keyfile file containers: installed CLI LUKS1, LUKS2 and privileged VeraCrypt, plus installed LUKS2 helper. All four completed seven normal operations and three payload phases. Roots UID/GID1300 mode0700; caller list/read/write/create succeeded; actual UID/EUID65534, no capabilities, proved traversable ancestors and all four denials in each phase: 48 denials total. No harness chmod of fresh roots. Separate disposable old-root clone retained UID/GID1300, root0755, directory0750, file0640, ACL observations, recorded data and all five payload hashes over two ordinary reopens; original unchanged. This is metadata preservation, not old-root privacy. |
| NTFS-NAMESPACE | Done. Native inner NTFS3 plus actual installed gocryptfs, CryFS and Cryptomator plaintext over that NTFS3 backing: four scopes, eleven actions each, all 44 passed, actual worker exit0, protected bytes unchanged, namespace absent after normal reopen. Folder scopes also completed write/close/reopen/append/new-file/close/reopen/verify, with five payload hashes rechecked after reopening the outer backing. All closes normal. |

**Still remaining:** None for these three NTFS tags in their assigned scope.
The installed desktop launched through `/usr/bin/lurker-desktop`, with its exact
candidate digest, UID1300, winit/X11 software renderer, 1280×860 and 1,125 sampled
colors; all display children, authority, lock and socket were removed. The
installed helper performed the affected NTFS lifecycle and strict JSON requests.
This run does not claim an interactive GUI NTFS create callback: helper lifecycle
and actual installed window are separate evidence. Historical GUI callback tests
retain their original identities.

The retained first-four cases are file containers. New physical-device, other
cipher/credential permutations, an unprivileged VeraCrypt NTFS route, and a full
GUI storage matrix were not added or relabeled. Earlier device, backend and
reboot matrices remain unchanged, with their original scope and artifacts. No
new NTFS kernel driver was built; actual mounts were native `ntfs3` on
`7.3.0-11-generic`, module SHA256
`19e4a9d624944da957e00f78b5871450ff856ad07e30945d06726fbbaa3d440b`.

## Candidate and execution identities

| Item | Identity |
| --- | --- |
| Package version | `0.1.0+hostfinish20261128.33b45aa` |
| Native package SHA256 | `c8f16c73a1c3a194ffa3cabae5548be271fbf9a51bb55fbd02306ebc2c093a0a` |
| Staging archive SHA256 | `c61c369cdaa05d77dab5fc44f848896d7b274b3e82450ad8f516da672e35be3a` |
| Installed CLI SHA256 | `fd6eedbb7c51d8eb5df14aab3c57b6b78afa24d20568753ff6081b37e8581870` |
| Installed helper SHA256 | `ab6c46f2bce8a0fe951a17a8f4ac6857e47eed4a938fda8c6a9b9b6f5d757804` |
| Installed desktop SHA256 | `7f63366816001c7b6da87f78d6bb9245671b750b3799b2dfd292999f63cd6abc` |
| Rust workspace run | `20261128T072646Z-c1e1bd8a` |
| Successful native packaging run | `20261128T073130Z-1f14df9f`, harness `5ecbf2a4716fcc6e8340602fc166db9225d2a554` |
| Installed storage acceptance run | `20261128T073524Z-c49a307d`, harness `81e390931fac3f875f0124507f40af26833249af`; install/privacy/old-metadata/namespace passed |
| Installed desktop/final audit run | `20261128T073946Z-03775591`, harness `931db718ff6cc4fe921b08fa8d562ed2663337d4`; both stages passed |
| Frozen namespace probe | `0071bd80c7e9d45e37a163630836b78f6a0d8cf9`, script SHA256 `9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6` |

Rust binaries were built on Ubuntu using existing Rust/Cargo1.100.0, the existing
Cargo cache and one worker; no donor Rust package was substituted. Managed
Python3.15.2 executed host recipes. The Cryptomator SDK preserves donor source
`e71db1bd6b2d76567fbf0e61cb826a88fa6df817`, archive SHA256
`2e3ea3d71652932c79c724872fdbec4680eb9440defea6c58fd1c27e39c4657a`,
and JAR SHA256
`216831ca8a3b8abadf2d5118056768423e20779ea3e788c9c68e3698dde2d65f`.
Its exact helper sources match the frozen product. The reused native crypto SDK
preserves its e927 producer envelope; identical non-documentation source/build
inputs were checked before issuing the consumer envelope. No runtime bytes or
underlying native provenance were relabeled. Full installed engine/file hashes
are retained in `manifests/installed-package.json`.

Two failed harness attempts are preserved: initial staging rejected the stale
native SDK envelope identity after successful Rust stages; corrected restaging
reused those verified binaries without rebuilding. The first desktop probe
rejected an evidence output outside its required temporary root before launch;
only desktop and audit were rerun after correction. No failed storage test was
hidden or rerun as part of those corrections.

Private local package, 136,312,348 bytes:
`/srv/build/lurker-host-finish-20261128-ubuntu/lurker_0.1.0+hostfinish20261128.33b45aa_amd64.deb`.
Its whole-file hash was verified after collection.

## UFS2

**Already done:** Historical creation, read/write payload, normal persistence and
three namespace profiles retain their original results. Cryptomator's grouped
unlink/fsync/absence action failed with EIO and the backing daemon disappeared.
The original worker exit1 is known; its backing-daemon exit and actual failing
syscall were not captured and remain unproven locally.

**Work completed in this run:** Preserved original custody was revalidated:
archive `ufs2-failure-before-close-v2.tar`, 520,437,760 bytes, SHA256
`57bb7179fa819a861700b91f15e70d4234b57f7198d9925ccb0ac0c5e35c72ef`;
original encrypted image, 268,435,456 bytes, SHA256
`d45dc18df873d53f0e33e20d428fa4f11ca88d20693e83f389fa1c625921836c`.
Neither original was opened, repaired or changed.

Exact source/layout/transport/order inputs were published in Ubuntu's shared
status for Fedora, the shared investigation/remedy owner. Installed fuse-ufs
SHA256 is still `78c7e182b87d1e7ad7d3ba21ad49d79444e55db70c9a740788efff57a936b7cb`,
clean source `51f0f3cc5c1c68b2b1e93d23cfdd6e0d720c841f`, upstream
`ee5c4a447da98220a11edb69a225d51379afc4fb` plus retained NOREPLACE/barrier/readdir
prerequisite commits. Ubuntu balloc/ialloc source hashes match Fedora's inputs.
Original route: 256MiB LUKS2/AES container, 251,658,240-byte decrypted backing,
makefs source `607449619ef5f85b6a2b282e16182e342fdebeaa`, UFS2 little-endian,
bsize32768/fsize4096, native `fuse.ufs` mapper mount with
`default_permissions,allow_other`, login UID1300 Cryptomator FUSE-NIO plaintext,
FUSE3 3.18.3-1. Exact controller and per-action receipts preserve native →
gocryptfs → CryFS → Cryptomator ordering.

Fedora's installed-driver reproduction and completed unmodified-upstream control
were inspected directly, beyond its older coordination status. Upstream run
`20261128T073210Z-eafb50c2` uses source
`6f4f247c413339bb58edcc5d52eefdb2a2de1648`; the unmodified external driver pin is
`ee5c4a447da98220a11edb69a225d51379afc4fb`, source archive SHA256
`e1b1a38aec115fa4777d0a59d6150a64727223ded0bfaa032a9c402ee94fc7d3`,
binary SHA256
`237e0467fa4da053c721dd171b71243aee4c7e056a9b66054d6e4ed938c70f30`.

The upstream control's actual `unlinkat(5, "child.bin", 0)` returns EIO before
parent fsync; the driver exits101. Its retained log/backtrace reaches
`blk_free(bno=4176,size=32768)` and the fragment-boundary assertion at
`rufs/src/ufs/balloc.rs:125` through inode_free/unlink/FUSE dispatch. This narrows
the previous grouped-action ambiguity for that control; the probe worker's
exit1 is separately recorded. Logs and all receipt/source hashes were collected
under `dependency-observations/summary.json`.

The control is a Fedora login-user raw512MiB UFS2 regular-file FUSE mount with
32768/4096 geometry and the frozen eleven-action worker. It does not include the
historical Ubuntu privileged mapper or Cryptomator layers. It demonstrates the
same unlink/allocator failure on unmodified upstream under the stated native
control; it does not retroactively establish the original Ubuntu daemon exit,
qualify an Ubuntu installed remedy or clear the original protected-data unknown.
Fedora remains the shared remedy/disposition owner; no named candidate is yet
published. This is ordinary log and offline-backtrace inspection, with no
memory debugging or kernel operation.

**Still remaining:**

| Assigned tag | Exact outstanding dependency/work |
| --- | --- |
| UFS2-UNLINK-DIAGNOSIS | Shared unmodified-upstream failure control is now directly verified. Fedora's agreed remedy/provenance or precise disposition remains required, followed by Ubuntu verification of that named candidate. The historical Ubuntu daemon exit is unknown. No independent allocator patch will be developed. |
| UFS2-REQUALIFICATION | After that remedial gate, qualify native plus three directory-engine backing scopes, protected data, ordinary closes/reopens and installed Ubuntu paths. Remains held; no unknown cause is marked fixed. |

No deep-memory inspection, kernel injection/debugging or additional fault
campaign has been requested or found necessary. No finalized capability rating
was changed and no cut kernel route was revived. Fedora's pending dependency is
recorded in `coordination/ubuntu.json`; no user scope decision is presently needed.

## Evidence, resources and final NTFS inventory

Private evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/ubuntu/`.
Authoritative collected receipts:
`validation/validation/{first-four,old-metadata,namespace,desktop}/result.json`,
`validation/validation/audit.json`; each receipt hash was independently checked
against the audit after collection. Archive `validation-evidence.tar.gz` has 232
members, SHA256 `27b085f95cfdad10208b12a60e72229461bde31b7c3caecee115f548a781d850`.
`manifests/` records candidate, installed inventory, native producer/equivalence,
collection and local package identities. `preflight/` records both original and
final host state, maintenance and UFS2 pinned inputs. Runner manifests/results
are under this worktree's `target/remote-test/` for the four run IDs above;
complete compiler logs remain at their exact remote job paths.

Remote candidate/evidence root:
`/home/adjutant/.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage/host-finish-20261128/33b45aa2f7967027f245da9bbeb7e2b74498c06a/`.
Original UFS2 custody remains under the sibling
`mounted-namespace-0071bd8-fresh/` directory and its collected historical archive.

Ubuntu 26.10 / x86_64, boot `72b4ebbb-7518-481b-82d3-907835408129` throughout.
Apt metadata refresh found no pending upgrades. Existing qualified kernel/module
cohort was preserved. No reboot, disk formatting, hooks or authorization change.
Evidence/build ext4 disks were restored by recorded UUID with `nosuid,nodev`;
those two mounts and closed fixtures/factors/caches are intentionally retained.
No new physical device was used.

Final audit: no plaintext/backing test mounts, loop devices, crypto mappings,
backend/helper/root workers or user session records. All launched Ubuntu jobs
are terminal; native runner lock is absent. Root free5,236,695,040 bytes,
build8,484,012,032, evidence3,472,699,392; guest RAM4GiB/no swap. The shared
Ubuntu claim is released after the terminal job/resource/custody reconciliation;
closed fixtures and failure evidence retain their recorded ownership and paths.
Next action is to
review Fedora's named remedial commit/provenance, then dispatch only the affected
Ubuntu UFS2 verification, without reopening completed NTFS work.


## Blocked handoff

The same shared-remedy dependency remained after three consecutive goal turns.
The most recent audit inspected Fedora's actual committed branch head
`17d82b71066b2721822a7cbba9d1e01d1078d548`, its working tree and coordination
record, and the completed upstream-control results. No named remedial candidate
or agreed limitation disposition has been published. Both Ubuntu and Fedora's
native runner locks are absent; there is no verified live runner to wait on.
The Ubuntu worktree is clean after this report commit.

The controlling Ubuntu handoff assigns shared UFS2 diagnosis/remedy ownership to
Fedora and instructs Ubuntu to reproduce/requalify only the identified remedial
candidate. Implementing another allocator patch would conflict with that scope.
All independent assigned NTFS work is complete. Therefore the remaining two UFS2
tags are blocked on an external owner handoff, rather than treated as complete or
replaced with narrower tests.

Unblock input: a named, committed, agreed userspace remedy with source/patch pins,
build/install recipe and applicable checks/evidence, or a precise disposition
from the shared owner; a disposition changing required scope additionally needs
the user's decision. Review/cherry-pick only the required named commit, regain
exclusive Ubuntu ownership, revalidate resources/package/driver custody, then
perform the affected Ubuntu UFS2 installed verification. Preserve originals.

The final read-only reconciliation again found the expected installed package,
unchanged boot, no native runner lock, test mounts, loops, mappers or backend/root
workers. Both failed-original archive and ciphertext whole-file hashes still
match. Receipt: `checkpoints/blocked-host-custody.json`; live runner observations:
`dependency-observations/{ubuntu,fedora}-live-runner-check.json`. Evidence/build
ext4 mounts, closed NTFS fixtures, package/cache and original UFS2 failure material
remain intentionally retained. No running job was stopped or restarted.


## Independent-authority resumption

The latest complete handoff revision is
`222dab60fbf81788ef0eef709a8af50df583e4ef`. Its Ubuntu-specific authority change
`0b3827e17706b407a8ea8d77376f4bbe45c34a00` was reviewed and cherry-picked as
`c505bcb`; its plan contents match canonical. It explicitly supersedes the older
shared-owner approval restriction. The blocked handoff above is historical;
Ubuntu now performs its own bounded userspace diagnosis, repair and requalification.
No peer response or ownership transfer is required.

Fresh read-only host reconciliation found the same boot, installed NTFS product
and CLI/helper/desktop hashes, original driver/formatter identities, no active
runner/storage/backend job and approximately3.4GB available RAM, no swap,
root5.2GB/build8.4GB/evidence3.4GB free. Existing evidence/build ext4 mounts and
original failed fixtures remain owned and preserved. The completed NTFS results
are carried forward under their original product/harness identities.

Remaining ledger: reproduce the UFS2 daemon failure with exact syscall/exit/log
identity on disposable comparable native/Cryptomator paths; compare unmodified
pinned upstream; implement the confirmed eligible userspace correction; qualify
all four affected installed Ubuntu native/directory-backing namespace scopes,
five-file payloads and normal close/reopen. No kernel or memory debugging is
currently necessary. New evidence root:
`target/goal-validation/host-finish-20261128/ubuntu/ufs2-independent-20261128T081224Z/`.
