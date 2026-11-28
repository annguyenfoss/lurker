# Fedora host finish — execution checkpoint

Branch: `host-finish-20261128-fedora`. Handoff and initial product source:
`c8148ab2010aad831da7984e3ccf965fa08d32ae` (all ten host plans verified present).
Canonical unrelated WIP is preserved; all editing and dispatch uses the dedicated
Fedora worktree. No agents were spawned.

## Task-to-case ledger

| Tag | Required case and admission gate | Current result |
| --- | --- | --- |
| UFS2-UNLINK-CAUSE | Existing host FUSE-UFS source/pins; disposable raw 512 MiB 32768/4096 UFS2, unchanged namespace probe as UID 1300; syscall trace and foreground daemon wait/log | Pending ordinary reproduction |
| UFS2-ROUTE-RESOLUTION | Compare equivalent unmodified pinned upstream; confirmed userspace remedy with provenance, or evidenced limitation requiring scope agreement | Pending cause |
| UFS2-NAMESPACE-REQUALIFICATION | Native VeraCrypt inner plus gocryptfs/CryFS/Cryptomator backing, protected data and normal close; input-affected lifecycle/package gates | Held behind remedy |
| NTFS-CANDIDATE | Native Fedora RPM from frozen source; AES binary-keyfile LUKS1/LUKS2/privileged VeraCrypt CLI file creates and LUKS2 helper file create; UID 1300 private-root persistence and actual unrelated-user denials; independent old-root preservation | Pending build and runtime |
| NTFS-NAMESPACE | LUKS2/NTFS inner plus gocryptfs/CryFS/Cryptomator on NTFS3; eleven actions each, worker exit zero, protected bytes, normal close and reopen | Pending candidate |

These retained NTFS permission/namespace cases cover file containers. Historical
physical-device, other cipher, password/frontend and reboot receipts retain their
original artifacts; they do not establish execution of the new NTFS candidate.
No new cipher permutations or physical-device campaign is added.

## Observed preflight

SSH `adjutant@fedora-core-01` works; `sudo -n` succeeds. Kernel remains
`7.3.4-300.fc45.x86_64`; current boot is `f1a15c68-1685-4409-bfad-ffcf46c3c48f`.
No vault mounts, loop devices, mappings, relevant compiler/backend processes or
runner lock were found in the initial bounded inventory. The retained ext4 disk
serial `lrkf-fedora-store` and its round bind remain mounted. Failed originals
are preserved. RAM is 4,088,737,792 bytes with 4,088,393,728 bytes zram swap;
root has about 19.8 GB free, fixture storage about 10.2 GB. `/tmp` is a separate
2 GB tmpfs and will hold runner source/logs, not images or Cargo products.
Use one Cargo worker and the inspected warm cache; serialize host jobs.

The installed FUSE-UFS driver still hashes to
`237e0467fa4da053c721dd171b71243aee4c7e056a9b66054d6e4ed938c70f30`;
formatter SHA256 is `34ceb4eb7d6c91d74f3e345c63bb718c51b20a89184daabd0664cdc33b894bc3`.
No existing daemon coredump/journal entry establishes the historical exit cause.
The allocator assertion remains a hypothesis until actual daemon evidence.
Source review confirms `linux_workflow.rs` is identical to commit `4cdd3e6`.
The openSUSE reference is a base-plus-overlay reference, not a Fedora pass.

`dnf check-upgrade --refresh` found pending updates, including kernel 7.3.6;
maintenance is required before candidate freeze while preserving the qualified
7.3.4 module cohort. No maintenance has yet been applied in this checkpoint.

Private evidence:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/fedora/`.
Initial partial preflight stopped at absent `/srv/build`; the subsequent complete
bounded inventory and maintenance query are retained beside it. This was an
observation correction, with no fixture mutation or test result.

## Remaining and custody

All five tags remain open. Only ordinary logs/source review, supported syscall
tracing and disposable reproduction are scheduled now. No deep-memory inspection
or kernel injection/debugging is currently needed or scheduled. Original failed
UFS2 fixture hashes/protected-after state remain historical and unproven as
documented in `NATIVE_FRESH_20261127/FEDORA_NAMESPACE.md`.
