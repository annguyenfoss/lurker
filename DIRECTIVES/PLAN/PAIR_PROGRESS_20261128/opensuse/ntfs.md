- openSUSE
  - NTFS
    - Completion: 4/5
    - Completion judgement: The fresh-root correction and its targeted product, component and NTFS namespace qualification are complete in a separate candidate prefix. The actual installed RPM still contains e927. Releasing/installing the correction and verifying its affected installed paths remain minor technical work, so this is neither documentation-only 5/5 nor FINISHED.
    - Filesystem support: 4/5 (immutable finalized score).
    - Remaining works:
      - **NTFS-RELEASE:** Integrate the qualified correction into the released/native installed artifact, preserve explicit source and component identities, and finish the affected installed-path verification. Reuse completed candidate gates where their inputs match; ordinary open must continue preserving existing metadata.
    - Complexity:
      - **NTFS-RELEASE — Low:** The application fix, native builds, full-six staging and targeted runtime gates already exist. Remaining work is bounded package/install integration and affected verification, with no new filesystem driver, kernel change or backend design established as necessary.

Assessment observed through SSH at **2026-11-27T18:58:59Z**, on
`adjutant@opensuse-core-01`. Source inspected at
`c3c8e926be1e3916569a7b6a246077234225c8d1` (the round-definition commit following frozen
product/documentation base `25d480a92052551cc7b61a7ca9bef9417a4af684`).
Concurrent assessment-document commits do not change the inspected NTFS bytes.

Evidence and completed scope:

- Current `crates/lurker-core/src/linux_workflow.rs` SHA-256 is
  `7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35`,
  identical to the executed candidate file and commit
  `4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c`. The code initializes NTFS only
  after formatting, uses the existing held-directory mount-identity checks,
  checks caller UID/GID and mode 0700, and syncs before normal initialization
  close. Ordinary open has no corresponding ownership rewrite. Relevant files
  are clean; the shared dirty WIP concerns other platform work. The candidate
  remains base `e71db1bd6b2d76567fbf0e61cb826a88fa6df817` plus overlay
  `4e9d1aa3704ca341e7c92e002b9bbaa04cce3ed8156bd80a7a6777c6f2e59f6e`;
  single-file equivalence does not establish execution of the later full tree.
- Under local evidence root
  `target/goal-validation/native-fresh-20261127/hosts/opensuse/`,
  `cases/final-576-matrix.json` has six passing NTFS container/backing rows;
  `device/final-device-576.json` has three passing NTFS disk rows and three
  passing directory-engine rows on an NTFS device partition. They retain
  source `576505d554d798422840a06322dfa93b899365bc`, rather than being
  relabeled as corrected-candidate tests. Historical installed helper, window
  and ordinary-reboot records were inspected separately. The 678 reboot
  cohort uses Btrfs/ext4/exFAT samples; it is not an NTFS-specific reboot pass.
- `build/foreign-uid-proof/native-controls-result.json` directly records the
  original root 0777 and foreign UID 65534 list/create success, rejection of
  `noacl`, and the fresh-format native root-initialization/remount control.
  The root privacy finding is real; the control alone is not a product pass.
  In `build/ntfs-root-candidate-1/first4-result.json`, all four subsequent
  product cases passed: LUKS1, LUKS2 and privileged VeraCrypt CLI, plus LUKS2
  helper, totaling 28 operations and twelve payload opens. All twelve roots
  are caller-owned 0700, all 48 foreign operations are EACCES denials with
  ancestor traversal and zero capabilities, and owner I/O passes before/after.
  Its SHA-256 `49d47afff4a56619a63434a7fec51bf5a03655d0ebc985f69349be2f45414925`
  matches the actual remote receipt. Representative raw create, helper JSON,
  foreign-access and normal-close outputs were read locally and remotely.
- The candidate's `positive3-kernel-result.json`, folder result and separately
  retained Cryptomator continuation establish all six unchanged component
  permission scopes. The first folder wrapper stopped at Cryptomator mode
  0755; the continuation bound the existing process and actually proved four
  foreign denials and successful owner I/O without chmod/chown. This harness
  constraint was not relaxed for native NTFS roots. Native test logs record
  199 passed, zero failed and 15 ignored; workspace check/build passed.
- `build/ntfs-root-candidate-1/followup-native-evidence/namespace-ntfs-v1/`
  contains the executed controller and individual action receipts for native
  NTFS and actual gocryptfs/CryFS/Cryptomator vaults on that backing. All four
  scopes passed eleven actions each, including file/directory/cross-parent
  rename, unlink, rmdir and synchronization, with unchanged protected payloads,
  zero-exit workers and normal folder/backing closes. Its aggregate receipt
  SHA-256 `cb980f7ccadc178df961012fc198e738e52079841ed13b6c32caf2f1bddc4910`
  matches the remote file. The frozen shared namespace harness remains
  `0071bd80c7e9d45e37a163630836b78f6a0d8cf9`.
- The full-six archive SHA-256 is
  `d9412f6dc0eacd3981f9aa4f1ef2b45cfd79f2b5796729267175f335340af42f`.
  Earlier format-check, envelope, stale Cryptomator source-inventory and broken
  staging-copy failures remain separate. Remote raw staging logs confirm the
  identity checks blocked, followed by successful full-six staging. The imported
  SDK retains its Debian donor identity; this is not an openSUSE Java build.
  Both retained evidence archives were freshly hashed locally and match
  `683a077f8d9470564fe1be99f1d7ad347621f29cd67df321774ceebfd63cb5e0` and
  `026120997685c4656b22a1068fbc87cba255679a3fc3baf9435b7214a1d8b6c6`.

Actual deployment and state:

- Fresh SSH shows Leap 16.1, kernel
  `7.3.6-lp160.4.gf857b30-default`, unchanged boot
  `4f2b5d8f-8d91-4705-8dfb-b7776e3ba4ab`. Installed package is still
  `lurker-0.1.0.20261127.3.e927e40-1.x86_64`; `rpm -V lurker` is clean.
  Actual `/usr/lib/lurker/bin/` CLI/helper/desktop hashes are respectively
  `37d8ce2814df48218719001f869fcde6b5eaebbac5aa4b80b555856f834df8ab`,
  `2e4407f4fcc7fd3e156dc53b63187a0206d0793c65f4a5dd0435a56566a4eb68`,
  and `722c24c13317ba4842f76b5f7ce1f46b13f47f5f2495c1ee5b592d7c6f32baf1`.
- The separate root-owned prefix
  `/usr/local/lib/lurker-native-fresh-20261127-opensuse-ntfs-candidate-1-full6-v7`
  retains candidate CLI/helper/desktop hashes
  `6ee98ef6920c24f353f6391a8071373f56a90b727f430b773b25eba39d4f9642`,
  `bbf25ea9e8a871e94c8975b9b2c5a5a02939a6d45e3d71dae5b537714c9a01ee`,
  and `fdf121793c596291b5d02dce144ef8c9ab4816eacb7d59ef36a0ca70485616ed`.
  These freshly observed hashes explain the remaining deployment gap directly.
- **Active jobs: None.** Login-user and root process inventories show no related
  product, candidate, compiler or qualification workers; there are no NTFS/
  plaintext mounts or mapper devices. Retained utility-disk binds remain mounted.
  Existing remote final receipts are terminal, including the preserved old-image
  diagnostic: two normal opens retain root 0777 and original metadata, then
  close normally. This confirms preservation, not privacy or automatic repair.

Limits: this assessment performed no builds, tests, mounts, cleanup or host
changes. It inspected bounded named raw records and current state, rather than
replaying every historical log or reconstructing every archived fixture. Candidate
receipts do not establish installation or a new candidate reboot/device matrix.
The old UFS2 coordination hold belongs to another pair and adds no NTFS defect
or remaining task. No new kernel work or broader matrix was inferred from an
unlocated supplemental receipt. Filesystem support remains the finalized 4/5.
Private observations and `assessment.json` are in
`target/goal-validation/pair-progress-20261128/opensuse/ntfs/`.
