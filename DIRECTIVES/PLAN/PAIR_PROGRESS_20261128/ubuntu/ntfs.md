# Ubuntu / NTFS — independent progress assessment

- Ubuntu
  - NTFS
    - **Completion: 4/5**
    - **Completion judgement:** Minor delivery and affected qualification remain. The shared fix is committed, but Ubuntu still runs the preceding e927 package and its four NTFS namespace scopes remain explicitly held. Real package/product work remains, so 5/5 would be premature.
    - **Remaining works:**
      - **NTFS-CANDIDATE:** Release/install an Ubuntu native package containing `4cdd3e6`; bind deployed CLI/helper/desktop hashes to the corrected source.
      - **NTFS-VERIFY:** Finish bounded affected-product checks for fresh-root privacy, actual caller/foreign-user access, normal close/reopen and preservation of existing filesystem metadata on ordinary open, using that corrected package.
      - **NTFS-NAMESPACE:** Complete the four held native/gocryptfs/CryFS/Cryptomator scopes with the existing eleven-action mounted namespace probe and candidate identities.
    - **Complexity:**
      - **NTFS-CANDIDATE — Low:** Existing Ubuntu packaging/delivery path; the shared application correction already exists.
      - **NTFS-VERIFY — Moderate:** Security and persistence receipts must bind actual native mounts, caller/foreign I/O and the distinction between new and existing roots across affected product routes. No new driver or filesystem implementation is indicated.
      - **NTFS-NAMESPACE — Low:** Four bounded scopes reuse the frozen probe and established engines, with ordinary admission/identity/close checks.
    - **Filesystem support: 4/5** — immutable finalized score from `LAST_STATUS_BEFORE_GOL_CRASH.md`. The established native route has Create + Read/Write and persistence evidence. Pending correction/held checks concern Completion; this assessment does not recalculate the capability ceiling.
    - **Status:** Historical native file/device and folder-backing workflows pass within their recorded scope; Ubuntu deployment and qualification of the fresh-root correction remain incomplete.
    - **Completed:** Shared create-only correction, retained Ubuntu payload/device/reboot receipts, and this independent source/log/SSH assessment.
    - **In progress:** None observed. The three remaining items are retained work, not active jobs.

## Source and artifact evidence

Inspected source HEAD `c3c8e926be1e3916569a7b6a246077234225c8d1`, relevant history and current dirty paths. `4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c` is the only change since e927 in `linux_workflow.rs`/`system.rs`. Its `format_filesystem` NTFS branch initializes only freshly formatted roots using the chosen native driver. `initialize_native_root` verifies the mounted descriptor identity, caller UID/GID, mode 0700 and sync before normal unmount. Ordinary mount retains UID/GID/mask selection without calling that initializer. Neither relevant source file has an uncommitted diff; existing dirty directive/usage changes concern FreeBSD geometry.

Fresh read-only SSH to `adjutant@ubuntu-core-01`, observed through `2026-11-27T18:59:24Z`, found Ubuntu 26.10, kernel `7.3.0-11-generic`, boot `83796410-96aa-48a2-a37c-1d161b3e6848`. Installed package remains `0.1.0+native20261127.e927e40`; its actual hashes match the retained `native-install.json`:

| Product | SHA-256 |
| --- | --- |
| CLI | `f2b2503089acd384ceb3d8c4793e8f60829a35944e0bd2bd915cb8304a80116a` |
| Helper | `49d0e3e04bdf85ab9ec2c5e2643d25cfaaba636055236a36745c2a1f52efe460` |
| Desktop | `588349ab339779e3fdacf4ecd495d5dbbcb470e2b52ded315597d5ad7bb56518` |

That installation predates `4cdd3e6`; its package SHA-256 is `70817ff6dea469bfe2e33fd037d54f79167afefbed42f1607e40eb89c87ef3dd`. Host NTFS prerequisites include `ntfs-3g` version `1:2026.7.7-2` and the native `ntfs3.ko.zst` for the running kernel, srcversion `AF7E4390A1A30A97F93A91E`. No module was loaded or capability workflow launched during this review.

The separate shared-fix receipt `hosts/opensuse/build/ntfs-root-candidate-1/source-equivalence-4cdd3e6.json` verifies only the executed `linux_workflow.rs` file against the committed fix (SHA-256 `7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35`). The actual `first4-result.json` contains passing product/foreign-access results under its original e71-base-plus-overlay identity. Those receipts explain why implementation is small; they are not Ubuntu deployment or qualification.

## Retained Ubuntu functional scope

All following paths are beneath `target/goal-validation/native-fresh-20261127/hosts/ubuntu/`:

- `validation/reboot-cohorts/07-ntfs/manifest.json`: six original `67894f6` cases, covering LUKS2/LUKS1/VeraCrypt NTFS inner filesystems and gocryptfs/CryFS/Cryptomator on native NTFS backing. All six record read/write mounts, normal close/reopen, matching five updated payload hashes after ordinary reboot, zero failed cases and final normal closure. CLI hash is `dca53903837f75aef85a277837dfbc17a49b753825cf88e8721a5f096f7f35e0`, distinct from installed e927.
- Fresh SSH independently read that remote manifest (SHA-256 `272a6fcc97104dd90b5aff6afd03acda33be8da3aa568bdafae176d8e633fd76`) and its raw `logs/ntfs-luks-inner-6-mount.log` / `-7-unmount.log`. They show actual NTFS detection, mount and ordinary mapper close. Pre/postboot identities are `2a3c423f-6786-4f02-8419-fa4d2e908e0f` / `0406e184-32bd-493f-84af-ae2adc7b3c01`.
- `device/inner.json` has three passing NTFS native-device workflows; each has seven zero-exit create/open/close operations and actual `ntfs3 rw` mounts. `device/backings.json` and `device/evidence/physical-67894f6-backings/directory-ntfs/*/result.json` record all three folder engines passing on `/dev/vdc1`, updated-hash equality and no remaining mount. These are the original 678 artifacts, not correction tests.
- `build/mounted-namespace-0071bd8/run-fresh-namespace.py` explicitly excludes `ntfs-native`, `ntfs-gocryptfs`, `ntfs-cryfs`, `ntfs-cryptomator`. Fresh SSH verified the actual terminal manifests and `mounted-namespace-0071bd8/final-audit.json` on e927-build-storage. Audit SHA-256 `31035c1cab1de9206f42f2c33920af40c77bde3ee251ac2408ee888846ae3650` agrees locally/remotely and records four held NTFS scopes. The separate UFS2 failure in that audit is not a NTFS failure.

## Active state and limits

Fresh process/mount/mapper/loop-backing and user-session inventories found no active Lurker/backend job or owned storage handle. Only the retained evidence/build ext4 disks remain mounted. The old hold is coordination state, not evidence that Ubuntu cannot create or use NTFS.

No tests, builds, backend probes, host changes or cleanup were performed. Earlier successful 678 ciphertexts were reclaimed according to the later controllers; historical receipts are preserved without pretending those fixtures were re-executed. This review did not newly exercise Ubuntu foreign-user behavior or claim an Ubuntu reproduction of openSUSE's defect. No additional kernel work is required by the retained tasks; cut experimental routes remain cut.

Fresh SSH outputs, local receipt extracts and the required structured assessment are under `target/goal-validation/pair-progress-20261128/ubuntu/ntfs/`; `assessment.json` hashes the inspected evidence. Documentation-only checks apply to this report.
