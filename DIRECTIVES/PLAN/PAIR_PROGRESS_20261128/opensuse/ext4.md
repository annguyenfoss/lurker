- openSUSE
  - ext4
    - Completion: **4/5**.
    - Completion judgement: Existing Create + Read/Write, persistence and representative caller isolation are demonstrated. Four retained mounted namespace scopes still require execution; this is minor qualification work, so neither documentation-only 5/5 nor FINISHED applies. No ext4 product defect was found in this assessment.
    - Filesystem support: **4/5**, copied unchanged from `LAST_STATUS_BEFORE_GOL_CRASH.md`; this finalized capability score is independent of the remaining work.
    - Remaining works:
      - **EXT4-NAMESPACE:** Run the existing eleven-action mounted namespace benchmark on one native encrypted ext4 mount and the three actual directory engines backed by ext4. Bind caller UID and mount/backing identities, preserve protected payload bytes/metadata, and record normal product closes. Consolidate these receipts with the already passing permission scopes; do not count the NTFS namespace run as ext4 coverage.
    - Complexity:
      - **EXT4-NAMESPACE — Low:** The common identity-checked harness already exists and the ext4 lifecycle and representative permission routes work. The remaining task is four bounded native qualification scopes and evidence reconciliation, with no presently demonstrated implementation or kernel prerequisite change.

Observed independently at **2026-11-27 18:59:17 UTC** through
`adjutant@opensuse-core-01`, using the prescribed exclusive SSH lock. Source
review began at `c3c8e926be1e3916569a7b6a246077234225c8d1` (assessment-round
instructions over pre-round source baseline `25d480a`). This assessment ran no builds,
functional tests, backend probes, mounts, cleanup or host changes.

Evidence and completed scope:

- Parsed the ext4 bodies in `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json` and `device/final-device-576.json`: six container/file-backing plus six qcow2-device/backing lifecycles, covering LUKS2, LUKS1, VeraCrypt and all three directory engines. All **84 product operations** succeeded without timeouts, including **36 normal closes**. Each row preserves three PDF hashes, changes the text, matches all five append/reopen hashes, and records no remaining mount. These executions retain source `576505d554d798422840a06322dfa93b899365bc` and their original binary identity.
- Freshly read raw remote LUKS2/ext4 create and final-close logs at `/var/tmp/lurker-native-fresh-20261127-opensuse/final-containers-576/lurker-fs-cli-6uij87he/{00-create.log,06-unmount.log}` and `/var/tmp/lurker-native-fresh-20261127-opensuse/device-576/ext4-luks/{0-create.log,6-unmount.log}`. They show actual ext4 creation and ordinary filesystem/mapper teardown. Log hashes and bounded tails are retained privately.
- `validation/final-reboot-six-678.json` has separate source `67894f68525c55d5cbb48c743e1a98a308bd970f` and actual ordinary-reboot rows for LUKS1/ext4 and gocryptfs/CryFS/Cryptomator on ext4. Boot IDs differ, payload reopens and post-reboot marker writes pass, and helper closes succeed. The executed reboot recipes require effective UID 1300; these are representative scopes, not every backend/cipher/device combination.
- Freshly read native `/var/lib/lurker-native-fresh-20261127-data/foreign-uid-proof-20261127-v1/result.json`: its aggregate failure belongs to NTFS, while **all four ext4 rows pass**. LUKS1/ext4 and gocryptfs/CryFS/Cryptomator on ext4 each have owner UID 1300 I/O before/after and four actual foreign UID/EUID 65534 list/read/write/create denials. The foreign process traversed every ancestor, read a public control, and had zero effective capabilities. Normal closes and original payload/reboot-marker preservation are recorded. The raw LUKS1 close response independently has `ok:true`.
- Re-read the latest native `ntfs-root-candidate-1-20261127/runtime-positive3-kernel/result.json`, `runtime-positive3-folder/result.json` and `runtime-positive3-folder/result-cryptomator-continuation-v4.json`. Ext4 kernel, gocryptfs and CryFS permission cases pass. The first Cryptomator wrapper stopped at its virtual root mode 0755 before access probing; the separately bound continuation proves owner access, foreign denial and normal close without metadata changes. This retained wrapper failure is not a product privacy failure. The frozen candidate was base `e71db1b` plus overlay `4e9d1aa3…`, not the currently installed RPM or current whole HEAD.
- The installed e927 unprivileged follow-up has an actual AES/binary-keyfile/ext4 lifecycle at `build/unprivileged-e927/native-receipts/workspace/healthy-e927-v2/aes-keyfile-ext4/lurker-fs-cli-5us8zvz3/result.json`. Its FS5/driver identities, five final hashes and normal closes pass. In `encrypted-fs5-e927/ext4/`, both close-refusal responses have `ok:false` after the retained backing-FLUSH failure; the separate explicit manual-recovery close has `ok:true`. This is scoped failure handling, not an automatic-recovery or native kernel-mount namespace pass.
- Freshly read native `ntfs-root-candidate-1-20261127/namespace-ntfs-v1/result.json`: its four successful rows explicitly name native NTFS and the three engines on NTFS. The executed plan limits scope to NTFS. Neither this batch nor `scripts/test-mounted-payload.py` establishes ext4 rename/unlink/rmdir; the latter only writes, appends and verifies payloads. The existing `scripts/test-mounted-namespace.py` performs the missing operations and checks mount/caller identity and protected metadata; SHA-256 `9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6` matches the executed common harness.

Current code and artifact boundary:

`linux_workflow.rs` explicitly initializes newly formatted ext4 through
`initialize_native_root` (around line 1923); the held directory/mount checks and
caller ownership initialization remain in that existing path. Ordinary mount
preserves existing filesystem metadata. Its SHA-256 is
`7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35`.
Commit `4cdd3e6` adds NTFS-only branches to this file; it does not add an ext4
namespace supplement. `userspace.rs` is unchanged from e927; later shared
`folder.rs` changes are FreeBSD-managed integration. Relevant Linux source has
no dirty edits; unrelated BSD/docs WIP was preserved. Source inspection and
single-file equivalence do not relabel old executions as current-HEAD passes.

Active/stopped state:

Native SSH observation reports Leap 16.1, kernel
`7.3.6-lp160.4.gf857b30-default`, boot
`4f2b5d8f-8d91-4705-8dfb-b7776e3ba4ab`. Installed package is
`lurker-0.1.0.20261127.3.e927e40-1.x86_64`; `rpm -V lurker` exits zero. CLI
SHA-256 `37d8ce2814df48218719001f869fcde6b5eaebbac5aa4b80b555856f834df8ab`
and helper `2e4407f4fcc7fd3e156dc53b63187a0206d0793c65f4a5dd0435a56566a4eb68`
match the retained installed cohort. The isolated NTFS candidate remains separate.
No relevant Lurker/backend/controller process, encrypted plaintext mount or
mapper was observed; `/dev/mapper` contains only `control`. Utility ext4 and
retention bind mounts remain. **No ext4 engineering job is active**; the namespace
supplement is pending, not running.

Limits: inspection covered the named local bodies, relevant source/history,
latest native permission/namespace receipts and representative actual raw logs.
It did not recursively search all caches, reread every historical log or execute
current HEAD. The absence of an ext4 namespace receipt in these retained scopes
is not a new filesystem failure. No broad permission/cipher/device rerun is
invented from the representative coverage limitation. The finalized support
score remains 4/5. Full read-only observations, independent lifecycle checks and
file hashes are in `target/goal-validation/pair-progress-20261128/opensuse/ext4/`.
