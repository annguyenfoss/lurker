- Ubuntu
  - UFS2
    - **Completion: 3/5**
    - **Completion judgement:** Substantial driver diagnosis and affected qualification remain. Creation, ordinary payload persistence and three namespace profiles have real positive receipts, but Cryptomator's ordinary unlink failed and the backing daemon disappeared. Neither a confirmed cause nor a qualified remedy exists; this is engineering work, not report consolidation.
    - **Filesystem support: 3/5** — immutable finalized score from `LAST_STATUS_BEFORE_GOL_CRASH.md`. The selected route uses a separately installed FUSE-UFS prerequisite; its earlier Create + Read/Write/persistence results coexist with the unresolved deletion limitation. Native Linux UFS2 writes are not an alternative qualified route.
    - **Remaining works:**
      - **UFS2-UNLINK-DIAGNOSIS:** Establish the actual backing-daemon failure and its relationship to the Cryptomator unlink, preserving the failed original. Select an eligible remedy or document the precise retained limitation; the allocator hypothesis alone cannot close this item.
      - **UFS2-REQUALIFICATION:** After that disposition, complete focused Ubuntu verification of the affected product/backing paths, deletion, protected-data integrity, ordinary close and reopen. Keep the existing successful methods and original artifact identities scoped; integrate any required prerequisite/product correction before closing qualification.
    - **Complexity:**
      - **UFS2-UNLINK-DIAGNOSIS — High:** The failing action crossed Cryptomator, FUSE and UFS allocation paths, while the backing daemon's actual exit and stack were lost. Source/layout comparison and bounded evidence from disposable fixtures are needed before attributing the fault or choosing a remedy.
      - **UFS2-REQUALIFICATION — Medium:** Existing native creation, package, payload, reboot and normal-close infrastructure can be reused. The affected installed workflow still needs actual execution against any changed prerequisite/artifact; a primitive driver control or another distribution's passing layout is insufficient.

## Independent evidence

Assessed code baseline: `25d480a92052551cc7b61a7ca9bef9417a4af684`.
Fresh read-only SSH observations: **2026-11-27 18:58:10–19:00:33 UTC**, inventory
destination `adjutant@ubuntu-core-01`, using the Ubuntu-specific SSH lock.
Private observation files are under
`target/goal-validation/pair-progress-20261128/ubuntu/ufs2/`.

- **Current host/artifact:** Ubuntu 26.10, kernel `7.3.0-11-generic`, boot
  `83796410-96aa-48a2-a37c-1d161b3e6848`; installed package
  `0.1.0+native20261127.e927e40`. CLI/helper SHA-256 values are respectively
  `f2b2503089acd384ceb3d8c4793e8f60829a35944e0bd2bd915cb8304a80116a` and
  `49d0e3e04bdf85ab9ec2c5e2643d25cfaaba636055236a36745c2a1f52efe460`.
  This is distinct from the original `67894f6` payload/reboot candidate.
- **Backing prerequisite:** Fresh hashes still match the failing cohort:
  `/usr/local/bin/fuse-ufs` is
  `78c7e182b87d1e7ad7d3ba21ad49d79444e55db70c9a740788efff57a936b7cb`;
  `makefs-freebsd` is
  `1aca69ac4434b9433d9d3a0bc8b180e097fa8ba3957bb579734c067f52b09c37`.
  The retained remote driver checkout
  `/home/adjutant/.cache/lurker/native-fresh-20261127-ubuntu/fuse-ufs`
  is clean at `51f0f3cc5c1c68b2b1e93d23cfdd6e0d720c841f`: upstream
  `ee5c4a447da98220a11edb69a225d51379afc4fb` plus NOREPLACE, backing-barrier and READDIR-continuation commits.
- **Actual failure:** Under local evidence root
  `target/goal-validation/native-fresh-20261127/hosts/ubuntu/build/mounted-namespace-0071bd8/`,
  `final-receipts/mounted-namespace-0071bd8-fresh/receipts/ufs2-cryptomator.json`
  hashes to
  `3a47accff86c7a346b66cbf544ae342c5635dd5a1073e51f3d7e0ad8361fb062`.
  Its freshly read remote counterpart matches. Actual UID/EUID 1300 passed seven
  actions, including file/directory renames and a cross-parent move, then
  `unlink-child.bin` returned EIO 5. Worker 10824 exited 1, native wait status 256;
  this was a terminal failure, not a timed-out worker. The raw
  `logs/ufs2-cryptomator.log` confirms eight attempted actions.
- **Identities and control scope:** The executing controller
  `run-fresh-namespace.py` and its retained remote manifest bind this to installed
  `e927e40`, probe SHA-256
  `9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6`,
  native mount 119 (`fuse.ufs`, exact LUKS2 mapper) and inner mount 221
  (`fuse.fuse-nio-adapter`). Independent `blkid` output records VERSION=2,
  little-endian UFS. The 256 MiB container exposes a 240 MiB decrypted backing;
  product source fixes its formatter geometry at block 32768/fragment 4096.
  The three sibling receipts `ufs2-native-luks.json`, `ufs2-gocryptfs.json` and
  `ufs2-cryfs.json` each pass eleven actions with worker exit 0 and five protected
  files unchanged. The controller's stale per-case `running` label does not
  override the failed receipt, terminal controller or current process inventory.
- **Cause remains unconfirmed:** Fresh source inspection finds unlink →
  `inode_free` → `blk_free` and the suspect fragment/byte arithmetic assertion
  in `rufs/src/ufs/balloc.rs`. Its SHA-256 is
  `917fc29e0abb2c761e90877978c06e65b1f6c46671bee13f95a4f3a084e89c53`;
  `ialloc.rs` is
  `ff4d0790469fd1a5ebc18fe78019f08c4a6fa3678f4d1758297ddbd91a7d0161`.
  These match the files discussed in the source-only diagnosis, but no captured
  daemon exit/assertion/backtrace links that assertion to Ubuntu's failure.
  The retained journal has no confirming panic/stack. Commit `c566e3b` adds a
  diagnosis document, not a fix. The baseline's later `linux_workflow.rs`
  change concerns NTFS initialization; the UFS2 formatter/mount path is unchanged
  from `e927e40`. No relevant dirty Linux workflow/folder change was observed.

## Completed scope and custody

The actual `cases/final678-ufs2-containers.json`, `device/inner.json` and three
physical folder `result.json` receipts show six container/backing and six device/
backing payload lifecycles at `67894f6`: LUKS2, LUKS1, VeraCrypt, gocryptfs, CryFS
and Cryptomator. Their final hashes match appended hashes. The installed
`validation/reboot-cohorts/05-ufs2/manifest.json` records six mounted fixtures
before the ordinary reboot and six verified mounts afterward, without failures.
These are earlier scoped successes, not proof of the later failing deletion.

The failed state was preserved before cleanup. Under the namespace evidence root,
`offhost-freeze-verification.json` records the 520,437,760-byte
`ufs2-failure-before-close-v2.tar`, SHA-256
`57bb7179fa819a861700b91f15e70d4234b57f7198d9925ccb0ac0c5e35c72ef`,
with matching full copied-member hashes. Fresh local whole-archive hashing also
matches. This preserves stable bytes after the backing daemon vanished; it does not prove post-failure payload integrity.
`normal-close-ufs2.json` records installed-helper success and natural disappearance
of the identified inner supervisor/JVM. `normal-close-ufs2-outer.json` records
ordinary outer unmount and source-addressed CLI closure, both exit 0. Freshly read
`normal-source-addressed-close.stdout` confirms closure of that exact mapper.
No force, repair or daemon restart becomes a success claim here.

## Active/stopped state and limits

**No active UFS2 job or retained mounted session.** Fresh `/proc` observation,
root-scoped `pgrep -x fuse-ufs`, mountinfo, `dmsetup ls`, loop inventory and session
directory inventory find no relevant backend, plaintext mount, mapper, loop or
session directory. Only the retained ext4 work/evidence disks remain mounted;
the closed 256 MiB failed vault remains present. All four UFS2 profiles remain
quarantined, including the three scoped namespace passes.

This assessment ran no tests, builds, mounts, cleanup or host changes. It read
representative original lifecycle/reboot receipts and the material later failure,
custody and close evidence, rather than claiming to reexecute all historical
frontend/credential cases. Earlier successful fixture retention is incomplete;
this review did not independently inventory every historical console log or
reopen reclaimed images. That limit does not establish a new failure. The actual
backing-daemon PID/birth/exit/backtrace and post-failure protected hashes remain unproven. Arch/Gentoo's positive layouts do
not clear Ubuntu; no new openSUSE reproduction is asserted. No speculative kernel
repair or cut experimental route is included in the remaining work.
