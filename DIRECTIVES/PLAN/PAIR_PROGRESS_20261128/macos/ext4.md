- macOS
  - ext4
    - **Completion:** 4/5
    - **Completion judgement:** Existing encrypted-image, directory-payload and helper qualification is retained. The new inner-filesystem namespace/deleted-absence sample passed, but the separate gocryptfs-on-ext4 plaintext rmdir failure still needs a bounded technical disposition and targeted verification. This is more than documentation, without requiring another full matrix or a new filesystem implementation.
    - **Filesystem support:** 4/5, immutable finalized score.
    - **Remaining works:**
      - **EXT4-GOCRYPTFS-RMDIR:** Attribute the observed empty-directory ENOTEMPTY using an equivalent pinned upstream/native-driver control; resolve any eligible application integration fault or document the demonstrated configuration/workload limitation. Verify the resulting supported boundary with a focused namespace, normal-close, reopen and deleted-name-absence case. Preserve existing ciphertext and the failed evidence; blanket AppleDouble removal is not a demonstrated repair.
    - **Complexity:**
      - **EXT4-GOCRYPTFS-RMDIR — Medium:** A small reproducible operation and retained fixture localize the issue, but gocryptfs, the Darwin transport and the macFUSE ext4 backing all participate. AppleDouble correlation alone cannot identify which layer needs a fix or justify closing the failure as an upstream limitation.

Evidence was independently reviewed against source baseline
`25d480a92052551cc7b61a7ca9bef9417a4af684`. Fresh read-only SSH observation was
`2026-11-27T19:01:24Z` on `adjutant@buran`: macOS 27.2.1 build 26B131,
Darwin 27.2.0 arm64, boot epoch 1795714904 unchanged. No tests, builds, mounts,
host changes or reboot were performed for this assessment.

The following paths are relative to the local evidence root
`target/goal-validation/native-fresh-20261127/hosts/macos/`; proof6 remote
originals are under `/tmp/lurker-native-fresh-20261127-macos/`.

- `cases/lurker-fs-cli-2b7gg4pu/result.json` and
  `cases/lurker-fs-cli-zek9be0x/result.json` contain the actual Apple/ext4 and
  VeraCrypt/ext4 nine-action lifecycles. Both record create, four writable opens,
  normal closes, downloaded-payload hashes, append/second-file verification and
  no remaining mount. `cases/renewed-directory-ext4-hhpc7p9h/receipt.json`
  separately records all three directory engines' successful payload lifecycles
  on native macFUSE ext4, including normal backing close/reopen. These are frozen
  `025f558499695a9962ff9754ee9663c0ba7bc95e` results, not current-HEAD tests.
- `cases/renewed-apple-helper-ext4-8z459cch/receipt.json` passed 13 actual helper
  requests and four payload phases, including credential, overwrite, duplicate
  and busy-close refusals. `validation/renewed-package-evidence/result.json`
  records the exact package's 280 conformance checks. The broader six default
  desktop callbacks remain their original default-filesystem scope; they do not
  establish a new ext4 desktop selector.
- `validation/proof6-closeout-1/collected/proof6-closeout-2/run-result.json`
  contains six completed inner samples before the later manifest IPC-size
  failure. Its `inner-ext4` case has correlated native session/ext4-superblock
  identity, actual rename/unlink/rmdir, two normal closes, reopened canary hashes
  and `deleted_names_absent: true`. Its scoped pass survives the aggregate
  failure; the following unfinished backing case is not a pass.
- `validation/proof6-closeout-1/collected/proof6-closeout-3/run-result.json`,
  `run-controller.log`, `gocryptfs-rmdir-inspection.json` and
  `gocryptfs-rmdir-normal-close.json` show successful gocryptfs create/mount,
  then ENOTEMPTY66 on plaintext `Lurker namespace proof/remove-me`.
  The inspected plaintext directory contained only dot entries; retained
  ciphertext included `._gocryptfs.diriv` companions. CLI plaintext close and
  exact backing unmount both exited zero, the driver exited, and all 679 old
  ciphertext files were preserved. That safe close does not complete the failed
  namespace/reopen case. No matched unmodified-upstream attribution was located
  in this bounded evidence set.
- Fresh SSH reread those raw results and cleanup records; remote/local hashes
  matched for attempts 2, 3, 5 and 6 and the final inventory. Attempt 3 result
  SHA-256 is `f717ca8cfd2f3312dd850591549e228c16ea6ebeae99c2875e59544f5040131e`.
  The current qualification installation's CLI remains
  `4054078be9a26388be0d5c7ccfadb9b4a3e610eefc691e40cfdbf95c4974dc54`,
  helper `8f3e15db8c8772e93fba8e2bc8dc9c05e2ac123ac8cce8238bae6cc253199204`,
  and packaged gocryptfs
  `a41e5a377a8ba31d3f1c1809b160a838ed3ffa7b7406561f868592fce2d2c578`.
  Its provenance retains gocryptfs 2.7.0 commit
  `756cd453d7afe69fd2a00a7592fd2d9869a6f756`, Go-FUSE
  `2d50fff207d78c197869fa492eff3a79bc1d8408` and the Darwin FUSE-T patch.

Completed scope includes the existing fixed-profile Apple/VeraCrypt ext4 create
and read/write persistence routes, native macFUSE directory-payload routes,
helper/package qualification, and the newer inner ext4 namespace/deletion proof.
The preferred inner adapter uses host e2fsprogs/fuse-ext2 through local FUSE-T
FSKit. Directory backing uses separately installed native macFUSE fuse-ext2
revision `ae35afb9ab08d87c66c1e021df792b3a7c4308b0` with the documented xattr
callback shim; the FSKit backing's atomic-publication limitation is retained.
These prerequisites are not bundled filesystem drivers.

Source/history inspection covered `crates/lurker-core/src/macos.rs`,
`macos/filesystems.rs`, `folder.rs`, `scripts/build-folder-backends.py`,
`native/macos/gocryptfs-fuse-t.patch` and the ext4 macFUSE shim/notes. Commits
`7984df0`, `a540fcc`, `4efd9de` and `3ad8c32` explain the native Apple adapter,
alternative backing and packaged transport. The ext4 adapters and those two
patches have no source delta from the tested `025f558` candidate. Later shared
folder/build history includes BSD integration and managed-close work; it does
not supply an ext4 rmdir repair. No pair-relevant dirty source was present.
Documentation commits arriving during this assessment do not change that source
comparison. The documented Darwin linker procedure and later LKL experiments
are not prerequisites for these existing ext4 routes or retained ext4 work.

Permission observations are route-specific limitations, not a task to raise
support to 5/5. The inner ext4 FSKit `noowners` mount let the actual foreign UID
read a 0600 file and write inside a 0700 directory under searchable test ancestry;
host DAC controls passed. Private test ancestry denied access, but that is not a
demonstrated product-enforced boundary. In contrast, the macFUSE ext4 backing
passed selective foreign-file/read and directory/write denial and its own
namespace probe. Current `start_driver` explicitly selects `backend=fskit`;
an Apple hdiutil ownership-policy change is not evidence of a repair to this
separately mounted ext4 layer. No new ownership-policy engineering is inferred
solely from the fixed support ceiling.

The attempt-5 CryFS/exFAT EIO belongs to another backing filesystem; attempt-6
Cryptomator/NTFS namespace/reopen success does not qualify gocryptfs/ext4. ZFS's
successful inner namespace and selective denial are also independent. None is
used to blanket-hold or blanket-pass this pair.

Actual state: no pair job is active or queued. Fresh process/mount observation
found no proof6/Lurker encryption or directory-engine workers and no scoped
mounts. Fresh `lsof` found no holders of the attempt-2 ext4 image or attempt-3
ext4 clone. The stale per-case `running` label is superseded by the recorded
failure, exact normal-close receipt and current absence. Ordinary system FSKit
services remain; they are not active qualification jobs.

Limits: this was evidence review, not a fresh functional replay or exhaustive
cache search. Buran reboot and new physical ext4 qualification remain
unexercised, with no reboot task retained. Earlier hardware/default desktop
proof keeps its original scope. There is no evidence here of ext4 journal-replay,
ACL or exhaustive feature qualification. Private raw SSH output, receipt/source
summaries and the required assessment JSON are under
`target/goal-validation/pair-progress-20261128/macos/ext4/`.
