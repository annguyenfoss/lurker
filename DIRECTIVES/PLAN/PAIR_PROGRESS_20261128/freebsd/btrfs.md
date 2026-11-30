- FreeBSD
  - Btrfs
    - **Completion: 3/5**
    - **Completion judgement:** a native writable external driver and extensive custody/IPC primitives are demonstrated, but the service candidate is uncompiled source and standalone lifecycle, real worker/core-session admission and encrypted product/package qualification remain substantial engineering.
    - **Filesystem support: 2/5 (fixed).** This is the finalized researched ceiling. Native formatter/writable-driver controls exist; product create/write admission remains disabled. It is not a target to raise through this assessment.
    - **Remaining works:**
      - `BTRFS-SERVICE-COMPOSITION`: Review and commit the preserved phase-A guardian source, compile it natively and execute its eleven dummy-worker cases plus affected primitive regressions. No native service compilation/result currently exists.
      - `BTRFS-CUSTODY-LIFECYCLE`: Implement standalone bootstrap/finalization and ACK policy, root-to-caller worker transition, character-provider custody, actual native ready/global-FSID-absence callbacks, and integration with the real LKL worker. Keep failed wait, flush, close and persistence results sticky and retain custody.
      - `BTRFS-CORE-ADMISSION`: Wire the guardian binding and authenticated live completion into the shared BSD Session/Registry and create/mount/normal-close/recovery lifecycle, with source/provider/process/status/boot identities and trusted external FUSE provider validation. Replace the existing guarded path only after this authority is demonstrated.
      - `BTRFS-PRODUCT-QUALIFICATION`: Qualify actual encrypted Btrfs creation and read/write lifecycles through the applicable GELI/VeraCrypt container routes, followed by scoped device routes, ordinary reboot persistence, caller access and affected failure cases. Existing standalone/GELI driver controls do not qualify these product paths.
      - `BTRFS-RELEASE-FRONTENDS`: Stage and qualify the resulting exact candidate package, CLI and desktop/helper flows with documented administrator-installed prerequisites, and reconcile guarded/stale product wording with the admitted behavior.
    - **Complexity:**
      - `BTRFS-SERVICE-COMPOSITION` — **Medium**: The composition and focused test source already exist with frozen hashes, so the first step is a bounded native integration gate; failures may still expose state-machine or credential-stream defects.
      - `BTRFS-CUSTODY-LIFECYCLE` — **High**: The source currently accepts only login-user regular files and has no standalone exit/ACK contract. Real provider custody and privilege changes must preserve owned wait and storage ordering across failures.
      - `BTRFS-CORE-ADMISSION` — **High**: The current Rust module supplies auxiliary status leases only. Journal recovery and authenticated guardian RPC must be integrated without releasing an encrypted mapping from clean-looking status bytes or vanished processes.
      - `BTRFS-PRODUCT-QUALIFICATION` — **High**: A representative native driver route is proven, but actual product lifecycle, encryption/source-kind integration and reboot/failure behavior must be exercised against one candidate; this is substantial qualification, not a receipt edit.
      - `BTRFS-RELEASE-FRONTENDS` — **Medium**: The architecture and packaging machinery exist; package/source provenance and helper/UI lifecycle checks follow the changed admission path and cannot be credited from the older installed binaries.

Observed independently at 2026-11-27T18:59:25.518618+00:00. Product baseline before this documentation round:
`25d480a92052551cc7b61a7ca9bef9417a4af684`; observed repository HEAD:
`8fa46d67ff4e6f3b9f2e45a0da44e51d0ea8eafb`. Parallel report commits do not qualify product changes.

Evidence and completed scope

- Current `crates/lurker-core/src/bsd/freebsd/filesystems.rs` excludes Btrfs at create validation and refuses writable Btrfs/XFS mounts. It retains formatter preparation (fresh empty NTFS → `ntfs2btrfs`) and exact positive 512-byte provider geometry checks. The writable external tool is not selected by these product paths. `freebsd/lkl.rs` contains private status-lease/parser primitives; `bsd.rs` has no persisted guardian lease or live-completion consumer. Its module comment explicitly says a visible record cannot authorize teardown.
- History reviewed includes formatter preparation `25f876d`, live-completion guard `e8f7143`, checked-halt `b432db4`, status persistence `68a1ea3`, accepted-peer validation `959232d` and endpoint custody `b27c02d`. Those commits establish incremental primitives, not a completed product mount route.
- Actual final12 archive `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/lkl-driver-final12/lkl-final12-evidence.tar.gz` has SHA-256 `db3d520a847fa137c5e76555645dbe8c285ebe8127979fbb32dc448d233050ca`. Inspected Btrfs command logs contain real UID/EUID-1300 write/append/verify hashes for regular-file and GELI-512 controls, with final driver exit 0 and drained identities. The GELI verify decoded trace shows native `DIOCGFLUSH`. Existing final12 unit log reports 12 passed. The separately read one-shot result preserves application EIO, later successful fsync, normal OS unmount and driver exit 1/final error; it is a diagnostic failure-propagation control.
- Fresh SSH verifies `/usr/local/sbin/lklfuse-host-io` is root-owned mode 0555 with tested hash `0535ad961bbbb06997586465288fdd47fc782b7a34f326b8e31116caecce93df`. Retained GELI Btrfs verify log and final-status hashes match the local manifest. Raw endpoint-v2 `1.log` reports 75 passing socket-custody checks; this uses local sockets/dummy clients only.
- `guardian-service.h`, incremental `guardian-platform.h` and the eleven-case control source match the preserved `build/guardian-service-phase-a-1/source-inputs-2.json` hashes. The service/control remain untracked and platform glue is dirty. This source only accepts login-user regular files, requires supplied ready/absence callbacks and explicitly omits standalone bootstrap/finalization/ACK. The common runtime retains RETIRED for replay. No native compile/run receipt was found; its named remote service directory is absent. Existing endpoint regressions do not validate this later platform delta.
- Formatter attempt 2 retains its native 2 focused and 159 workspace passes (13 ignored); attempt 1's E0308 failure remains historical. They verify preparation behind guards. No new test ran in this assessment.

Active/stopped state

FreeBSD reports 15.1-RELEASE-p7 amd64 GENERIC, boot
`1795775080.353206`. Fresh process inventory contains no guardian, LKL, Cargo,
Rust or Lurker worker. Mount inventory contains no fixture/FUSE mount; MD inventory
is empty. Scoped root-key SSH confirms `/var/run/lurker-bsd` is empty. No pair job
is active; retained engineering is unstarted/held, not running under a stale label.

Limits and eligibility

The official Ports inputs and documented build adaptation remain admitted by
`DIRECTIVES/PLAN/KERNEL_SCOPE_RECONCILIATION_20261128.md`. Remaining work above is
application/service integration with existing facilities. Cut kernel inventions
are not retained tasks. The initial root-owned status read was denied to the
login account, then verified by a scoped read using the existing authorized root
key. No credential or device-content inspection was performed.

Raw private observations, source hash comparison, sampled payload/trace logs and
structured assessment are under
`target/goal-validation/pair-progress-20261128/freebsd/btrfs/`. The historical
archive was sampled rather than replayed. Native controls, old installed CLI/helper
hashes and current dirty source are distinct; there is no independently established
Btrfs Lurker create/write, product reboot, device, package or frontend pass.
