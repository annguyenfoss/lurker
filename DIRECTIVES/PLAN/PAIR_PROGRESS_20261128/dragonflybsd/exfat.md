# DragonFly BSD → exFAT independent assessment

- DragonFly BSD
  - exFAT
    - **Completion: 3/5**
    - **Completion judgement:** Native LUKS1/VeraCrypt disk work is complete. The retained directory route still needs a reviewed and compiled userspace port, a safe caller mount broker and close lifecycle, and actual exFAT backing/product qualification. This is substantial integration, beyond a small technical check or report consolidation.
    - **Filesystem support: 5/5 — finalized, unchanged.** The qualified native disk routes provide Create + Read/Write for file containers and checked data partitions. exFAT uses the host's formatter/FUSE driver and synthetic private caller ownership; these disk results do not qualify directory engines.
    - **Status:** Usable native encrypted exFAT disk routes; directory integration remains unadmitted.
    - **Remaining works:**
      - **GOC-PORT:** Review and finish the retained 27-file gocryptfs/Go-FUSE userspace draft; complete its bounded native formatting/build and pure ABI checks.
      - **DIR-BROKER-CLOSE:** Implement and qualify the trusted native FUSE broker, caller/held-source/target identities, protocol readiness, and managed normal/busy/signal/failed-close retention with an unprivileged engine.
      - **DIR-EXFAT-QUALIFY:** Qualify the safe directory route over existing exFAT backing storage, including caller/foreign-user I/O, payload/reopen/append, publication/durability and package/desktop/helper behavior.
    - **Complexity:**
      - **GOC-PORT — Substantial:** Measured C layouts do not establish Go file selection, unsafe marshalling, directory-entry bounds, syscall adapters or optional-operation semantics. The draft remains uncompiled.
      - **DIR-BROKER-CLOSE — Complex:** Adopted-FD upstream `WaitMount` skips readiness probing; its signal handler exits after `Unmount` refuses that FD form. Privilege separation and failure retention require a real lifecycle implementation.
      - **DIR-EXFAT-QUALIFY — Substantial:** Mounted directory-engine acceptance and delivered frontend/package behavior require their own evidence after integration; disk and ABI controls cannot supply it.
    - **In progress:** None observed. These are retained, inactive engineering tasks.

Assessment date: 2026-11-28 locally; fresh root observation:
`2026-11-27T19:02:03.546130+00:00`. Repository observation HEAD:
`fb4aa480c5e7599c4df76f4c3478c4d41ea703d9`; pre-report product baseline:
`25d480a92052551cc7b61a7ca9bef9417a4af684`.

## Independently checked evidence

The fresh SSH inspection used `adjutant@dragonflybsd-core-01`, then the existing
authorized root SSH route under the shared host lock. Full read-only output is
in `target/goal-validation/pair-progress-20261128/dragonflybsd/exfat/`:
`ssh-observation.json`, `ssh-root-observation.json`, `ssh-raw-logs.json` and
`receipt-review.json`. `assessment.json` records exact evidence hashes and sources.

- All four primary exFAT receipts were read directly on the host, including actual operations, native writable mount/superblock identities, UID/EUID/GID 1300 writers and readers, unrelated-user denial, and matching append/final payload hashes. All recorded CLI operations exited zero. Fixture suffixes are `luks1-exfat-c87a4z3n` and `veracrypt-exfat-tlhooiza` for containers, `luks1-exfat-i9mzkm0x` and `veracrypt-exfat-mmbwb32t` for checked `/dev/vbd0s1` data partitions. Each receipt is under `/home/adjutant/.cache/lurker/native-fresh-20261127-dragonflybsd/FIXTURE/receipt.json`. Exact create and ordinary-close logs were also read, rather than relying only on matrix summaries.
- These results retain source `8ca1a4e26d5f3701c379bb256382a72b388e2078`, package SHA-256 `74d9cf04e30897a263406d3bcec465694f878b3ac84fc6dcaa89f196e69890db`, and CLI SHA-256 `9d6fb4e4a24ab192ec7dfcb8a3720035969517276c312354f4b0f622d6e3e93b`. The installed CLI and helper still match their recorded hashes. Native DragonFly disk adapter, private tcplay and its builder are unchanged between that frozen source and current HEAD; current HEAD is not relabeled as newly tested.
- `evidence/validation/ordinary-reboot-result.json` was freshly read. Its exFAT LUKS1 container reopened through Auto after the boot change, verified the payload as caller 1300, appended and created synced data, normally closed/reopened and verified again. All four CLI operations exited zero; both native mounts were writable. This is representative ordinary-reboot coverage, not abrupt-loss or a complete cipher/credential Cartesian matrix.
- Recorded host prerequisites include `exfat-utils` and `fusefs-exfat` `1.4.0_1`, and the corrected host `fusefs-libs` `2.9.9_3`. Current `crates/lurker-core/src/bsd/dragonfly/filesystems.rs` formats through `/usr/local/sbin/mkfs.exfat`; `filesystems/fuse.rs` uses the administrator-controlled host driver with private caller ownership, verified native FUSE identity and checked normal cleanup.
- The actual pristine gocryptfs compiler log, `evidence/build/gocryptfs-native-build.log`, fails on absent DragonFly protocol/dirent definitions, stat time fields, fallocate and rename adapters. The later `build/gocryptfs-abi-002/evidence/inputs.json` records successful C compilation/execution only: native `fuse_init_out` is 64 bytes and native dirent layout is measured. Its source/headers are pinned, including stock FUSE source `e17b9176356e3afb3427d71c21108a8a849cd4d5`; no kernel change is involved.
- The two `build/gocryptfs-abi-002/*-adapter-UNVALIDATED.patch` files contain 22 Go-FUSE plus five gocryptfs draft changes. Direct source inspection confirms that DragonFly mount/unmount stubs return an unqualified-transport error. The retained upstream `server.go` and `mount.go` substantiate the adopted-FD readiness and signal-close gaps. Commits `d1789f5` and `fd7c756` freeze ABI inputs and make their retention durable; they do not supply a compiled engine or admitted broker.

## Completed scope and alternative engines

The existing native disk matrices, representative conformance, frontend/helper
and ordinary-reboot scope stay closed. The primary exFAT receipts above were
independently checked; the broader frontend/conformance evidence remains
representative host coverage, not a newly expanded exFAT claim.

CryFS has a native build and a successful root-only HAMMER2 diagnostic, not a
caller product route or exFAT backing pass. The retained caller receipt
`build/cryfs-native-controls/cryfs-native-control-_th9ls3v/receipt.json` records
`mlock` EPERM; `mlock-control-uid1300.json` independently records errno 1 with
unlimited lock limits. The successful `cryfs-native-control-50_22tmt` receipt
explicitly bounds itself to root-only diagnosis. A privileged locked-arena
bootstrap remains an unimplemented alternative proposal; no new allocator task
is inferred here. Cryptomator likewise lacks a qualified DragonFly FUSE/JVM
provider and verified JDK prerequisite. Current `folder.rs`/`model.rs` exclude
these DragonFly directory backends, and `build-cryptomator.py` supports only
Linux/Darwin. These alternatives do not discharge the retained directory work
or create an obligation to implement every alternative.

## Actual state and limits

The host runs stock `6.5-DEVELOPMENT`, `e17b9176-DEVELOPMENT`, with current boot
seconds `1795770750`. No relevant userspace backend/build/test process was found;
the `LKLWORK` matches are ordinary HAMMER2 kernel workers for the retained work
disk. `/dev/mapper` contains only `control`, all four vnode units are unused,
`/var/run/lurker-bsd` is empty, and no encrypted product mount is present. The
retained work filesystem remains mounted; it is storage, not an active LKL job.

Experimental DragonFly LKL kernel/ABI work remains **CUT** under
`KERNEL_SCOPE_RECONCILIATION_20261128.md`; preserved sources/artifacts are excluded
from remaining work. No tests, builds, capability probes, mounts, host changes
or cleanup were performed. The previous incomplete direct namespace-receipt
search remains an evidence-review limit and does not reopen completed disk work
or change finalized support.
