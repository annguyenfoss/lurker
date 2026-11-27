- macOS
  - ZFS
    - Completion: FINISHED
    - Completion judgement: The retained representative privacy/deletion check is complete. Its ZFS inner sample passed actual rename, unlink, rmdir, directory synchronization, normal close/reopen, deleted-name absence and selective unrelated-user denial. Original native product, directory-backing and helper qualification remains valid within its recorded scope; no ZFS engineering case remains queued.
    - Filesystem support: 4/5 (finalized; unchanged).
    - Support note: Conditional native Create + Read/Write through separately installed OpenZFSonOsX 2.4.1-p2. Qualified inner routes are Apple AES-256 images and macFUSE VeraCrypt; ZFS backing storage passed gocryptfs, CryFS and Cryptomator through their local FUSE-T FSKit plaintext transport. Sole-vdev/private-pool restrictions, driver prerequisites and the recorded frontend/source-kind boundaries apply. This is the settled capability ceiling, not work toward support 5/5.
    - Remaining works: None within the retained pair scope.
    - Complexity: None; no implementation or live verification remains.
    - Status: Selected native encrypted workflows are qualified; the representative namespace/privacy tail is closed.
    - Completed: Five packaged ZFS cells, repeated payload persistence, Apple helper controls, native feature observations, corrected normal backing cleanup and the supplemental ZFS namespace/privacy sample.
    - In progress: None.

Evidence inspected independently on 2026-11-27 at 19:02:39 UTC, for the
2026-11-28 assessment round. Paths below are relative to
`target/goal-validation/native-fresh-20261127/hosts/macos/` unless stated otherwise.

- `cases/lurker-fs-cli-3mxmsvbe/result.json` (Apple) and
  `cases/lurker-fs-cli-dxg3rlk4/result.json` (VeraCrypt) each record nine successful
  CLI actions: create plus four normal open/close cycles. Both identify native
  writable ZFS mounts and retain matching appended five-file hashes at final
  reopen. Candidate is `025f558499695a9962ff9754ee9663c0ba7bc95e`, CLI SHA-256
  `4054078be9a26388be0d5c7ccfadb9b4a3e610eefc691e40cfdbf95c4974dc54`.
- `cases/renewed-zfs-clean2-directory-zfs-fh9dcbji/receipt.json` and its three
  `gocryptfs`, `cryfs`, `cryptomator/result.json` records each contain nine passing
  actions and four payload opens with matching final hashes. The executed
  `renewed-zfs-clean2-directory-matrix.py` gates normal backing cleanup; remote
  `commands.log`, SHA-256
  `77d20600e9f80262e19ddf3ac40590417eeddc924218cac7dac78e579279db13`,
  actually records ordinary umount and pool export with exit 0. Each engine's
  remote `08-unmount.log` records a normal vault close. The private legacy pool
  uses `cachefile=none`, disabled native browsing/device publication and a
  no-index marker before encryption work.
- `cases/renewed-apple-helper-zfs-m7q_4u41/receipt.json` records 13 helper requests,
  including wrong credential, overwrite, duplicate and busy-close refusals,
  plus four writable payload opens. This verifies the helper path; explicit
  foreign-filesystem selection is not exposed by the desktop's default form.
- `validation/proof6-closeout-1/collected/proof6-closeout-2/run-result.json`,
  `cases[name=inner-zfs]`, records five successful installed-CLI actions and
  native ZFS on both opens. The executed attempt-2 controller performs the
  actual namespace operations and fsyncs, then checks absence and hashes after
  reopen. Under searchable ancestry, actual nobody RUID/EUID 4294967294 reads
  the public control, but receives permission denied for the 0600 file and
  writing inside the 0700 directory. Native fsid remains unchanged during the
  probe. The four inspected remote create/mount/close logs agree with their
  recorded hashes. The aggregate attempt failed later on an ext4 snapshot IPC
  size limit; that does not invalidate the completed ZFS sample.
- `cases/features-zfs/receipt.json` and `cases/features-zfs-clone/receipt.json`
  preserve native mode/ownership and ACL operations, journaled mount metadata,
  successful native clonefile and a snapshot retaining old bytes after overwrite.
  These are scoped native feature observations, not exhaustive certification.

The subsequent proof6 attempt-3 ENOTEMPTY is specifically gocryptfs/ext4;
attempt-5 EIO is CryFS/exFAT; attempt-6 completes Cryptomator/NTFS. The original
proof6 inputs select these three directory samples and six inner samples;
there is no unexecuted ZFS directory row in that representative tail. I inspected
these individual outcomes rather than transferring the aggregate Mac hold to
ZFS. Broader FSKit plaintext selective permissions are not proven by ZFS's
native inner denial; the observed noowners behavior and the other two pair
failures remain separately scoped. Neither is evidence of a ZFS regression or
a reason to chase a higher finalized support score.

Current source/history: `f3529d9` introduced native sole-vdev ZFS handling and
`7984df0` extended it to Apple images. Current `macos.rs`,
`macos/filesystems.rs`, `macos/zfs.rs` and `folder/macos_publication.rs` match the
qualified candidate bytes. Inspection confirms source/attachment and pool/vdev
identity checks, new-root ownership initialization, read/write import, normal
unmount/export before crypto detach and retained state on uncertain close.
Shared `folder.rs` has later BSD integration and session-snapshot changes; this
assessment does not claim a new HEAD package pass. The source snapshot and
existing unrelated dirty work are recorded privately in `source-provenance.json`.
No local invented kernel work is required for this OpenZFS route.

Fresh own SSH observation used the exclusive Mac assessment lock and read-only
commands. Buran reports macOS 27.2.1 build 26B131, Darwin 27.2.0 arm64,
OpenZFS userspace/kmod 2.4.1-p2 and unchanged boot seconds 1795714904. There are
no imported pools, Lurker/ZFS mounts or identified encryption/qualification
workers. The ZFS proof image has no lsof holder; runtime directories contain
only lock/metadata files. Installed CLI, helper and desktop hashes still match
the frozen package. Eight inspected remote receipts match their local archived
bytes, including the two ZFS inner, ZFS directory and ZFS helper receipts.

Limits: no new tests, builds, mounts, host changes or reboot were performed.
Buran reboot persistence stays deliberately unexercised. Prior Spotlight-held
ZFS fixture recovery included force detach and remains a failed-cleanup record;
only the fresh normally closed/exported replacement is accepted. The privacy
sample covers Apple/ZFS inner storage, with original directory lifecycle
results retained under their own identity; it is not a new all-engine privacy,
physical-ZFS or GUI filesystem-selector qualification. No wider matrix repeat
or feature expansion is retained for this pair.

Private assessment and raw observations:
`target/goal-validation/pair-progress-20261128/macos/zfs/assessment.json`,
`ssh-observation.json`, `ssh-zfs-raw-logs.json`, `receipt-comparison.json` and
`source-provenance.json` in the same private directory.
