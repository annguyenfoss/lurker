- Fedora
  - UFS2
    - Completion: 3/5
    - Completion judgement: Substantial diagnosis and qualification remain. The ordinary unlink failure is directly evidenced, but the filesystem daemon's exit cause is unknown and no remedy is implemented. Earlier payload and reboot successes do not complete the four quarantined namespace scopes.
    - Filesystem support: 3/5 — immutable finalized score from LAST_STATUS_BEFORE_GOL_CRASH.md.
    - Remaining works:
      - UFS2-UNLINK-CAUSE: Establish the actual daemon failure/exit cause against the retained source and geometry using the already proposed bounded disposable-fixture investigation when authorized; preserve the original failed fixture. Distinguish the allocator hypothesis from a confirmed cause.
      - UFS2-ROUTE-RESOLUTION: Resolve the confirmed defect through an eligible driver/application remedy, or complete a precise bounded limitation assessment. Record exact inputs and provenance; do not invent or resume excluded kernel work.
      - UFS2-NAMESPACE-REQUALIFICATION: After resolution, finish the native inner scope and gocryptfs/CryFS/Cryptomator backing scopes, including protected-byte checks, deletion, directory removal and ordinary product close. Qualify affected payload/lifecycle behavior if inputs change, or explicitly close excluded scope under the evidenced limitation.
    - Complexity:
      - UFS2-UNLINK-CAUSE: High — neither the original daemon wait status nor a backtrace was captured; several allocator/bitmap assertions remain plausible, and passing layouts on other hosts do not identify this failure.
      - UFS2-ROUTE-RESOLUTION: High — there is no confirmed repair or selected ready-made remedy. The required change and its eligible scope depend on diagnosis.
      - UFS2-NAMESPACE-REQUALIFICATION: Medium — four well-defined existing scopes and harnesses remain; reliable admission depends on resolving the common backing-driver failure and retaining actual normal-close evidence.

## Evidence and independent judgement

Observed through locked, read-only SSH to `adjutant@fedora-core-01` at
`2026-11-27T18:58:33.511798+00:00` (2026-11-28 local date). Fedora Linux 45,
kernel `7.3.4-300.fc45.x86_64`, boot
`cc9d2572-2a9c-424c-bd23-36cd2811e325`. Full private observation:
`target/goal-validation/pair-progress-20261128/fedora/ufs2/ssh-observation.json`.

The local and actual remote namespace, failure-observation, recovery and initial
summary JSON files match by SHA-256. Evidence root:
`target/goal-validation/native-fresh-20261127/hosts/fedora/build/mounted-namespace/`;
remote counterpart: `/home/adjutant/.cache/lurker/fedora-mounted-namespace-0071bd8/`.

- `initial-collected/25-backing-ufs2-gocryptfs/namespace.json`, SHA-256
  `bf46fb42e1e1b016b8de73dcbd868e91bc4cd3cf58d6460ad3c974a10a648a89`:
  actual UID/EUID 1300, expected plaintext mount 246; seven successful actions,
  then `unlink-child.bin` returns EIO 5. The worker exited normally with code 1
  (`native_wait_status: 256`), rather than passing or timing out. Renames and a
  cross-parent move succeeded before deletion. This is the only admitted failed
  UFS2 namespace scope; unattempted scopes are blocked, not independently failed.
- The raw `./25-backing-ufs2-gocryptfs/unmount.log` member of
  `initial-namespace-public-receipts.tar.gz`, SHA-256
  `b5f6a0baa1ae46f6c54a42dff5e71bf613dcf4784b263a01f8a4a9d0490c02d6`,
  records refusal to inspect directory identity because the transport endpoint
  is disconnected (107). `ufs2-readonly-failure.json` records no remaining
  `fuse-ufs` process, no coredump and no matching journal entry. Those observations
  establish daemon disappearance/disconnection, not its signal, panic or exit code.
- `initial-collected/ufs2-normal-recovery.json` records ordinary plaintext
  `fusermount3 -u`, terminal gocryptfs/supervisor state, then exact disconnected
  backing `umount -i -c`. The recorded code 0 / no signal / `closed_ack: false`
  belongs to **gocryptfs**, not the disappeared UFS driver. Recovery and the
  unchanged source hash are custody evidence, not an ordinary product-close or
  namespace pass. The protected after-hashes for the failed scope remain unproven.
- The native VeraCrypt inner attempt in `06-inner-ufs2-veracrypt/namespace.json`
  failed caller admission before action zero at the old root-private fixture
  ancestry; its before/after protected manifests matched and normal close passed.
  It is not another deletion reproduction. Its caller-owned-mountpoint retry and
  both other directory-engine scopes were withheld after the genuine failure.

## Completed scope and source identities

The six container receipts embedded in
`validation/67894f6-installed-gates/ufs2-container6-678/matrix.json` independently
record passing LUKS2/LUKS1/VeraCrypt and three directory-engine payload cycles,
all recorded command exits zero, matching append/final hashes, and no remaining
mount. The parallel physical records and
`logs/ufs2-all12-678-summary.json` cover twelve source-kind/role/backend combinations.
The six UFS2 entries in
`validation/67894f6-final-reboot-and-audit/logs/final-reboot-678-reconciled.json`
retain passing ordinary-reboot reopen/append/verify/close results. These are prior
executed receipts, not fresh tests in this assessment.

Their product source is `67894f68525c55d5cbb48c743e1a98a308bd970f`. The native RPM
provenance/extraction records identify RPM SHA-256
`4e9ab64ae6219ad05bb398de5a1e96f333b3f32bb9c67b5b6f595ec29e4e1742` and an extracted,
prepared-host private prefix. SSH freshly confirms that prefix's CLI hash
`4be8699d321f4e4babbe40d290d5395700aaffd19fd09733de8dfa17e16c95a5`, helper hash
`e96950f0a61f78614618e63f31df89e11f344b1528c4b127597bd094a82d4ff0`, and manifest hash
`1e8bfc7bbfb548b5b9399f3bbb1bb527bb80c38a6034ebf04d7cdb330d5e8030`.
The namespace probe remains exact `0071bd8`, SHA-256
`9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6`.

Reviewed current source at `c3c8e926be1e3916569a7b6a246077234225c8d1` against the
handoff baseline `25d480a92052551cc7b61a7ca9bef9417a4af684` and deployed product.
`linux_workflow.rs` formats UFS2 through `makefs-freebsd` with little-endian
32768-byte blocks/4096-byte fragments, initializes through trusted `fuse-ufs`,
and refuses a writable kernel-UFS2 fallback. Changes since the deployed workflow
are the separate NTFS initialization correction; no UFS2 unlink remedy appears.
Relevant dirty work concerns BSD prerequisites/docs, not this Linux route.

The actual host driver remains SHA-256
`237e0467fa4da053c721dd171b71243aee4c7e056a9b66054d6e4ed938c70f30`.
The retained upstream archive is pin
`ee5c4a447da98220a11edb69a225d51379afc4fb`, archive SHA-256
`b8b75a51a12f05090388f5aeff1f11b53f0482ab8299edfee7ccac40d4923243`.
I inspected its unlink/final-link release path and all three Linux host patches
(NOREPLACE, barrier, readdir); none changes `balloc.rs` or `ialloc.rs`.
`blk_free` contains the suspect mixed-unit boundary expression, and rename's
link-count increment can avoid final release. This explains why rename success
cannot clear deletion, but no actual allocation address or failing assertion was
captured. `c566e3b` only documents source diagnosis; `2c90878` adds Gentoo
comparison evidence. Neither implements a fix. The foreground plan remains a
proposal, with no completed debug run found in the retained evidence inspected.

## Active/stopped state and limits

Fresh SSH finds no relevant Lurker/backend/compiler process, Lurker mapper,
loop attachment or vault/FUSE mount. The persistent ext4 fixture store and its
round bind remain mounted; they are retained infrastructure. Failed-image
custody metadata still shows a 512 MiB mode-0600 image, mode-0600 factor-candidate
file and mode-0700 session copy. Their contents were not opened. No engineering
job is active; all four UFS2 namespace scopes remain quarantined.

No tests, builds, reproductions, host changes, mounts, repairs or signals were
performed. The old missing daemon exit evidence cannot be reconstructed from
its surviving worker or gocryptfs wait result. This was a bounded retained-source
and evidence review, without a new upstream search or cross-host artifact audit.
Arch/Gentoo successes remain specific to their layouts; openSUSE has no established
new reproduction. None clears Fedora or changes its finalized support score.
Detailed hashes/source comparison and required structured assessment are in
`target/goal-validation/pair-progress-20261128/fedora/ufs2/local-evidence.json`
and `assessment.json` in that same directory.
