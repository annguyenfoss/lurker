- FreeBSD
  - UFS1
    - Completion: **3/5**
    - Completion judgement: Installed native and directory methods already pass normal UFS1 persistence. Real Cryptomator execution, its affected product qualification and broader shutdown qualification remain substantial engineering work; compilation and fake-resource controls cannot close them.
    - Filesystem support: **4/5**, fixed finalized ceiling; unchanged.
    - Remaining works:
      - **FREEBSD-CRYPTOMATOR-REAL:** Refresh the narrow resource preflight and run the retained real mounted pilot, including payload persistence, native FSID close and busy retry.
      - **UFS1-CRYPTOMATOR-PRODUCT:** After the pilot establishes the route, finish retained UFS1 backing integration and affected shipped-package/CLI/helper/desktop qualification. FreeBSD Cryptomator admission remains disabled.
      - **FREEBSD-SHUTDOWN:** Complete the retained broader ordinary shutdown qualification, including applicable UFS1 methods; preserve the distinction between failed stock shutdown and the scoped configured-service success.
    - Complexity:
      - **FREEBSD-CRYPTOMATOR-REAL — High:** First real execution joins Java FFM/FUSE, CryptoFS, authenticated Rust/Java close and native mount ownership. Current controls exercise fake resources or compile/list only.
      - **UFS1-CRYPTOMATOR-PRODUCT — High:** Provider/control code exists, but actual UFS1 backing behavior, support gates, package contents and both frontend paths still need to agree on normal and failed lifecycle behavior.
      - **FREEBSD-SHUTDOWN — High:** The larger cohort actually stalled. Nested folder/filesystem/encryption teardown ordering needs ordinary documented configuration and broader qualification; a small configured reboot does not cover it.

Evidence was independently inspected against source HEAD
`25d480a92052551cc7b61a7ca9bef9417a4af684` and fresh SSH observations beginning
**2026-11-27 18:59:51 UTC** on `adjutant@freebsd-core-01`.

**Completed scope and actual receipts.** The installed manifest still identifies
`d601bc5c4d2af95ecf24145829d7c282a8284791`. Fresh hashes match CLI
`7844aaf653305ad696aa0ba2272d9c705f6abd484de8787c268da0835267e751`, helper
`38c4682c6a3c4fcf75ae59b2b50d3a8a403bfef20a75dfe49d8d19d9c90e7588` and
desktop `400bb6e30cc218221883b34501ea8b75b227a38a6eded9455f21785f33763f16`.
The actual remote UFS1 receipts establish:

| Scope | Methods | Inspected fixture identifiers |
| --- | --- | --- |
| File containers | GELI, VeraCrypt | `lurker-fs-cli-2snp5xxa`, `lurker-fs-cli-by5ajib5` |
| File-backed directory filesystem | PEFS, gocryptfs, CryFS | `lurker-fs-cli-tkwkgwj8`, `lurker-fs-cli-shbeq72n`, `lurker-fs-cli-2vkimkpf` |
| Physical partitions | GELI, VeraCrypt | `final-device-geli-ufs1-4e0afb63e5` (`vtbd3p2`), `final-device-veracrypt-ufs1-cefdb4dd33` (`vtbd3p9`) |
| Physical-backed directory filesystem | PEFS, gocryptfs, CryFS | `lurker-fs-cli-lh4prmtv`, `lurker-fs-cli-ccpy25rc`, `lurker-fs-cli-7rqf8oly` |

All ten receipts record successful create/open/normal-close/reopen operations
and five final hashes matching the append phase. Disk receipts live under
`/srv/lurker-fresh-20261127/fixtures/`; copied directory receipts remain readable
under `/srv/lurker-fresh-20261127/directory-evidence/` while backings are closed.
Representative raw create/last-close logs agree with their receipts.
The GELI `native-features.json` records an actual writable native `ufs` mount,
`dumpfs` magic `11954 (UFS1)`, soft updates enabled and soft-update journaling
disabled. Current `bsd/freebsd/filesystems.rs` still uses native
`newfs -O 1 -U`; comparison with installed `d601bc5` shows no change to that
UFS1 formatter. Shared managed-close changes landed in `a5be4e1`; the opt-in
real pilot is `60871d5`, not a completed storage test.

Local receipts are indexed by
`target/goal-validation/native-fresh-20261127/hosts/freebsd/cases/container-final-expanded-d601bc5.json`
and `device/final-direct-d601bc5.json`. The inspected
`validation/recovery-unique-audit.json` records UFS1 physical/backing recovery,
actual UID 1300 nonce access and UID 65534 denial. Native/PEFS full PDFs were
root-written; those separate nonce controls do not relabel the original writer.
Recovery after the failed shutdown is not ordinary reboot credit.

**Retained technical gates.** The failed shutdown console at
`validation/shutdown-observation-20261127T010848Z/console.png` visibly ends with
an unrecoverable I/O failure and suspended VeraCrypt/ZFS pool after buffers sync.
This is an actual shared shutdown failure, not a new UFS1-specific defect.
`validation/freebsd-shutdown-service-reboot-result.json` and its retained console
record a later successful, explicitly configured single VeraCrypt/ZFS plus
gocryptfs reboot with real caller payloads. That does not establish a broader
UFS1 cohort pass. The opt-in service source (`0bdbfb2`) remains available; its
activation paths are absent now, as the scoped proof deliberately reverted them.

Cryptomator's latest real-controller raw compilation/list logs under
`build/cryptomator-real-compile-freeze2-v2/` show successful compilation and an
ignored-test listing, not execution. Its actual test binary still hashes to
`79ceaf5d5e4ba949290690b7c8a8da4037a160e2a346b93525266cee96ceb1a6`.
The prepared image and launcher remain present; the real pilot evidence
directory `/srv/lurker-fresh-20261127/cryptomator-real-pilot-v1` remains absent.
`folder.rs` and `model.rs` still exclude ordinary FreeBSD Cryptomator support.
The earlier preflight memory refusal is superseded by actual 8 GiB host RAM;
it is no longer a resource-maintenance task. Root and `/tmp` currently have
2,187,202,560 bytes free, only 39,718,912 above the 2 GiB floor, so execution
still needs its retained fresh capacity check.

**Active/stopped state.** FreeBSD kernel and userland are 15.1-RELEASE-p7;
boot identity remains `1795775080.353206`. The host has no observed Java,
Cargo/rustc, guardian, LKL, encryption-engine or Lurker worker. Root-authorized
`mdconfig -l` is empty, the native session registry is empty, and mounts/pools
show only the healthy base root/build storage. The folder namespace retains two
old session-prefixed records for ext4 failures, with historical process births;
neither is UFS1 work or an active process. Cryptomator and shutdown work are
pending, not running. Dirty FreeBSD guardian service/platform WIP concerns the
separate Btrfs/XFS route and supplies no new UFS1 pass or task.

**Limits.** This was a read-only assessment: no builds, tests, mounts, signals,
reboots or host changes. Inspection covered representative raw logs and all
material latest gates above, not every historical log. Unlocated supplemental
namespace proof does not reopen completed work. Native UFS1 needs no invented
kernel patch; unrelated cut kernel experiments stay excluded. The fixed 4/5
support ceiling and settled method restrictions remain unchanged.
Private observation transcripts, source/evidence hashes and the machine-readable
assessment are under
`target/goal-validation/pair-progress-20261128/freebsd/ufs1/`.
