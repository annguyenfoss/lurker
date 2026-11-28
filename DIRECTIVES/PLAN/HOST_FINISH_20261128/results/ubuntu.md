# Ubuntu host finish — execution checkpoint

Branch: `host-finish-20261128-ubuntu`. Handoff/source baseline:
`c8148ab2010aad831da7984e3ccf965fa08d32ae` (all eleven handoffs present).
This is an incomplete execution report; no task is claimed complete.

## Current evidence and custody

Read-only SSH and sudo succeeded on Ubuntu 26.10 / x86_64, kernel
`7.3.0-11-generic`, boot `72b4ebbb-7518-481b-82d3-907835408129`.
Installed package is still `0.1.0+native20261127.e927e40`; its three product
hashes and fuse-ufs hash match the historical pair report. Initial inventory
found no Lurker job, backend, plaintext mount, mapper or loop.

Existing evidence/build disks were mounted by their recorded filesystem UUIDs,
with `nosuid,nodev`; neither was formatted. Their free space is 3,472,699,392 /
10,230,145,024 bytes. Root has approximately 5.2 GB free; RAM available is
approximately 3.6 GB, with no swap. Apt metadata refresh completed; no upgrades
are pending. Existing Rust 1.100.0 and managed Python 3.15.2 are available.

Private evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/ubuntu/`.
Initial receipts: `preflight/initial-host.txt`, `preflight/storage-locks.txt`,
`preflight/restore.py`, `preflight/restore.txt`.
The native runner lock was acquired/released for restoration; shared claim
`coordination/claims/ubuntu` remains owned by this session.

## Task-to-case ledger

| Tag | Required affected cases | State |
| --- | --- | --- |
| NTFS-CANDIDATE | Ubuntu-native CLI/helper/desktop build, full native package, trusted installation and package integrity | Pending |
| NTFS-VERIFY | Fresh AES binary-keyfile file containers: CLI LUKS1, LUKS2, privileged VeraCrypt; retained LUKS2 helper route. UID/GID1300 root0700, owner payload, UID65534 list/read/write/create denials through traversable ancestors, three normal mount/close phases. Separate deliberate old metadata preserved over ordinary opens. | Pending |
| NTFS-NAMESPACE | Native inner NTFS plus actual gocryptfs/CryFS/Cryptomator over NTFS; frozen 0071bd8 eleven-action worker, protected payload and ordinary closes/reopens | Pending |
| UFS2-UNLINK-DIAGNOSIS | Preserve failed Cryptomator/UFS2 originals, supply pinned inputs to Fedora owner, disposable equivalent upstream reproduction with actual daemon exit and syscall ordering | Pending shared diagnosis |
| UFS2-REQUALIFICATION | After agreed remedy/disposition, affected native and three directory-backing namespace paths, installed route, data integrity and ordinary close/reopen | Held on remedial gate |

NTFS cases follow the exact retained first-four reference scope. Historical
container/device/backend matrices and reboots retain their original identities;
this bounded change does not rerun all ciphers or claim a fresh device matrix.
Affected device/frontend coverage will be explicitly reconciled before closure.

## UFS2 retained facts

Historical driver is upstream fuse-ufs `ee5c4a447da98220a11edb69a225d51379afc4fb`
with the retained prerequisite patches, clean source
`51f0f3cc5c1c68b2b1e93d23cfdd6e0d720c841f`; installed executable SHA256
`78c7e182b87d1e7ad7d3ba21ad49d79444e55db70c9a740788efff57a936b7cb`.
The Cryptomator worker exit1 is established; the backing daemon's original exit
and actual failing syscall are not. No allocator diagnosis is claimed. Earlier
UFS2 normal payload and three namespace passes remain historical evidence.
Original failed snapshots are preserved; live custody verification passed: archive SHA256
`57bb7179fa819a861700b91f15e70d4234b57f7198d9925ccb0ac0c5e35c72ef`
and encrypted image SHA256
`d45dc18df873d53f0e33e20d428fa4f11ca88d20693e83f389fa1c625921836c`
match their original receipts. No original was opened, repaired or changed.
Fedora owns the shared diagnosis/remedy. No independent allocator patch or
previously cut kernel work is authorized by this checkpoint.

## Next action

Freeze and build the corrected Ubuntu candidate using the existing build cache,
then deliver and validate NTFS while the UFS2 shared investigation is pending.
No deep-memory or kernel debugging operation has been found necessary.

## Candidate milestone

Frozen product source: `33b45aa2f7967027f245da9bbeb7e2b74498c06a`.
Remote run `20261128T072646Z-c1e1bd8a` passed workspace check/test/build:
**199 passed, zero failed, 15 ignored**. It then stopped at native staging because
the reused VeraCrypt SDK envelope still named its e927 producer. No installed
package or runtime case was changed by that failed attempt.

Harness correction `5ecbf2a471` preserves the original producer envelope and
checks identical non-documentation native/build input hashes against the old
source manifest before issuing a new consumer envelope. All underlying source,
patch, dependency and ELF validation remains enforced by the unchanged stager.
Run `20261128T073130Z-1f14df9f` restages the verified original Rust binaries;
its package compression is currently live. No Rust rebuild is being repeated.

The Cryptomator SDK retains donor source
`e71db1bd6b2d76567fbf0e61cb826a88fa6df817`, archive SHA256
`2e3ea3d71652932c79c724872fdbec4680eb9440defea6c58fd1c27e39c4657a`,
and JAR SHA256
`216831ca8a3b8abadf2d5118056768423e20779ea3e788c9c68e3698dde2d65f`.
Its helper sources match this frozen tree; native package validation still must
pass here. No donor Rust executable is used.

Installed acceptance harness `81e3909` is committed, syntax checked on Ubuntu,
and awaiting the package: first-four privacy/payload cases, separate old metadata
clone, four namespace scopes with payload/absence checks after normal reopen,
and an installed desktop real-window probe. The product Rust/native/stager
sources are unchanged between the frozen product and this harness.

Additional exact UFS2 input receipts are `preflight/ufs2-inputs.json` and
`preflight/ufs2-layout.txt`. Ubuntu's balloc/ialloc source hashes match Fedora's
captured failure inputs. Fedora has reported an actual allocator assertion and
daemon exit101 on its own host; equivalent unmodified-upstream comparison and
an agreed remedial candidate remain pending. That report is not an Ubuntu
reproduction or a closed Ubuntu diagnosis.
