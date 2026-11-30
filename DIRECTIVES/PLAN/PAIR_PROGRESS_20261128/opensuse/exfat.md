- openSUSE
  - exFAT
    - **Completion: 4/5.**
    - **Completion judgement:** A small live qualification supplement remains.
      The original product lifecycles and representative permission check passed,
      but the four exFAT mounted namespace scopes have not run. This cannot be
      classified as documentation-only closeout.
    - **Filesystem support: 4/5**, copied unchanged from the finalized assessment.
    - **Support note:** Native Create + Read/Write is available through the host
      exFAT driver and `exfatprogs`, with LUKS2/LUKS1/VeraCrypt inner filesystems
      and exFAT backing storage for gocryptfs, CryFS and Cryptomator. Ownership is
      supplied through mount-wide UID/GID/masks. Retained native controls show no
      effective per-file ownership/mode change, ACL support or CoW cloning;
      journaling remains recorded as unknown. These observations do not change
      the fixed support score.
    - **Remaining works:**
      - **EXFAT-NAMESPACE:** Run the existing eleven-action probe on one normally
        opened native exFAT encrypted filesystem and on each of the three
        directory engines backed by exFAT. Bind the actual mount/backing
        identities and intended caller, require normal zero worker exits,
        unchanged protected data and successful ordinary closes, then consolidate
        those four receipts. Preserve the already established representative
        permission scope; a new broad permission or lifecycle matrix is not
        required by this finding.
    - **Complexity:**
      - **EXFAT-NAMESPACE — Low:** Four bounded mounted sessions use an existing,
        qualified harness and an already working native driver. No new kernel
        work, formatter, encryption implementation or full-matrix repeat is
        identified. Live rename/unlink/rmdir observations still require execution.
    - **Status:** Working qualified Create + Read/Write routes; the supplemental
      namespace benchmark remains incomplete.
    - **In progress:** None. The supplement is retained and unstarted.

Independent read-only observation: 2026-11-27 19:00 UTC, corresponding to
2026-11-28 in the workstation timezone. Inspection began at documentation HEAD
`c3c8e926be1e3916569a7b6a246077234225c8d1`; the pre-round product/source baseline
was `25d480a92052551cc7b61a7ca9bef9417a4af684`.

### Completed scope and direct evidence

- Independently parsed all **12 exFAT rows** in
  `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
  and `device/final-device-576.json`: six file/backing combinations, three
  encrypted qcow2-device inner combinations and three device-backing directory
  combinations. All **84 product operations** returned zero without timeout;
  every row has actual read/write mount evidence, five matching append/final
  hashes and no remaining mount. Their product identity stays
  `576505d554d798422840a06322dfa93b899365bc`, CLI SHA-256
  `a826beadecc8fa603b2853810f548707110eb1d67caa04bc75995b47b5327127`.
- Fresh SSH reads covered **24 distinct native create/normal-close logs** across
  those rows. Eight initially absent historical mounted paths were resolved using
  the rows' explicit `evidence`/`copied_evidence` directories; all six directory
  result files were also reread there and passed. The earlier CryFS/exFAT failed
  initialization log remains retained, distinct from both successful final
  CryFS rows. No old failure is silently converted into a pass.
- The actual 678 helper/reboot exFAT row in
  `validation/final-reboot-six-678.json` preserves all five hashes after ordinary
  reboot from boot `5e5e923b-dbb0-4dd2-8e1a-3b1af8d35473` to
  `4f2b5d8f-8d91-4705-8dfb-b7776e3ba4ab`. Its native
  `/var/lib/lurker-native-fresh-20261127-data/reboot-fixtures-678/veracrypt-6-mount.json`
  and `veracrypt-7-unmount.json` were freshly reread and both report `ok:true`.
  This retains source `67894f68525c55d5cbb48c743e1a98a308bd970f`; it is not a
  current-HEAD reboot pass. The other latest CLI/helper samples use Btrfs;
  shared GUI/package gates are not additional exFAT-specific namespace cases.
- The later candidate's
  `build/ntfs-root-candidate-1/positive3-kernel-result.json` contains an actual
  VeraCrypt/exFAT helper reopen: UID 1300 owner I/O before/after, UID 65534
  list/read/write/create denied with EACCES (errno 13), zero foreign capabilities and
  successful public ancestor traversal. Original payload and reboot-marker
  hashes survived, and close succeeded. Fresh remote result SHA-256
  `53c42734db52bc2e494a142e5fdb1815456d702b2cb854d7857ab7513eb935b2`
  matches the local receipt. Its raw foreign stdout and helper close response
  were reread independently. This is a representative inner-route permission
  result, not all exFAT backing combinations.
- Current source selects `mkfs.exfat` in `system.rs` and applies invoking
  UID/GID plus `umask=0077` in `linux_workflow.rs:1303`. Commit `4cdd3e6` adds
  fresh NTFS-root initialization, not an exFAT change. The current workflow file
  matches the native candidate file, SHA-256
  `7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35`.
  Relevant Linux files have no dirty WIP. Original payload harness source only
  creates, writes, syncs and appends; it does not supply the missing rename and
  deletion observations.
- The native candidate namespace result contains exactly `native-ntfs`,
  `gocryptfs-on-ntfs`, `cryfs-on-ntfs` and `cryptomator-on-ntfs`. Its direct remote
  hash matches the local object. The bounded retained-path search found no
  executed exFAT namespace supplement. The existing probe's current/native
  SHA-256 is `9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6`
  at revision `0071bd80c7e9d45e37a163630836b78f6a0d8cf9`. Its presence and NTFS
  success do not establish that the four exFAT scopes ran.

### Fresh host state and limits

SSH to `adjutant@opensuse-core-01` independently confirmed Leap 16.1, kernel
`7.3.6-lp160.4.gf857b30-default`, boot
`4f2b5d8f-8d91-4705-8dfb-b7776e3ba4ab`, `exfatprogs-1.2.5-160100.2.1.x86_64`
and installed `lurker-0.1.0.20261127.3.e927e40-1.x86_64`; `rpm -V lurker`
returned zero. Installed CLI/helper hashes match the preserved e927 identities.
The separate full-six candidate CLI/helper hashes also match their retained
identities. Installed e927, tested 576/678 and the e71-plus-overlay candidate
remain distinct artifacts.

Two scoped `/proc` observations found no Lurker controller, build, crypto/FUSE
backend or namespace worker. `/dev/mapper` contains only `control`; no exFAT or
encrypted plaintext fixture is mounted. The identified utility ext4/bind mounts
remain, and the detached scratch device is absent. No work was started, stopped
or cleaned up during this assessment.

Private evidence is under
`target/goal-validation/pair-progress-20261128/opensuse/exfat/`:
`lifecycle-review.json`, `ssh-observation.json`,
`ssh-relocated-observation.json`, `ssh-reboot-source-observation.json` and
`source-review.json`. These retain actual paths, hashes, operation checks and
bounded raw-log observations. Historical source and feature-control versions
are preserved; this was not a full audit of every old log or a current whole-tree
test. An unlocated receipt alone would not reopen finished work; here the
four-scope supplement was explicitly retained before this assessment and remains
unexecuted. No tests, builds, backend probes or host changes ran.
