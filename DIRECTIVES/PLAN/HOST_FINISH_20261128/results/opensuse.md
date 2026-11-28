# openSUSE host finish — execution checkpoint

Branch: `host-finish-20261128-opensuse`.
Handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae` (all eleven host plans verified).
Worktree: `/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-opensuse`.
Private evidence: `/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/opensuse/`.

## Preflight, 2026-11-28

SSH and `sudo -n true` pass. Leap 16.1/x86_64 runs packaged
`7.3.6-lp160.4.gf857b30-default`, boot `2bdca963-ae17-4459-90f5-1a9765f79d29`.
No active Lurker/Cargo/controller process, plaintext mount, mapper or loop was
observed. Historical utility binds remain retained storage, not product sessions.
Utility disk serial `lkr-build-opensuse`, 64 GiB, has 35 GiB available; root has
8 GiB; /tmp is an empty 2 GiB tmpfs. RAM is 3.8 GiB (3.4 GiB available), no swap.
No heavy build is admitted yet. Read-only `zypper list-updates` reports no updates.
Existing qualified module/kernel cohort is preserved. Native runner lock is absent
following reboot; the exclusive shared `claims/opensuse` record is owned by this run.
Full preflight output retains command-discovery failures (noninteractive PATH
omitted sbin); explicit PATH subsequently located all four module providers.

Installed RPM remains `lurker-0.1.0.20261127.3.e927e40-1.x86_64`; `rpm -V`
passes. All three retained full-six candidate hashes match their build receipt.
Its exact identity is base `e71db1bd6b2d76567fbf0e61cb826a88fa6df817` plus overlay
`4e9d1aa3704ca341e7c92e002b9bbaa04cce3ed8156bd80a7a6777c6f2e59f6e`.
Its Linux workflow bytes match committed correction
`4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c`; this does not establish a later
whole-tree build. Repackaging this exact native candidate preserves its original
source and component identity. Its existing 199/0/15 native workspace result and
fresh-root/component/namespace gates remain candidate results until installed
acceptance passes. No new product code is presently required.

## Task-to-case ledger

| Filesystem / tags | Already done | Work completed in this run | Still remaining |
|---|---|---|---|
| NTFS / NTFS-RELEASE | Four fresh-root routes, six permission scopes, four namespace scopes, old-root preservation on exact candidate | Candidate binary identity and old RPM verified | Native RPM delivery; installed CLI/helper/desktop acceptance and input-equivalence audit |
| ext4 / EXT4-NAMESPACE | Original lifecycle and representative permissions | Scope reconciled | Native + gocryptfs/CryFS/Cryptomator: 4 eleven-action namespace scopes |
| Btrfs / BTRFS-NAMESPACE | Original lifecycle and representative permissions | Scope reconciled | Same 4 scopes as UID 1300 |
| XFS / XFS-NAMESPACE, XFS-PERMISSIONS | Original lifecycle | Scope reconciled | 4 namespace scopes and representative actual caller/foreign permission supplement |
| APFS / APFS-NAMESPACE, APFS-PERMISSIONS | Original lifecycle, existing ACL limits | Scope reconciled | 4 namespace scopes and representative actual caller/foreign permission supplement |
| UFS1 / UFS1-NAMESPACE, UFS1-PERMISSIONS | Original lifecycle | Scope reconciled | 4 namespace scopes and representative actual caller/foreign permission supplement |
| UFS2 / UFS2-APPLICABILITY, UFS2-NAMESPACE, UFS2-PERMISSIONS | Twelve original container/device lifecycles | Installed driver hash matches retained cohort `6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63` | Fedora shared gate/input comparison, bounded disposable sample; then 4 namespace scopes and prepared LUKS1 permission case |
| HAMMER2 / HAMMER2-SUPPLEMENT | Original lifecycle | Scope reconciled | 4 namespace scopes and settle representative permission evidence |
| exFAT / EXFAT-NAMESPACE | Original lifecycle and representative permissions | Scope reconciled | 4 namespace scopes |
| ZFS / ZFS-NAMESPACE | Original lifecycle | Scope reconciled | 4 namespace scopes with ownership observations |

Supplement batch uses retained container sources, installed helper, UID 1300,
existing pinned payload and shared namespace harness
`0071bd80c7e9d45e37a163630836b78f6a0d8cf9`. Each scope must bind actual native
provider/mount/backing identity, preserve protected bytes and metadata, require
worker exit zero, close/reopen to prove deletion persistence, then close normally.
Uncovered permission checks use real UID 65534, zero capabilities and traversable
ancestor controls. Never chmod mounted roots in the harness. No completed broad
cipher/device/reboot matrix is repeated. UFS2 remains independent and held until
its shared applicability gate is understood; no openSUSE daemon failure is assumed.

## Limits and next action

All tasks remain open at this checkpoint. First deliver the exact qualified
candidate as a native RPM, preserving overlay provenance and package inventory;
then execute affected installed routes and the compatible supplements. No deep
memory inspection or kernel injection/debugging operation is presently required.
No shared code, capability rating, user installation on the workstation or
unrelated canonical working-tree changes were modified.
