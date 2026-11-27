# FreeBSD → exFAT

- **Completion:** 3/5
- **Completion judgement:** Substantial retained Cryptomator integration and mounted qualification remain. Existing GELI, VeraCrypt and gocryptfs lifecycles pass, but the real Cryptomator pilot has never run, ordinary support remains disabled, and broader shutdown qualification is unfinished. This is engineering work, not only evidence consolidation.
- **Filesystem support:** 4/5 — immutable finalized capability ceiling. Native exFAT supplies Create + Read/Write with fixed mount ownership/modes; PEFS backing and bundled CryFS publication restrictions remain settled limitations.
- **Remaining works:**
  - **EXFAT-CRYPTOMATOR:** Run the prepared real native pilot after refreshing resource admission; resolve any actual mounted-provider, authenticated normal-close and busy/retry findings, finish ordinary core/provider integration, and qualify the retained exFAT backing scope. Fake-resource interoperability and compiling an ignored pilot are prerequisites, not mounted passes.
  - **EXFAT-SHUTDOWN:** Complete the already-retained broader ordinary shutdown/reopen qualification for the eligible exFAT methods with the supported administrator setup. Preserve the failed 33-fixture shutdown and the narrower configured VeraCrypt/ZFS plus gocryptfs reboot as separate results.
  - **EXFAT-CANDIDATE:** After the shared backend changes, freeze a native candidate and complete affected method, CLI/helper/desktop and package qualification, then reconcile its report. Preserve the existing installed candidate's passing results under their original identity.
- **Complexity:**
  - **EXFAT-CRYPTOMATOR — High:** Genuine FreeBSD Java/FUSE ABI and managed-close primitives exist, but actual mounted storage, native FSID close, failure retention and safe ordinary admission still need a complete product lifecycle. This crosses the provider, Java worker and Rust session boundary.
  - **EXFAT-SHUTDOWN — Medium:** An existing normal-close rc.d mechanism and one configured reboot provide a concrete route. Broader backend/dependency ordering and persisted caller data must still be demonstrated; a service cannot veto OS shutdown after busy-close refusal.
  - **EXFAT-CANDIDATE — Medium:** Existing native build/package/frontend procedures can be reused, but the final changed backend must be exercised from consistent candidate artifacts. The historical package pass does not qualify later source.

## Independently inspected evidence

Assessment source: `9e8ee918ad2649b36d9e443931b3cf580c75fdd5`; relevant core,
pilot and Cryptomator builder files are unchanged from pre-round source
`25d480a92052551cc7b61a7ca9bef9417a4af684`. The concurrent dirty FreeBSD LKL
guardian composition is source-only work for another driver route; exFAT uses
the existing native formatter and `mount.exfat`, not that LKL route.

Runtime evidence paths below are relative to
`target/goal-validation/native-fresh-20261127/hosts/freebsd/` unless absolute;
source paths are relative to the repository root.

- `cases/container-final-expanded-d601bc5.json`: exFAT GELI fixture `lurker-fs-cli-3ex40r1f` and VeraCrypt fixture `lurker-fs-cli-p8zxd1z8` each pass seven create/open/normal-close operations; all five final hashes equal the append hashes. Their actual remote receipt SHA-256 values freshly match `1b491e480fb2f0bb582bd0d2e66c131b4bd6cc42cae4634177fdaaee340c7589` and `4b44d2c091a985a0ac4aceff856a70aab09bd8487f81905f80d5128d230c6483`. Actual GELI create/final-close logs were read over SSH.
- `device/final-direct-d601bc5.json`: GELI `/dev/vtbd3p6` and VeraCrypt `/dev/vtbd3p13` each pass seven lifecycle operations, including Auto reopen and final five hashes. Fresh SSH located both physical fixtures and read their successful final normal-close logs. Remote receipt hashes are `41af5094f1729fd1aa90cd18825466a662394b8a06ac6b19eeb1f4af8aedd0c3` and `cbfae896d3166983e553ee8ef7f8f1e0f86a1290ac376a356af0158255d9695c`.
- `cases/applicability-installed-d601bc5-with-recovery.json`: gocryptfs passes on file-backed and physical exFAT; both PEFS and CryFS fail on both backing types. Direct full payloads used UID 0; gocryptfs used UID 1300. Subsequent caller nonce/foreign-user denial and clone recovery are separate evidence, not relabeled caller-written full payloads or ordinary reboot passes.
- Fresh raw `/srv/lurker-fresh-20261127/directory-evidence/lurker-fs-cli-tcwv7ceu/00-create.log` reports PEFS profile publication `ENOSYS`. The independent native control in `collected/fixtures/native-pefs-backing-1795726901/exfat/result.json`, whose harness omits that profile symlink, instead fails payload lookup with `ENOENT`. Removing the symlink alone cannot establish PEFS/exFAT support.
- `collected/fixtures/publication-controls-1795730212/exfat/result.json` and its executed harness identify matched upstream CryFS success and bundled failure. Fresh raw bundled `write.log` says `publish new encrypted block: Function not implemented`; upstream `verify.log` records a normal start/stop. Native hard links return errno 78; absent-name and all racing no-replace renames return errno 45. Current `native/folder/cryfs/fsyncdir.patch` uses `link()` for durable new-block publication. The CryFS failure is product-specific, but the settled route restriction does not authorize invented FUSE RENAME2 kernel work or weakened publication.
- `build/cryptomator-managed-core/native-v3/native-java-rust-interop.log` explicitly marks all four cases `fake_only=true`, including retained sticky failure and separately labeled manual test cleanup. `build/cryptomator-real-compile-freeze2-v2/` raw compile/list logs show compilation and 15 ignored names only. Commit `60871d5` adds the opt-in real pilot; `folder.rs:123`, `model.rs:220` and `scripts/build-cryptomator.py` still exclude ordinary FreeBSD Cryptomator admission.
- Fresh SSH finds `/srv/lurker-fresh-20261127/cryptomator-real-pilot-v1` absent. The retained pilot executable, helper JAR and launcher hashes match `79ceaf5d5e4ba949290690b7c8a8da4037a160e2a346b93525266cee96ceb1a6`, `216831ca8a3b8abadf2d5118056768423e20779ea3e788c9c68e3698dde2d65f` and `a13692eba8f3bf576e2fefe65bf6da7b7085d842fd4ebd6f5737fc9d1a664381` respectively. Prepared artifacts are not a mounted result.
- `validation/shutdown-observation-20261127T010848Z/console.png` was visually inspected: after buffers sync, the physical VeraCrypt/ZFS pool reports unrecoverable I/O failure and suspension; swap exhaustion is also visible. That cohort included exFAT, but the console does not establish an exFAT-specific cause. `validation/service-reboot-console.log` and `freebsd-shutdown-service-reboot-result.json` concern only the later explicitly configured VeraCrypt/ZFS plus gocryptfs cohort. The ordinary memory-maintenance shutdown is also a separate event.
- `validation/package-host-fuse-install-cycle-d601bc5.json` retains actual install/check/remove output for package `1c953abd084185482e21793770476b9fd414ec653fe89789ff584308516d4a45`. Fresh installed CLI/helper/desktop hashes match that candidate. Existing helper payload receipts use UFS2; they are shared frontend evidence, not separate exFAT helper payload passes.

## Completed scope and current state

The installed `d601bc5c4d2af95ecf24145829d7c282a8284791` candidate already
provides the passing exFAT container/device and gocryptfs backing lifecycles,
native source identity, normal closes, pinned payload persistence and the
recorded caller-access controls. The stable native restrictions and excluded
kernel invention remain closed; no new namespace chores are inferred from an
incomplete historical receipt search.

Own locked SSH observations at **2026-11-27 18:59:44–19:01:39 UTC** confirm
FreeBSD **15.1-RELEASE-p7**, `kern.osreldate=1501000`, boot
`1795775080.353206`, physical memory **8,541,143,040 bytes**, and root/tmp free
**2,187,202,560 bytes**. The former RAM blocker is resolved; root/tmp retain
only about 40 MB above the prepared 2 GiB floor and require a fresh execution
check. No Java/Cargo/rustc/Maven/backend job or exFAT/test mount was observed;
`mdconfig -lv` is empty and `/var/run/lurker-bsd` contains no records. The opt-in
shutdown activation files are absent. The folder registry retains failed and
old pre-boot ext4 session metadata, with no corresponding live backend/mount;
it was preserved. **Active work: none.** The real pilot and later qualification
remain queued, not running or memory-blocked.

## Limits

No test, build, backend probe, mount, reboot, cleanup or host configuration
change ran during this assessment. `geli list` was unavailable because its
module is not loaded; the idle statement above relies on the actual mount,
MD, process and registry observations. Initial guesses placing remote build
receipts under an extra `build/` component were corrected against the executed
preflight's absolute paths. Historical full payload credentials, missing
supplemental namespace observations and retained recovery receipts are not
silently upgraded into broader passes. No complete archive/cache traversal or
new upstream availability research was performed.

Own raw SSH scripts/output, compact exFAT receipt extraction and hashed local
evidence index are retained privately in
`target/goal-validation/pair-progress-20261128/freebsd/exfat/`.
