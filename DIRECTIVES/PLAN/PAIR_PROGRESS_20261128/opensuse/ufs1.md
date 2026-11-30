- openSUSE
  - UFS1
    - Completion: **4/5**
    - Completion judgement: The retained Create + Read/Write and persistence work passed. Four small mounted namespace scopes and the uncovered UFS1 caller/foreign-access observations remain technical verification, so this is not documentation-only closeout. No new implementation defect was established by this assessment.
    - Filesystem support: **4/5**, unchanged from the finalized capability assessment.
    - Remaining works:
      - **UFS1-NAMESPACE:** Complete the retained eleven-action supplement on one native UFS1 mount and gocryptfs, CryFS and Cryptomator plaintext mounts backed by UFS1. Bind actual mount/provider identities, run as the intended caller, preserve existing payload bytes/metadata and record normal closes.
      - **UFS1-PERMISSIONS:** Resolve only the uncovered UFS1 caller/foreign-user evidence with actual access probes and independently traversable ancestors. Reconcile the result with the representative existing permission coverage; root metadata and passes on other backings cannot supply this observation.
    - Complexity:
      - **UFS1-NAMESPACE — Low:** The qualified writable kernel route and shared bounded harness already exist. This is four small sessions with backend/protected-data identity checks, not another full payload, device or reboot matrix.
      - **UFS1-PERMISSIONS — Low:** Reuse the established owner/foreign-process procedure on the missing UFS1 scope, retaining real UID/capability/traversal evidence. No kernel work or new permission mechanism is presently indicated.

## Independently checked evidence

Read-only SSH observations were made at **2026-11-27 18:59:04–19:01:23 UTC**,
using the required per-host lock. The inventory destination was
`adjutant@opensuse-core-01`; existing authorized root SSH read protected receipts
and process/mount metadata. No tests, builds, mounts, cleanup or host changes ran.

- The guest is openSUSE Leap 16.1, kernel
  `7.3.6-lp160.4.gf857b30-default`, boot
  `4f2b5d8f-8d91-4705-8dfb-b7776e3ba4ab`. Its matching packaged in-tree UFS
  provider has `CONFIG_UFS_FS=m`, `CONFIG_UFS_FS_WRITE=y`, matching vermagic and
  Kernel OBS Project signature. Module SHA-256 is
  `e1a261e86e6d85dd7862923563f2acf39df81b583d562e890cee222a9ccaae21`.
  This is an established configured provider, not an invented writer.
- I parsed the UFS1 rows in
  `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
  and `device/final-device-576.json`: **12 passing lifecycles, 84 zero-exit,
  non-timeout product operations**. These cover three encrypted inner routes
  and three directory engines on both file-backed and VM-device/partition
  storage. Append and final hashes agree in every row; actual UFS mounts record
  `rw,ufstype=44bsd`, with device superblocks independently reporting VERSION=1.
  Sources retain commit `576505d554d798422840a06322dfa93b899365bc` and CLI hash
  `a826beadecc8fa603b2853810f548707110eb1d67caa04bc75995b47b5327127`.
- Fresh protected SSH reads verified actual UFS1 create/normal-close logs under
  `/var/tmp/lurker-native-fresh-20261127-opensuse/final-containers-576/`
  and `device-576/`. For example, the LUKS2 fixture
  `lurker-fs-cli-ovgrbzjf/00-create.log` hashes to
  `7cacddbdc6787843ceef9bcba4e55f482b3db2c72f8d4e5e5892a9fecf220010`;
  its final close log hashes to
  `cb9e621624b6d9bf0b004b920a8135dcb1629a3941b83216330539d577a27b96`.
  Retained directory logs were also read at their relocated paths, rather than
  treating closed-backing mount paths as missing evidence.
- The executed 576 archive member `scripts/test-filesystem-cli.py` hashes to
  `336d75d8dcc7c18b599bf8311feb022a8adc0eabf46a5ab2578a8c858d43221d`.
  Its actual payload phase writes, syncs, appends and verifies, but performs no
  rename/unlink/rmdir and does not drop its caller's identity. Root-run inner
  payloads therefore do not independently prove ordinary-user access denial.
- The freshly read native permission result
  `/var/lib/lurker-native-fresh-20261127-data/foreign-uid-proof-20261127-v1/result.json`
  hashes to `40684152ec1a74ae380af16f8a0982cd38680c70e86e64a31935113011ab7eb7`.
  Its six passes are Btrfs/ext4/exFAT and directory engines on ext4; its stopped
  failure is NTFS. It has no UFS1 case. The later actual
  `ntfs-root-candidate-1-20261127/namespace-ntfs-v1/result.json` hashes to
  `cb980f7ccadc178df961012fc198e738e52079841ed13b6c32caf2f1bddc4910` and
  contains only NTFS plus three NTFS-backed directory scopes. Neither establishes
  execution of this pair's supplement.

## Code, completed scope and current state

Source inspection used HEAD `c3c8e926be1e3916569a7b6a246077234225c8d1`
(the round's documentation commit over source `25d480a92052551cc7b61a7ca9bef9417a4af684`).
`linux_workflow.rs` creates UFS1 with `makefs-freebsd` version=1, initializes
only the new root, chooses `ufstype=44bsd` on reopen and rejects an unexpectedly
read-only provider. `workflow.rs` retains UFS1's 512-byte LUKS2 geometry;
`system.rs` discovers the host formatter/module. Commits `21958ce` and `93e0630`
introduced those routes. The 576-to-current relevant diff adds NTFS-only root
handling and other-OS profiles; the Linux UFS1 path is unchanged. There is no
dirty change to these inspected core files. Filesystem facilities remain host
prerequisites; no new bundled or experimental kernel route is needed here.

Original lifecycle, representative frontend and ordinary-reboot work retain
their own recorded scope. The 678 reboot/helper records inspected are not new
UFS1-specific proof. The older native feature observation records working
chmod/chown, unsupported ACL/reflink operations and unknown journaling; these
settled observations do not create tasks to raise the fixed support score.

Fresh login and root process scans found **no active Lurker/backend/build/test
job**; root mount inspection found **no UFS/plaintext fixture or Lurker mapper
mount**. The 64 GiB utility disk and ext4 evidence binds remain; the scratch
device is absent. Installed RPM remains
`lurker-0.1.0.20261127.3.e927e40-1.x86_64`, with CLI hash
`37d8ce2814df48218719001f869fcde6b5eaebbac5aa4b80b555856f834df8ab`.
The supplement is inactive retained work, not a running NTFS job or a queued
kernel build.

## Limits and private evidence

The receipt/path search was bounded to the named round, retained UFS1 logs and
later permission/namespace batches. It does not prove that no unindexed receipt
exists elsewhere. The remaining checks were already retained work; their absence
here is not a new functional regression or a reason to repeat completed matrices.
Current HEAD was reviewed, not executed. No secrets or raw storage contents were
read. Some original closed-backing paths are unavailable; their documented
relocated logs were used where present.

Private observations, executed-harness review, twelve-row extraction and the
required JSON are under
`target/goal-validation/pair-progress-20261128/opensuse/ufs1/`.
