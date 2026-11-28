# FreeBSD host finish checkpoint

Branch: `host-finish-20261128-freebsd`. Handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae`; all eleven host plans and manifest verified in that tree. No canonical dirty sources adopted yet.

The assignment remains active. Existing installed `d601bc5c4d2af95ecf24145829d7c282a8284791` results keep their original scope; no new product admission or qualification is claimed.

## Fresh inventory

SSH and `sudo -n` succeed. Host: FreeBSD/amd64 15.1-RELEASE-p7 GENERIC; boot `1795847045.698451`; physical RAM 8,541,143,040 bytes, swap 1 GiB. Root/tmp free at first observation: 2,176,905,216 bytes. Buildpool is mounted. Base pools only; no MD or native sessions and no engineering worker observed. The existing runner active-job directory is absent. Historical failed fixtures and shutdown target files remain untouched; shutdown activation is absent. Rustup 1.100.0 is reused. Maintenance inventory and live pilot preflight are still required before freezing a product.

Evidence root (absolute): `/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/freebsd/`. Initial read-only collector stopped at an incorrect `/usr/local/bin/pkg` path; corrected tool collector uses discovered `/usr/sbin/pkg`. Both observations are retained under `preflight/`.

## Task-to-case ledger

Cryptomator rows share one native ZFS pilot, followed by individual encrypted backing/caller/privacy/namespace/persistence cases. Btrfs/XFS share guardian composition and lifecycle, then GELI/VeraCrypt containers before owned devices and frontend delivery. Broader shutdown awaits shared close stability; the preserved ext4 failure must be diagnosed on a copy. Every affected product candidate requires remote workspace/native/package/CLI/helper/desktop checks. Deep-memory/kernel-injection/debugging operations: none queued.

| Filesystem | Assigned tag | Current evidence / next gate |
| --- | --- | --- |

| ext4 | FREEBSD-CRYPTOMATOR-EXT4 | Pending implementation/qualification; historical inputs retained |
| ext4 | EXT4-SHUTDOWN | Pending implementation/qualification; historical inputs retained |
| ext4 | EXT4-DELIVERY | Pending implementation/qualification; historical inputs retained |
| btrfs | BTRFS-SERVICE-COMPOSITION | Pending implementation/qualification; historical inputs retained |
| btrfs | BTRFS-CUSTODY-LIFECYCLE | Pending implementation/qualification; historical inputs retained |
| btrfs | BTRFS-CORE-ADMISSION | Pending implementation/qualification; historical inputs retained |
| btrfs | BTRFS-PRODUCT-QUALIFICATION | Pending implementation/qualification; historical inputs retained |
| btrfs | BTRFS-RELEASE-FRONTENDS | Pending implementation/qualification; historical inputs retained |
| xfs | XFS-GUARDIAN | Pending implementation/qualification; historical inputs retained |
| xfs | XFS-CORE-CUSTODY | Pending implementation/qualification; historical inputs retained |
| xfs | XFS-ENCRYPTED-QUALIFICATION | Pending implementation/qualification; historical inputs retained |
| xfs | XFS-PACKAGE-FRONTENDS | Pending implementation/qualification; historical inputs retained |
| ufs1 | FREEBSD-CRYPTOMATOR-REAL | Pending implementation/qualification; historical inputs retained |
| ufs1 | UFS1-CRYPTOMATOR-PRODUCT | Pending implementation/qualification; historical inputs retained |
| ufs1 | FREEBSD-SHUTDOWN | Pending implementation/qualification; historical inputs retained |
| ufs2 | UFS2-CRYPTOMATOR | Pending implementation/qualification; historical inputs retained |
| ufs2 | UFS2-PRODUCT | Pending implementation/qualification; historical inputs retained |
| ufs2 | UFS2-SHUTDOWN | Pending implementation/qualification; historical inputs retained |
| hammer2 | HAMMER2-CRYPTOMATOR | Pending implementation/qualification; historical inputs retained |
| hammer2 | HAMMER2-CANDIDATE | Pending implementation/qualification; historical inputs retained |
| hammer2 | HAMMER2-SHUTDOWN | Pending implementation/qualification; historical inputs retained |
| ntfs | NTFS-CRYPTOMATOR | Pending implementation/qualification; historical inputs retained |
| ntfs | NTFS-DELIVERY | Pending implementation/qualification; historical inputs retained |
| ntfs | NTFS-SHUTDOWN | Pending implementation/qualification; historical inputs retained |
| exfat | EXFAT-CRYPTOMATOR | Pending implementation/qualification; historical inputs retained |
| exfat | EXFAT-SHUTDOWN | Pending implementation/qualification; historical inputs retained |
| exfat | EXFAT-CANDIDATE | Pending implementation/qualification; historical inputs retained |
| zfs | ZFS-CRYPTOMATOR | Pending implementation/qualification; historical inputs retained |
| zfs | ZFS-SHUTDOWN | Pending implementation/qualification; historical inputs retained |
