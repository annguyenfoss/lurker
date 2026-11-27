- DragonFly BSD
  - UFS1
    - Completion: **3/5**
    - Completion judgement: Native UFS1 LUKS1/VeraCrypt container and device work is complete in its agreed scope. Substantial retained directory-engine port, privilege/lifecycle integration and real product qualification remain; this is more than a small verification batch or report consolidation.
    - Filesystem support: **5/5**, fixed finalized capability score.
    - Remaining works:
      - `DFLY-GOCRYPTFS-PORT`: Review, format and build the retained 27-file gocryptfs/Go-FUSE userspace draft against the frozen native ABI; resolve actual compile/marshalling failures before transport admission.
      - `DFLY-DIRECTORY-BROKER`: Implement the trusted native mount broker, caller/held-directory checks, FUSE-FD ownership, INIT/FSID readiness, native process identity and managed normal/busy/signal/failed-close retention.
      - `DFLY-CRYFS-CALLER`: Complete the retained CryFS caller-safe privilege/confinement design and proof. The proposed locked-key bootstrap/arena and permanent credential drop are source-only; root-only controls do not qualify the product.
      - `DFLY-CRYPTOMATOR-PROVIDER`: Resolve the retained DragonFly native FUSE/JVM provider and JDK prerequisite gap before Cryptomator can be admitted; no native provider or product pass is established.
      - `DFLY-UFS1-DIRECTORY-QUALIFICATION`: After safe engine admission, qualify UFS1 as directory backing storage with caller/foreign-user controls, payload and namespace operations, normal close/reopen/append, lifecycle failures and persistence, then private packaging and CLI/desktop-helper paths.
    - Complexity:
      - `DFLY-GOCRYPTFS-PORT` — **High**: Native dirent/stat/wire layouts differ from FreeBSD. The draft has never been compiled and contains explicit transport refusal stubs; passing the C probe alone removes no Go or live-I/O gate.
      - `DFLY-DIRECTORY-BROKER` — **High**: Native mounting requires privileged mediation while encryption and caller data access remain confined. Readiness, directory-swap races, exact process/FSID identities and safe resource retention cross core, helper and engine boundaries.
      - `DFLY-CRYFS-CALLER` — **High**: Actual UID 1300 startup fails mlock with EPERM. A prelocked arena and permanent caller drop need secure allocation lifetime/wipe/exhaustion and foreground/no-fork proof, plus ordinary mount and close integration.
      - `DFLY-CRYPTOMATOR-PROVIDER` — **High**: A DragonFly FUSE2/JVM provider is absent from the qualified product route; another OS provider is not ABI-compatible evidence. Provider/runtime integration precedes lifecycle validation.
      - `DFLY-UFS1-DIRECTORY-QUALIFICATION` — **Medium**: The native UFS1 backing facility already works. Once engine/broker work lands, the remaining effort is a bounded real-product matrix and packaging/frontend integration, with failures assessed against pinned upstream controls.

Evidence independently reviewed

Local raw evidence below is relative to
`target/goal-validation/native-fresh-20261127/hosts/dragonflybsd/`.
The matching remote evidence root is
`/home/adjutant/.cache/lurker/native-fresh-20261127-dragonflybsd/evidence`.

- `cases/final-8ca1a4e/cell-{luks1,veracrypt}-ufs1-receipt.json` and the equivalent `device/final-8ca1a4e/` receipts record four passing primary UFS1 cells. Their native mount is `ufs`, writable, with checked UFS1 superblock identity. Caller writers/readers run as real/effective UID/GID 1300; unrelated UID 65534 is denied list/read/write/create after proving ancestor traversal. Normal close/reopen/append verifies five payload hashes. Fresh remote reads and SHA-256 comparison matched all four local receipts; exact hashes are in the private observation.
- These are the installed candidate at `8ca1a4e26d5f3701c379bb256382a72b388e2078`, package `74d9cf04e30897a263406d3bcec465694f878b3ac84fc6dcaa89f196e69890db`. `validation/final-package-install.json` verifies 847 files. Fresh installed CLI/helper/desktop hashes match respectively `9d6fb4e4a24ab192ec7dfcb8a3720035969517276c312354f4b0f622d6e3e93b`, `b8900e3e975f06eb30aa6bd49029174ba77d3fe514db83cc5f1ecf03c5d89b8e`, and `ec4e0f1a566f2120db137e0227f22432c7b7cff3f821f0434ef5ee9416b9171d`.
- `validation/ordinary-reboot-result.json` contains passing UFS1 LUKS1/container and VeraCrypt/block cases after ordinary reboot, Auto reopen, caller verification, append and another normal reopen. Boots change 1795733143→1795744636. The source harness `build/run-final-case.py` checks real mounts, UFS1 magic, UID transitions and normal close; it does not claim exhaustive namespace/feature certification. UFS1 conformance results and `validation/final-desktop-callback-luks1.log` were read; the latter actually executes one callback test with zero ignored.
- Current source baseline `25d480a92052551cc7b61a7ca9bef9417a4af684` retains native UFS1 formatting in `crates/lurker-core/src/bsd/dragonfly.rs`, `dragonfly/filesystems.rs` and `dragonfly/veracrypt.rs`, introduced by `f288f6e` and subsequent native device integration. The DragonFly-specific disk adapter files are unchanged from the qualified 8ca candidate. Later shared `bsd.rs` changes concern other BSD/directory routes. `folder.rs::supported` and `model.rs::supports_platform` still exclude all three directory engines on DragonFly. The builders contain no admitted DragonFly directory packaging path. Unrelated dirty work was preserved.
- `build/gocryptfs-native-build.log` actually fails pristine pinned gocryptfs 2.7.0 / Go-FUSE compilation: missing dirent/protocol definitions, stat time fields, fallocate and renameat providers. The retained draft patches under `build/gocryptfs-abi-002/` contain 22 Go-FUSE plus 5 gocryptfs files. Inspection finds explicit mount/unmount refusal stubs and unsupported optional operations. They are application/userspace work, not an admitted engine.
- `build/gocryptfs-abi-002/evidence/inputs.json`, `native-abi.json`, original-file manifests and raw terminal stdout establish only a fresh durable C ABI freeze with Go 1.26.11/native public headers and stock `e17b9176` FUSE wire source. INIT output is 64 bytes. Fresh remote hashes match local inputs `bf0955e3c7e7bee7619a6596621c7d71ca3d84e7ac42e6d8fa71506689a808e7` and ABI `dc4f3444f85a38ae75077d2bb88ec954f62901f89ad28f365ec2f7c12c551f7d`. `d1789f5`/`fd7c756` commit the freeze/provenance foundation; no Go engine build or live transport pass follows it.
- `build/cryfs-native-controls/cryfs-native-control-_th9ls3v/receipt.json` records actual UID 1300 `mlock` errno 1 before mounting. `cryfs-native-control-50_22tmt/receipt.json` records the separate protected root-only HAMMER2 control with three successful native closes and engine exits 0. Both were read afresh remotely. `inventory/directory-engine-source-assessment/` retains the reviewed source and proposed broker/locked-arena design; the latter has no implementation proof. Cryptomator's native provider/runtime remains unqualified; current product gates and `scripts/build-cryptomator.py` still exclude DragonFly.

Completed scope and current state

The installed native disk matrices, caller access/denial, conformance,
helper/frontend and representative reboot work stay closed. Missing supplemental
mounted deletion receipts do not create a new native namespace task. Directory
qualification above concerns the retained unimplemented engines only.

Own locked, bounded SSH observations ran at 2026-11-27T19:00:56Z,
19:01:36Z and 19:03:01Z, using the inventory host and explicit `/bin/sh`.
Actual kernel is DragonFly 6.5-DEVELOPMENT `e17b9176-DEVELOPMENT`, boot 1795770750
(the later recovered boot, not the historical qualification boot). No relevant
build/test/engine job was present; `dmsetup ls` is empty, vn0–vn3 are idle and
`/var/run/lurker-bsd` is empty. Only base mounts and the retained HAMMER2 work disk
at `/var/lurker-native-fresh-20261127/lkl-work` remain. Its gocryptfs ABI workspace
holds pristine sources and the C probe. The old `/tmp` evidence alias is absent;
persistent evidence is present. No host mutation or engineering test was made.

Limits

The old ABI001 receipt loss/cold recovery is historical; durable ABI002 is
separate proof, not reconstruction of the missing first receipt or completion
of the Go port. No cause for the historical HAMMER2 panic is inferred here.
This bounded review did not requalify every cipher/credential combination,
exhaustive ACL/CoW/journal behavior or power loss. It located native payload and
conformance evidence without inventing extra tasks from absent supplemental
receipts. Cryptomator's absent qualified provider is a retained integration gap,
not proof of permanent impossibility. The experimental LKL timer-hook route is
CUT under `native/dragonfly-filesystems/lkl/SCOPE_CUT.md`; archived artifacts and
the mounted work disk are neither active jobs nor an actionable continuation.

Private assessment and fresh SSH output:
`target/goal-validation/pair-progress-20261128/dragonflybsd/ufs1/`.
