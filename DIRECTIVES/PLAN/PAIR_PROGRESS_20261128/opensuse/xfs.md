# openSUSE → XFS

- Completion: **4/5**.
- Completion judgement: The implementation and original scoped lifecycles are
  established. Small, explicitly retained mounted namespace and caller/foreign-user
  checks remain; these require live product sessions, so this is not 5/5 reporting
  work. No XFS implementation defect was identified in this assessment.
- Filesystem support: **4/5**, the immutable finalized score.
- Support note: Preserve that score without recalculation. Recorded capability is
  native Create + Read/Write through LUKS1, LUKS2 and privileged VeraCrypt, with XFS
  backing the three directory engines; unprivileged VeraCrypt files additionally
  use the separately installed FS5 prerequisite. Missing supplemental observations
  concern Completion and do not change the settled support score.
- Remaining works:
  - **XFS-NAMESPACE:** Finish the retained small supplement on one native XFS
    plaintext mount and gocryptfs, CryFS and Cryptomator backed by XFS. Record all
    eleven namespace actions, actual intended caller, protected payload/metadata,
    zero worker exit and normal product close. Reuse prior qualification rather
    than repeating the broad payload or reboot matrices.
  - **XFS-PERMISSIONS:** Close the uncovered XFS-specific owner-access and
    unrelated-user-denial checks, with traversable ancestor controls and actual
    credentials. Reconcile native and directory-backing scope explicitly; existing
    root ownership and another filesystem's permission pass are not this check.
- Complexity:
  - **XFS-NAMESPACE — Low:** The existing identity-checked probe and qualified
    product routes supply the machinery. Four short mounted scopes remain; no
    driver port, kernel change or new filesystem integration is indicated.
  - **XFS-PERMISSIONS — Low:** Existing owner/foreign controllers can exercise
    the uncovered scopes. This is bounded runtime verification, including any
    failure diagnosis actually exposed, rather than an identified design change.

Read-only assessment: SSH observations at **2026-11-27 18:59–19:00 UTC**
(2026-11-28 local date). Source before this documentation round was
`25d480a92052551cc7b61a7ca9bef9417a4af684`; the reviewed documentation-round HEAD
and file hashes are retained in the private assessment. No tests, builds, mounts,
host changes, cleanup or signals were performed.

The independent local receipt review selected all **12 XFS rows** from
`target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
and `device/final-device-576.json`: three disk methods and three directory engines
for each source kind. All 84 product operations recorded zero exit without timeout;
all rows recorded writable plaintext mounts, five matching append/final hashes
and no remaining mount. Native/backing identity is XFS; directory plaintext is the
corresponding FUSE engine. These retain source
`576505d554d798422840a06322dfa93b899365bc` and CLI SHA-256
`a826beadecc8fa603b2853810f548707110eb1d67caa04bc75995b47b5327127`.
The privileged payload harness runs its disk cases under sudo, so those root-run
payloads do not independently prove ordinary-caller or foreign-user access.

Fresh SSH re-read eight actual create/normal-close logs: native LUKS2/XFS and
gocryptfs-on-XFS, for file and device/backing samples. Native file logs are under
`/var/tmp/lurker-native-fresh-20261127-opensuse/final-containers-576/lurker-fs-cli-213jko8f/`;
relocated backing logs are under `final-containers-576/backing-xfs-emrt_hd4/gocryptfs/`.
Device logs remain under `device-576/xfs-luks/` and `device-576/directory-xfs/gocryptfs/`.
They show real creation and ordinary mapper/directory close; their fresh hashes
and bounded contents are preserved privately.

The later installed e927 unprivileged AES/password/XFS receipt was independently
read locally and through SSH at
`/var/lib/lurker-native-fresh-20261127-data/unprivileged-e927e40-20261127/workspace/healthy-e927-v2/aes-password-xfs/lurker-fs-cli-6xc6atrn/result.json`
(SHA-256 `608c39a60aa611a2278968df6aed9c452fbc9ab0ef6695386650cf6db7e2d431`).
Its seven operations pass, caller-owned payload metadata records UID/GID 1300,
root mode 0700, inner XFS identity, matching final hashes and normal close. The
sibling
`workspace/encrypted-fs5-e927/xfs/result.json` preserves the injected EIO result:
two normal close responses have `ok:false`, retain the failed session and refuse
automatic recovery. The subsequent explicit test-only manual recovery and normal
close remain separate evidence, not automatic recovery success.

The latest actual namespace result, freshly read from
`/var/lib/lurker-native-fresh-20261127-data/ntfs-root-candidate-1-20261127/namespace-ntfs-v1/result.json`,
contains native NTFS and three NTFS-backed directory scopes, with no XFS scope.
Actual foreign-user cohort results cover Btrfs, ext4 and exFAT plus ext4-backed
engines. They do not close XFS-PERMISSIONS. This scope gap is an explicitly
retained task, not a newly invented audit requirement or an observed regression.

Current `linux_workflow.rs` uses a private `mkfs.xfs -p` prototype with the invoking
UID/GID and root mode 0700 only on creation. That XFS block is unchanged from 576;
history identifies its introduction in `9fdca7f`. `userspace.rs` protects the new
initialization mount before normal close (`3f60421`) and preserves known I/O
failures (`9a22827`), consistent with the e927 receipts. The later NTFS change
`4cdd3e6` does not replace XFS's prototype route. No relevant core/harness file is
dirty; the existing ENCRYPTION.md WIP concerns FreeBSD geometry. The current
namespace probe additionally requires a normal zero worker exit (`0071bd8`).

The native prerequisite is installed `xfsprogs-6.19.0-160100.2.1` and the in-tree
XFS driver on packaged `7.3.6-lp160.4.gf857b30-default`, not novel kernel work.
Original feature controls separately record ACL/chown/chmod, successful reflink
and an internal XFS log on kernel 6.12. They are native feature observations, not
new product or exhaustive feature certification. FS5's retained provenance uses
LKL `d0f76a77e8c2ca68bd7d96190b8da09040eab072` plus published Linux 6.12.118 stable
inputs; the established configuration reconciliation remains applicable.

Actual host state: Leap 16.1, unchanged boot
`4f2b5d8f-8d91-4705-8dfb-b7776e3ba4ab`. Installed RPM remains
`lurker-0.1.0.20261127.3.e927e40-1.x86_64`; verification is clean and installed CLI
hash is `37d8ce2814df48218719001f869fcde6b5eaebbac5aa4b80b555856f834df8ab`.
Scoped process and root `/proc` scans found no live candidate/controller/backend
worker. There is no encrypted fixture/mapper/FUSE plaintext mount; the host root
itself is XFS and utility ext4/bind mounts remain. **In progress: None.** The two
supplements are uncompleted retained work, not currently running jobs.

Limits: This assessment sampled actual historical raw logs and all selected XFS
lifecycle rows; it did not reread every historical compiler/log archive. Earlier
representative package/frontend/reboot gates retain their original scope; the
678 six-file/directory reboot cohort does not contain XFS and is not relabeled
as an XFS-specific reboot pass. No new whole-current-HEAD product execution is
claimed. Private evidence and required structured output are under
`target/goal-validation/pair-progress-20261128/opensuse/xfs/`:
`local-evidence-review.json`, `ssh-observation.txt`, `ssh-latest-gates.txt` and
`assessment.json`.
