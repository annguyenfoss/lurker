# openSUSE → Btrfs independent assessment

- openSUSE
  - Btrfs
    - Completion: **4/5**
    - Completion judgement: Ordinary product, persistence and representative permission work is complete. Four retained mounted namespace scopes still need actual execution and closeout. This is minor qualification work, so the pair is neither documentation-only 5/5 nor FINISHED.
    - Filesystem support: **4/5**, copied unchanged from `LAST_STATUS_BEFORE_GOL_CRASH.md`; this assessment does not recalculate that finalized capability score.
    - Remaining works:
      - **BTRFS-NAMESPACE:** Run the existing eleven-action namespace supplement as UID 1300 on one normally opened native Btrfs product mount and on gocryptfs, CryFS and Cryptomator plaintext mounts backed by Btrfs. Bind native identities, preserve protected bytes/metadata, confirm worker exit zero and normal closes, then consolidate the four receipts. Existing representative foreign-user denial remains credited.
    - Complexity:
      - **BTRFS-NAMESPACE — Low:** Four bounded sessions use an already qualified filesystem, existing product routes and the committed shared harness. No Btrfs implementation repair, new prerequisite, full matrix repeat or reboot is identified. A newly observed failure would require separate attribution.

Assessment observed **2026-11-27 18:58–18:59 UTC**. Reviewed source HEAD:
`c3c8e926be1e3916569a7b6a246077234225c8d1` (the documentation-round parent is
`25d480a92052551cc7b61a7ca9bef9417a4af684`). No builds, tests, mounts, cleanup or
host changes were performed for this assessment.

## Independently inspected evidence

Private evidence below is rooted at
`target/goal-validation/native-fresh-20261127/hosts/opensuse/`.

- `cases/final-576-matrix.json`: all six Btrfs rows passed under source
  `576505d554d798422840a06322dfa93b899365bc`, CLI SHA-256
  `a826beadecc8fa603b2853810f548707110eb1d67caa04bc75995b47b5327127`.
  LUKS2/LUKS1/VeraCrypt are inner-filesystem rows; gocryptfs/CryFS/Cryptomator
  use Btrfs backing. The individual operation receipts contain successful
  create, three opens, three normal closes and final appended payload hashes.
  Native inner mounts show `btrfs`, `rw`, `compress=zstd:3` and private caller
  roots. Directory plaintext mounts identify their actual FUSE engines.
- `device/final-device-576.json`: three Btrfs device-inner rows and three
  directory-engine rows on the native Btrfs partition backing passed. These
  retain their original 576 source and scratch-device scope, not current HEAD.
- `validation/final-helper-file-678.json`,
  `validation/final-helper-physical-678.json`,
  `validation/final-reboot-six-678.json` and
  `validation/final-reboot-physical-678.json` retain the 678 helper/keyfile,
  normal-reboot and normal-close results. The retained LUKS2/Btrfs reboot
  fixture verified its five hashes and accepted the fsynced post-reboot marker.
  Fresh root-key SSH read its actual `luks-7-unmount.json`, a successful normal
  filesystem unmount and mapper close.
- `build/ntfs-root-candidate-1/positive3-kernel-result.json`: the retained
  LUKS2/Btrfs helper sample passed with actual owner UID 1300, root 0700,
  owner list/read/write/create before and after the foreign probe, unchanged
  appended payload/ordinary-reboot marker, and normal close. Fresh SSH read
  the actual `runtime-positive3-kernel/luks-btrfs-retained-foreign-retained-reopen.stdout`:
  UID/EUID 65534, only group 65534, zero effective capabilities, successful
  ancestor traversal/public control, then EACCES for list/read/write/create.
  Its SHA-256 is
  `070d51786bb9f5e642b4f2fbed27710ee386c63e78d84cb2823d2edd0641cfc7`.
  Remote aggregate SHA-256
  `53c42734db52bc2e494a142e5fdb1815456d702b2cb854d7857ab7513eb935b2`
  matches the local retained receipt. This is a Btrfs permission pass despite
  being stored within the shared NTFS candidate's evidence tree.
- `build/unprivileged-e927/native-receipts/workspace/healthy-e927-v2/result.json`
  contains four successful Btrfs Serpent/Twofish password/keyfile file routes;
  `workspace/strict-helper/result.json` contains both Btrfs helper credential
  routes. `workspace/encrypted-fs5-e927/btrfs/result.json` records the deliberately
  injected FLUSH EIO: two explicit `ok:false` refusals retained the encrypted
  image/session; subsequent test-only manual recovery is clearly separate.
  Fresh SSH confirms these retained result identities, including fault receipt
  SHA-256 `4bfe613a72cfaeff12ff4050a7a1ca0ca4f8105734df57cf0ba1f5f92425c0f4`.
  This is expected failure handling, not an unresolved ordinary-close defect.
- `cases/filesystem-feature-observations.json` records the original native
  ACL/chmod/chown and reflink success; journaling was explicitly not applicable
  to the CoW observation. It is a native feature control, not a product cell.

## Why namespace work remains

`LINUX_NAMESPACE_FOLLOWUP.md` explicitly retained one native plus three directory
scopes per backing filesystem because the original payload harness does not
exercise plaintext rename/unlink/rmdir. Inspection of
`scripts/test-filesystem-cli.py` and `scripts/test-mounted-payload.py` agrees;
creation/append/persistence does not supply those missing actions.

The freshly read remote namespace aggregate is
`/var/lib/lurker-native-fresh-20261127-data/ntfs-root-candidate-1-20261127/namespace-ntfs-v1/result.json`,
SHA-256 `cb980f7ccadc178df961012fc198e738e52079841ed13b6c32caf2f1bddc4910`.
Its four actual scopes are native NTFS and the three engines **on NTFS**.
The executed plan explicitly limits it to those scopes. Neither those 44 actions
nor the Btrfs foreign-access sample executes the retained Btrfs namespace task.
This is an explicitly retained, unexecuted supplement, not a new task inferred
only from an absent old log.

Current Btrfs implementation still initializes only a new root with
`mkfs.btrfs --rootdir` and mounts with `compress=zstd` in
`crates/lurker-core/src/linux_workflow.rs`; the userspace route sets the same
compression in `userspace.rs`. The latter is unchanged from e927. The current
Linux workflow diff since e927 is the NTFS-only initialization correction
`4cdd3e6`; it does not change Btrfs. New managed-folder code since e927 is
FreeBSD-gated; the Linux observation wrapper retains its old behavior. No dirty
Btrfs workflow/harness changes were present. The existing namespace worker-exit
contract is commit `0071bd80c7e9d45e37a163630836b78f6a0d8cf9`, script SHA-256
`9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6`.

## Actual host and job state

Each bounded SSH observation held
`/tmp/lurker-pair-assessment-opensuse-ssh.lock`. Fresh user and root-key reads
confirm Leap 16.1, packaged kernel `7.3.6-lp160.4.gf857b30-default`, boot
`4f2b5d8f-8d91-4705-8dfb-b7776e3ba4ab`, and
`btrfsprogs-6.14-160100.2.2.x86_64`. Installed RPM remains
`lurker-0.1.0.20261127.3.e927e40-1.x86_64`; observed CLI/helper/FS5 hashes match
the original e927 identities. The separate tested candidate is not an installed
current-HEAD package.

No matching Lurker, crypto, filesystem-engine or build process appeared in the
fresh process observation; no `lurker_*` mapper, scoped user-runtime JSON
session, or owned plaintext test mount was found. Persistent utility/cache and
fixture-store binds remain. **Active jobs: none observed.** The namespace task
is retained and unstarted, not a currently running job or a product deadlock.

## Limits

Only existing evidence and read-only host metadata were assessed. Raw remote
create/normal-close logs were sampled for the native Btrfs fixture; JSON rows,
helper/reboot replies and material failure/permission receipts were inspected
separately. This does not claim a reread of every historical log or a new test
of current HEAD. The namespace search was bounded to known fresh-round roots;
old inaccessible or relocated receipts alone do not reopen completed scope.
The fixed support 4/5 is preserved without inventing an additional Btrfs
capability limitation from unfinished test coverage.

Own raw SSH output, exact local evidence hashes and machine-readable judgement:
`target/goal-validation/pair-progress-20261128/opensuse/btrfs/`.
