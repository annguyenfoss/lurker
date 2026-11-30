- FreeBSD
  - ext4
    - **Completion:** 3/5
    - **Completion judgement:** Installed native and directory lifecycles already pass, but real Cryptomator admission and its delivery checks remain substantial. The failed broader shutdown also left an actual GELI/ext4 read/write recovery failure. Prepared binaries and fake-resource controls do not close either engineering gate.
    - **Filesystem support:** 4/5, the immutable finalized score.
    - **Support note:** Existing GELI/VeraCrypt inner-filesystem and PEFS/gocryptfs/CryFS backing routes provide Create + Read/Write through native ext2fs and installed e2fsprogs. Retain the finalized shutdown/backend limitations; native LUKS1/LUKS2 absence is a settled route restriction, not another implementation task.
    - **Remaining works:**
      - **FREEBSD-CRYPTOMATOR-EXT4:** Complete the shared real native pilot, managed close/busy retry and ordinary support admission, then qualify the actual Cryptomator workflow with ext4 backing. Refresh resource admission first; RAM maintenance is complete, while root/tmp headroom remains narrow.
      - **EXT4-SHUTDOWN:** Finish the retained broader shutdown qualification, including the GELI/ext4 writable reopen failure and its three blocked directory backings. Establish a safe outcome using eligible application integration or established configuration; preserve the original failed fixture and keep manual repair/recovery separate from an ordinary persistence pass.
      - **EXT4-DELIVERY:** After those changes, complete the affected method, canonical package and CLI/helper/desktop qualification. Preserve existing successful package/frontend results under their original identities rather than repeating them solely for missing supplemental proof.
    - **Complexity:**
      - **FREEBSD-CRYPTOMATOR-EXT4 — High:** Native Java/FUSE/provider lifecycle, authenticated close authority, core admission and real ext4 backing still have to work together; existing controls use fake resources or compile/list only.
      - **EXT4-SHUTDOWN — High:** The broad cohort stalled and ext4 subsequently refused a writable mount. Cause and safe shutdown ordering require investigation beyond the unrelated small-cohort success; no invented kernel repair is authorized.
      - **EXT4-DELIVERY — Medium:** Existing packaging and frontend machinery is established, but changed backend/lifecycle behavior needs a frozen candidate and coordinated native replay.

Evidence and completed scope

The product-source baseline is `25d480a92052551cc7b61a7ca9bef9417a4af684`.
Later HEADs inspected during this assessment add assessment documentation only.
Private observations and source hashes are under
`target/goal-validation/pair-progress-20261128/freebsd/ext4/`.
For the references below, `F` means
`target/goal-validation/native-fresh-20261127/hosts/freebsd/`, and `R` means
`/srv/lurker-fresh-20261127/` on `adjutant@freebsd-core-01`.

- **Installed ext4 methods:** `F/cases/container-final-expanded-d601bc5.json`
  contains five successful ext4 rows: GELI/VeraCrypt files and
  PEFS/gocryptfs/CryFS directories on file-backed ext4. All have matching
  append/final five-file hashes and closed mounts. `F/device/final-direct-d601bc5.json`
  additionally records GELI `/dev/vtbd3p1` and VeraCrypt `/dev/vtbd3p8`, each with
  three native `ext2fs rw` mount observations and normal closes. Fresh SSH reads
  independently matched the two file receipts (`d74739e6…`, `3c92c8b6…`) and both
  device receipts; the raw final-close logs report successful native closure.
  `R/device-final-directories.json` also contains all three passing directory
  methods on physical GELI/ext4, with matching final hashes and no remaining mount.
- **Harness and caller scope:** The executed final harness remains at
  `/usr/local/libexec/lurker-native-fresh-20261127-final-scripts/test-filesystem-cli.py`,
  SHA-256 `336d75d8dcc7c18b599bf8311feb022a8adc0eabf46a5ab2578a8c858d43221d`.
  Its mounted payload phases verify and append actual bytes. The direct and PEFS
  historical full-payload writer was root; gocryptfs/CryFS used the login user.
  `F/validation/recovery-preserved-receipts/reboot-final-state-v2.json` separately
  records successful actual UID 1300 write/fsync/read and UID 65534 denial for
  both ext4 device methods and all three directory backings. Ownership metadata
  is not substituted for those caller controls. Native mode/owner mutation passed;
  additional ACL mutation returned unsupported. Journal replay was not qualified.
- **Actual shutdown failure:** I inspected the raw console image in
  `F/validation/shutdown-observation-20261127T010848Z/console.png`: after buffer
  synchronization, the physical VeraCrypt/ZFS pool reports unrecoverable I/O and
  suspension. This is the stalled 33-fixture cohort, not proof of its exact cause.
  `R/logs/recovery-00-mount.log` freshly reads `Operation not permitted` for
  `/dev/vtbd3p1.eli`. The matching retained diagnosis
  `F/validation/recovery-complete-receipts/logs/recovery-ext4-readonly-diagnosis.json`
  records unclean ext4, inode-bitmap/free-inode-count errors and `e2fsck -n` exit 4;
  every repair was declined. The separate read-only diagnostic recovered the
  five payload hashes and caller nonce, then closed normally. It is neither
  writable recovery nor an ordinary reboot pass.
- **Successful reboot boundary:** Raw
  `F/validation/service-reboot-console.log` shows directory close, outer native
  close and `Rebooting`. Its result identifies only one explicitly configured
  gocryptfs-on-VeraCrypt/ZFS cohort. It supplies no ext4 reboot clearance and does
  not supersede the broader failure. The opt-in service activation was removed.
- **Cryptomator progress and current source:** Commits `a5be4e1` and `60871d5`
  add managed-close integration and the opt-in real pilot. Current
  `folder.rs`, `model.rs` and `scripts/build-cryptomator.py` still exclude ordinary
  FreeBSD Cryptomator admission/building. The remote raw workspace log matches
  SHA-256 `a99ddf93…` and the 173/0/14 receipt; raw Java/Rust interoperability
  `e33e37eb…` explicitly labels all four cases fake-only and labels sticky-case
  manual cleanup separately. The real controller binary remains `79ceaf5d…`,
  helper JAR `216831ca…`; the compile log and ignored-test listing show successful
  compilation/listing only. `R/cryptomator-real-pilot-v1` is absent. The pilot
  has not run, on ext4 or any other backing. Uncommitted FreeBSD LKL guardian work
  concerns the separate Btrfs/XFS route and supplies no ext4 qualification.
- **Delivery identity:** The actual root-owned installed CLI/helper/desktop
  hashes freshly match `7844aaf6…`, `38c4682c…`, `400bb6e3…`, respectively, from
  package `1c953abd…`, source `d601bc5c4d2af95ecf24145829d7c282a8284791`.
  `F/validation/package-host-fuse-install-cycle-d601bc5.json` records successful
  install/remove/reinstall. Existing GUI callback and helper receipts retain
  their native UFS2/physical-source scope; they are not a mounted Cryptomator pass.

Active/stopped state and limits

Fresh locked, bounded SSH observations at `2026-11-27T19:02:43Z` confirm
15.1-RELEASE-p7 kernel/userland, boot `1795775080.353206`, 8,541,143,040 bytes
physical RAM, loaded FUSE and `vfs.usermount=1`. Free+inactive memory exceeds the
old pilot floor; root/tmp have approximately 2.187 GB free, only about 40 MB above
the separate 2 GiB floor. No matching Java/Cargo/LKL/encryption worker, test mount
or md device is active; `/var/run/lurker-bsd` is empty. The shutdown service files
are absent. Retained engineering is unstarted, not a live job.

This assessment ran no tests, builds, backend probes, storage operations or host
changes. Encrypted directories were not reopened; their copied receipts and
external raw close logs were inspected instead. The first read guessed the
local collector's `build/` prefix on the guest; actual root-level artifact paths
were then resolved and read. One read-only collection script had a syntax error
before observation and is retained beside its corrected result. No absence of
supplemental namespace evidence creates new work. Settled unavailable methods
and cut kernel proposals remain excluded.
