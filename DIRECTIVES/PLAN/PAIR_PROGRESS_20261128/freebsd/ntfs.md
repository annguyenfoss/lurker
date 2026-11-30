- FreeBSD
  - NTFS
    - Completion: **3/5**
    - Completion judgement: Substantial Cryptomator integration and qualification remain. The first real mounted pilot has not run, production admission is disabled, and the resulting method/package/frontend and broader shutdown qualification remain technical work. Existing NTFS routes already work; their settled PEFS/CryFS restrictions do not create new implementation tasks.
    - Filesystem support: **4/5**, the immutable finalized capability ceiling.
    - Remaining works:
      - **NTFS-CRYPTOMATOR:** Refresh launch capacity, execute the retained real managed-close pilot, resolve demonstrated application integration failures, then qualify actual Cryptomator on NTFS backing storage before product admission.
      - **NTFS-DELIVERY:** After that integration, qualify the affected CLI/helper/desktop and packaged artifacts against a frozen candidate, retaining source, private runtime and prerequisite identities. Existing installed-method passes remain complete in their recorded scope.
      - **NTFS-SHUTDOWN:** Finish retained broader ordinary shutdown/reopen qualification for the applicable NTFS methods with the reviewed administrator setup. The small VeraCrypt/ZFS plus gocryptfs reboot does not cover NTFS or the failed larger cohort.
    - Complexity:
      - **NTFS-CRYPTOMATOR — High:** Native ABI/provider and authenticated close components exist, but no real vault has established startup ownership, payload persistence, busy retention and successful native worker/engine disposal together. Compilation and fake-resource interoperability cannot settle those integration points.
      - **NTFS-DELIVERY — Medium:** Reuse the established native staging/install and frontend paths; the remaining work is bounded candidate integration and affected-route validation after the pilot, rather than rebuilding already qualified NTFS support.
      - **NTFS-SHUTDOWN — High:** Validate ordered directory/outer-encryption teardown and normal reopening across the retained methods. The original 33-fixture shutdown stalled; one configured two-layer cohort passed, leaving a real lifecycle qualification boundary.

Observed through this pair's own read-only SSH inspection at 2026-11-27T18:59–19:03Z
(2026-11-28 Asia/Saigon). Assessed product-source baseline:
`25d480a92052551cc7b61a7ca9bef9417a4af684`; concurrent later report commits do
not supply new native product evidence. No builds, functional tests, probes,
mount changes or host changes were performed.

## Evidence and completed scope

The live host is FreeBSD 15.1-RELEASE-p7 amd64 GENERIC, boot identity
`1795775080.353206`, with 8,541,143,040 bytes RAM. Observed free+inactive memory
was 7,789,412,352 bytes. Root and `/tmp` each had 2,187,202,560 available bytes,
only about 39.7 MB above the separate 2 GiB launch floor. The former memory
refusal is stale; a launch still needs a current capacity check. Evidence:
`target/goal-validation/pair-progress-20261128/freebsd/ntfs/ssh-preflight.txt`.

The installed CLI/helper/desktop retain the `d601bc5c4d2af95ecf24145829d7c282a8284791`
cohort. Freshly read SHA-256 values are respectively
`7844aaf653305ad696aa0ba2272d9c705f6abd484de8787c268da0835267e751`,
`38c4682c6a3c4fcf75ae59b2b50d3a8a403bfef20a75dfe49d8d19d9c90e7588`, and
`400bb6e30cc218221883b34501ea8b75b227a38a6eded9455f21785f33763f16`.
The actual retained native package install-cycle receipt still reports passed:
`/srv/lurker-fresh-20261127/logs/package-host-fuse-install-cycle-d601bc5.json`,
SHA-256 `42c2151a51f8e25d5a1bc43524ac37e4d952b1349a5e22901c2c4c545288868e`.
These qualify their historical candidate, not every later source change.

| NTFS role | Independently inspected result |
| --- | --- |
| GELI inner, file and physical partition | Installed create, three opens, write/append/final five-hash verification and normal close passed. Physical source `/dev/vtbd3p5`. |
| VeraCrypt inner, file and physical partition | Same installed payload/persistence lifecycle passed. Physical source `/dev/vtbd3p12`. |
| gocryptfs backing, file-backed and physical NTFS | Installed caller-UID-1300 write/append/reopen lifecycles passed with five matching final hashes and no remaining mount. |
| PEFS backing | File-backed and physical attempts fail with nested-write `EBADF`; native PEFS without the product metadata symlink independently reproduces it. Settled restriction. |
| Bundled CryFS backing | Initialization fails; matched unmodified upstream CryFS passes. Durable hard-link publication returns `EIO`; native no-replace rename to an absent name returns `EOPNOTSUPP`. Settled restriction. |
| Cryptomator backing | Prepared provider/runtime and compile-only pilot exist; no real mounted pilot or admitted product route. Retained integration work. |

Fresh remote reads of `/srv/lurker-fresh-20261127/container-final-expanded.json`
(SHA-256 `d35a9c3e2ef998d8fb9c747d37c21a41a722c0e4d3012da2c92b8ae172426a8f`),
`device-final-direct.json` (`b4fae8d917d5b91a295809aee5aea3d716c47bfe3d3a4723aeec571e6ac5b7be`)
and `device-final-directories.json`
(`34c4dc3a9b111c07db04d6d94a83dd3b35fa472fca1e4f74ad29fea59cbfa9f3`)
confirm those distinct outcomes. Individual GELI file receipt
`fixtures/lurker-fs-cli-e2g6hsjf/result.json` and VeraCrypt receipt
`fixtures/lurker-fs-cli-kkedt2q2/result.json` retain matching append/final hashes.
Their actual `06-unmount.log` files say normal native close succeeded; GELI's
`00-create.log` records successful creation. Private remote extracts are in
`ssh-receipts.txt` and `ssh-ntfs-raw-evidence.json` alongside this pair's JSON.

The native restriction is additionally retained in
`fixtures/publication-controls-1795730212/ntfs/result.json` and the later
`fixtures/native-ntfs-mount-options-1795736666/{direct_io,use_ino,direct_io-use_ino}/result.json`.
This pair freshly read all three later receipts: every option retains hard-link
`EIO`, absent-target no-replace `EOPNOTSUPP`, and successful directory fsync.
`ssh-options-results.json` records the exact hashes. No speculative FreeBSD
kernel RENAME2 work is retained under the scope reconciliation.

Current code preserves the qualified NTFS route: commit `68b768c` disables
the documented optional UBLIO cache only for trusted native `mkntfs`/`ntfs-3g`
calls in `crates/lurker-core/src/bsd.rs`. The FreeBSD filesystem adapter uses
the actual decrypted provider geometry and caller UID/GID with `umask=077`.
The recorded native profile provides fixed ownership/private modes; chmod
changes and additional ACL entries are unsupported in that tested mount profile.
LUKS1/LUKS2 have no qualified native FreeBSD create/RW provider in the retained
scope; other OS-native crypto methods are inapplicable, not pending NTFS ports.

## Why remaining engineering is substantial

History includes the genuine FreeBSD provider/normal-close worker integration
(`a4663c0`), managed core/Java interoperability (`a5be4e1`) and opt-in real pilot
(`60871d5`). Current `folder.rs` and `model.rs` still restrict public Cryptomator
support to Linux/macOS; `scripts/stage-unix.py` excludes FreeBSD Cryptomator.
The native provider README explicitly separates its ABI/fake-resource controls
from mounted product admission. This is ordinary userspace integration; the
uncommitted FreeBSD LKL guardian work concerns other filesystems and is not an
NTFS prerequisite.

The pair freshly read
`/srv/lurker-fresh-20261127/cryptomator-real-compile-freeze2-v2/result.json`:
`passed_compile_and_list_only_no_real_test`, `real_tests_executed=false`.
Its compiler stderr and ignored-test list corroborate `--no-run` and listing,
not execution. The compiled binary still hashes to
`79ceaf5d5e4ba949290690b7c8a8da4037a160e2a346b93525266cee96ceb1a6`.
Its frozen managed source hashes exactly match current `managed.rs`
(`85ca2e19009a82bf9b25938f5ebbc1d6615669fb5e0828dfae2fc545589de869`)
and `managed_real.rs`
(`b0d112c8d2812759de66a7e96f12d1ac1aa19b0b9a3d004fde43dadec94f92ac`).
The planned `/srv/lurker-fresh-20261127/cryptomator-real-pilot-v1` is absent.
No real pilot failure after RAM maintenance is claimed.

Broader shutdown remains genuinely unfinished. The executed harness and
`validation/recovery-preserved-receipts/reboot-final-state-v2.json`, together
with the preserved shutdown observation, record the prepared 33-fixture cohort
and failed whole-guest shutdown. Subsequent clone recovery includes NTFS hash,
caller-access and foreign-denial successes; it is recovery, not normal reboot.
The actual retained console image shows the suspended VeraCrypt/ZFS pool and
also an NTFS FUSE inode/nodeid warning. Historical native NTFS logs contain the
same warning alongside passing payload flows; it is not recast as an NTFS
shutdown failure or a newly queued kernel repair.
The separate `validation/freebsd-shutdown-service-reboot-result.json` and actual
`validation/service-reboot-console.log` prove ordered inner/outer closes and
`Rebooting` for one VeraCrypt/ZFS plus gocryptfs cohort. The fresh remote
`shutdown-service-reboot-state.json` still identifies only that opt-in success.
It does not settle the NTFS rows or all-method final-candidate shutdown gate.

## Active state and limits

No relevant Java, Lurker, directory engine, LKL, guardian or build process was
observed. Root's native session registry was empty, root `mdconfig -l` returned
no attachments, and only the system/build pools were active. No test plaintext
mount appeared. The opt-in shutdown rc.d file, rc.conf.d activation and recorded
target list are absent. Work is retained and stopped, not running.

This review read actual remote receipts and representative raw logs, current
code/history, executed payload/device/reboot harnesses and the historical
package/helper/frontend records. The helper file/device examples inspected are
UFS2 and the GUI records are shared platform evidence; neither is relabeled as
an NTFS-specific frontend pass. Some directory receipt/log paths lie inside
currently closed encrypted backings; their external aggregate copies were read
without reopening storage. The payload harness proves its recorded persistence
scope; incomplete supplemental namespace indexing adds no new chore and does
not reopen settled work. No current-branch native qualification is inferred
from the older installed package or from primitive controls.
