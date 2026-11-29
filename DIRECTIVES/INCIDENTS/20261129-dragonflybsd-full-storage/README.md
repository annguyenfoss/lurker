# DragonFly BSD system-wide filesystem stall during bounded storage exhaustion

Current scope: the user excludes this OS full-disk stall and kernel repair from
Lurker's work. Keep this report as incident evidence, not a backend-unavailability
label or a gate on ordinary gocryptfs product qualification. The previous blanket
blocked conclusion is withdrawn. The incident-specific admission guard was
reversed and native-validated in `45d99d8`; installed restoration is recorded in
`d9538a3`. Final CLI/helper qualification is recorded at the beginning of
`DIRECTIVES/PLAN/HOST_FINISH_20261128/DRAGONFLY_REMAINING_20261129.md`.
No kernel fix or exhaustion pass is claimed.

Historical investigation and containment evidence follows. The failure is
reproduced; the temporary product containment was verified before scope correction.
A kernel panic or complete VM crash was not observed: console switching, ICMP and
SSH authentication remained responsive while filesystem operations and new
command sessions stalled.
The user subsequently resumed the original Lurker work and authorized recovery
and continued testing after future failures. The current reassessment is in
`DIRECTIVES/PLAN/HOST_FINISH_20261128/DRAGONFLY_REMAINING_20261129.md`.

## Reproducible inputs and workload

- VM: `dragonflybsd-core-01`, UUID `794e1789-501c-491b-95b6-608488ea88eb`;
  DragonFly x86_64, 2 vCPUs, 4 GiB RAM. Original failure's guest boot:
  `1795847076.868399450`.
- Verified kernel cohort: 6.5-DEVELOPMENT, upstream source
  `e17b9176356e3afb3427d71c21108a8a849cd4d5`; kernel SHA-256
  `dbc7827922fed75bf63ef0678fd5884f007c178ecc610d5a1ffe467d92ba3d62`.
- Frozen installed private candidate:
  `2e7b2a49551a5a028383ebbbf2501365880508e8`; Go engine SHA-256
  `9863975e9e692c995a8eaedae7160762f66c53d110ffa680325391b373ff0c89`.
- Run: `20261128T230037Z-7fbb9856`; controller PID45529, runner PID45520,
  supervisor PID45640, engine PID45643. These are historical identifiers and must
  be reconciled against current process identity before any signal.
- Storage: a disposable 384 MiB LUKS1 file image on the VM's HAMMER2 filesystem,
  containing UFS1, containing the gocryptfs ciphertext directory. The separate
  plaintext FUSE mount is the application's write target. UFS1 is not another
  encryption engine. Outer encryption was reused fixture machinery, not a
  requirement for this particular space-exhaustion check.
- Create, mount, baseline file/rename/directory-sync/SQLite WAL checks passed.
  The actual mounted capacity check passed: backing 394274816 bytes, plaintext
  mount 394272768 bytes; the difference is the required page rounding.
- The next phase fills an owned file until ENOSPC, verifies committed data,
  exercises SQLite capacity handling, deletes the filler and checks resumed
  writes. Its original result remains unfinished. No ENOSPC, SQLITE_FULL,
  resumed-write, persistence or normal-close pass is established for this case.

## Confirmed observations

The first recorded waits included `bflst2` and `wswbuf2`. Later, the controller
was waiting in `vinvalbu`; runner, syslog and a DHCP script waited in `flstik`.
The generic runner's 1200-second timeout sent TERM and KILL to its test process
group, then waited without a bound. The blocked controller did not exit. A later
identity-checked SIGINT targeted only the orchestration runner; it released its
active-job lock but also stalled. These signals are not normal storage close.

An in-guest orderly reboot request and one graceful libvirt ACPI shutdown request
did not complete. The guest continued producing clock-service messages and
`vfsync skipped ... dirty bufs in pass2` warnings. The ordinary console can switch
to a getty login prompt. Direct-IP ping and SSH authentication succeed, but remote
command execution and the SFTP subsystem do not complete. The VM's reserved
address is `10.11.1.13`, MAC `52:54:00:11:01:0d`; its active DHCP lease is absent,
so the later failure to resolve its hostname is separate from SSH authentication.

Hypervisor observations found QEMU running, no reported block errors, no active
block jobs, ample host disk space and available RAM, and no new block operations
between samples. High host vCPU execution time alone is not proof of a guest
busy-loop: a DDB snapshot identified CPU0's current thread as `idle_0`.
Local permissions prevented reading the root-owned QEMU log and full system
journal; absence of accessible entries is not evidence those logs contain none.

Live built-in DDB inspection established these kernel stacks:

- Controller45529: `sys_unlink -> fuse_vop_nremove -> vinvalbuf ->
  vinvalbuf_bp -> lockmgr_exclusive -> tsleep`.
- Syslog525: `sys_writev -> ... -> hammer2_vop_write -> hammer2_write_file ->
  bd_wait -> tsleep`.
- Heavy buffer daemon: `buf_daemon_hw -> buf_daemon1 -> cluster_awrite ->
  cluster_wbuild -> getpbuf_kva -> tsleep`, waiting on `wswbuf2` at
  `0xfffff8008d72ac24`.
- Current test's FUSE helper: `fuse_io_thread -> fuse_ipc_tx -> tsleep`.

Read-only QEMU virtual-memory inspection tied the daemon's wait channel to
`mnt_pbuf_count` in mount `0xfffff8008d72ac00`. Its recorded target and source
are exactly the current test's plaintext mount and session45636, respectively.
This identifies the exhausted per-mount allowance, rather than assuming global
pbuf exhaustion or attributing it to an older retained mount. The corresponding
FUSE mount data points to helper thread `0xfffff801285fdb00`; its saved stack
is `0xfffff80128d3f898`. The thread-layout decoding was cross-checked against
the separately observed buffer-daemon stack and wait channel.

At this stopped snapshot, the mount has queued BIOs, an empty request queue and
one request in its reply queue. That request was sent but not completed: opcode
16 (WRITE), node10, offset393236480, 8192 data bytes, total request8272 bytes,
unique15031149. This individual request is below the engine's 128 KiB maximum;
an oversized request is not demonstrated. A queued cluster's component buffer
has previous `b_error=22` (the FUSE kernel path maps write failures to EINVAL),
with dirty and clusterable flags, offset407769088 and length4096. The original
userspace error is not recoverable from that mapped error alone.

Global counters in the same snapshot: `dirtykvaspace=432603136`,
`runningbufspace=618496`, `hidirtybufspace=103030784`, `dirtybufcount=6601`,
`dirtybufspacehw=27099136`. Dirty KVA reservation accounting is not the same as
buffer payload bytes; these numbers alone do not prove an accounting leak.

The pinned source supplies a concrete candidate retry mechanism:
`fuse_io_execute()` marks a failed write `B_ERROR | B_INVAL`, but
`cluster_callback()` propagates only `B_ERROR` to its component buffers.
`bpdone()` explicitly re-dirties failed writes without `B_INVAL`. This can
retain failed clustered writes, while `fuse_vop_nremove()` waits for dirty
buffers before sending UNLINK. Live buffers and stacks match this mechanism;
matched reproduction and observation of the original write error are still
needed before declaring it the complete cause.

The published November18 FUSE lost-wakeup fix, upstream commit
`053116cafd76a7ce620ebdfedcf6869e986e327d`, is already in the pinned kernel
source. Inspection of the loaded helper also shows its lock-first queue check.
It is not an unapplied repair for this incident. DragonFly's documented
`noclusterw` mount option is a candidate configuration control, not an accepted
fix: testing must also reject lost data or falsely successful writes/fsyncs.

## Matched controls after cold recovery

All controls used the same verified kernel and frozen Go engine. Each used a
new owned 384 MiB native UFS image, without LUKS/device-mapper encryption. Results
and logs were kept outside the bounded backing. No test-process timeout signal
was sent to the Go capacity workload. These changes remove the extra encryption,
old active workers and forced timeout cleanup as necessary conditions for the
reproduced failure.

| Control | Observed result |
| --- | --- |
| Native UFS, ordinary file I/O | Three ENOSPC returns (`errno28`), open-filler deletion, resumed synced writes and normal unmount/detach passed. Fill took 4.53 seconds. |
| Go with documented `MNT_NOCLUSTERW` | Baseline file/rename/directory-sync/SQLite WAL passed. Filling beyond capacity returned no ENOSPC. Inner and outer normal close completed; the capacity workload failed. |
| Same no-clustering candidate, explicit persistence check | Every write and fsync succeeded for 413069312 bytes, and stat reported that length. Normal close/reopen returned only 361472000 bytes, with a different hash. **51597312 acknowledged bytes were missing.** Normal reclose completed. This candidate is rejected. |
| Frozen installed Go with original clustering | Baseline passed; capacity handling stalled. Controller2907 reached `vinvalbu`, syslog and an unrelated owned HAMMER2 file creation reached `flstik`. Only this Go engine was active. |

The final control's engine2932 had real/effective/saved uid1300 and birth identity
`1795923492:183687`, independently reconciled before tracing. Stock `ktrace -t c`
recorded **42168 `extpwrite` failures with ENOSPC** in the engine. Decoding
completed successfully (2022762 decoded lines). Tracing was cleared after
rechecking the process identity; no engine signal was used. The 172578232-byte
trace is retained with SHA-256
`26e4152f1b4a9f2c9eb0b4390e501905894c74356eb087b550c249771133a1b1`.
New live counters included `dirtykvaspace=451870720`, `dirtybufcount=6895`,
`dirtybufspacehw=28303360`, with the same `hidirtybufspace=103030784`.

An additional short I/O-payload trace could not start: the tracing command itself
blocked in `flstik` before creating its output file. No FUSE wire-reply capture is
claimed. The saved reproduction includes this blocked diagnostic process.

An unchanged upstream libfuse3.18.3 `example/passthrough.c` control was also built
against the installed native libfuse3 package. Its stock mount/INIT timed out
before a mounted filesystem appeared. The worker subsequently exited; the
separate UFS backing was normally closed after verifying worker absence, mount
identity and vnode backing identity. **It supplies no capacity-test result and
does not establish an engine-independent live reproduction.** No reference
transport workaround or kernel modification was added.

The matched results and the pinned source identify a kernel write-error problem,
with two distinct consequences: retaining failed clustered writes can poison
global buffer progress, while disabling clustering exposes falsely acknowledged
writes and failed persistence. `fuse_io_execute()` also replaces the original
write errno with EINVAL, and `fuse_vop_write()` ignores `bwrite()`'s return value
in its synchronous branch. A mount flag that merely restores responsiveness
does not make this route safe. No established upstream repair was found in the
reviewed current FUSE source/history; a new local kernel patch is outside the
user's first-release technique boundary.

### Bounded upstream follow-up, 2026-11-29 05:47 UTC

Current upstream master `175de3bdf7d1405aa062a5e916fc65b954e8bcf0` was compared
with the verified `e17b9176356e3afb3427d71c21108a8a849cd4d5` source. Four complete
files are byte-identical: `sys/vfs/fuse/fuse_vnops.c`, `fuse_io.c`,
`sys/kern/vfs_cluster.c` and `vfs_bio.c`. A stock update to that tree is not an
established repair of the identified paths. The reviewed FUSE history still ends
with the already-present lost-wakeup fix.

The 6.4 release branch at `fa3b19cbc1d785319e3359e67e3f806e59af267e` was also
checked. Its `fuse_vop_write()` unconditionally returns EOPNOTSUPP before its
write dispatch, so that downgrade does not provide the required read/write
route. Published issue3464 is an ext2fs-specific write-error series, not a FUSE
repair. No patch transplantation, local kernel change or alternate kernel test
was attempted. These observations bound the reviewed candidates; they do not
prove that no future established repair can exist.

Source/API responses, hashes and assessment are collected under canonical
evidence `validation/upstream-release-review-20261129T0546Z/`.
Primary sources:
https://github.com/DragonFlyBSD/DragonFlyBSD/tree/175de3bdf7d1405aa062a5e916fc65b954e8bcf0/sys/vfs/fuse
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/fa3b19cbc1d785319e3359e67e3f806e59af267e/sys/vfs/fuse/fuse_vnops.c
https://bugs.dragonflybsd.org/issues/3464

The product containment disables new DragonFly gocryptfs create/mount
requests and removes its desktop create choice, preserving normal identity-checked
close of existing sessions. This is prevention of a known unsafe route, **not a
repair of DragonFly's FUSE implementation**.

Native containment verification on boot `1795924020.908789120` passed:

- `cargo check --workspace --locked --offline`.
- `cargo test --workspace --locked --offline`: 143 passed, 5 ignored.
- `cargo build --workspace --locked --offline`, including both frontends/helper.
- Six CLI/helper refusals: explicit and Auto mount plus create. Requests carried
  no password and returned the incident reason without changing the active
  mount set, vault configuration or synced payload.
- Two existing healthy legacy sessions, opened with the frozen installed CLI,
  closed normally using the guarded CLI (explicit backend) and helper (Auto),
  respectively. Data survived the intervening reopen. Actual engine absence,
  session retirement and mount absence were checked after each close.

The guard was first tested in an administrator-owned private prefix, then
installed through the existing stage/native-package workflow as private incident
package `lurker-0.1.1`, source
`f7d5f9a00426212d0cb6c8cde5f9e59641316a55`. All 913 installed manifest entries
and native `pkg check -s lurker` passed. The unchanged upstream engines/native
wrapper were reused only after the stager verified their hashes, reviewed input
identities and notices; the rejected no-clustering binary was not packaged.
Both diagnostic prefixes created for the no-clustering and libfuse-reference
controls were made non-executable. A native rollback package for the preceding
`0.1.0` installation was exported before replacement.

Package SHA-256:
`f2d244ffd720aceddbf1f66a91212aa8530704251e2f6badbf1f6f736064e69a`.
Staged archive SHA-256:
`389f5d2006e4b7f3a54fc3b700c7922ee1a7daee157ee7db2bce6393b6b47eef`.

An in-guest `/sbin/shutdown -r now` completed an ordinary reboot to
`1795925293.887641480`. After reboot, all 913 manifest entries and native package
checks passed again, six installed CLI/helper refusal controls passed, and the
65536-byte synced HAMMER2 marker retained SHA-256
`c3ec00519ba83dec32ee97d8feaf37a7a94d5ee34c25cac7629754448a390b39`.
New file creation, write, fsync, directory fsync and readback also passed.
A separate graceful libvirt ACPI shutdown reached `shut off` before an ordinary
restart to boot `1795925459.888660800`. After that start, the unchanged kernel
hash, package checks, marker persistence, guard rejection and a new synced
HAMMER2 write/readback passed. Current native observations show no FUSE mounts,
no device-mapper devices, no matching Go/CryFS/fuse-ext2/reference workers, and
no folder/BSD session records. A fresh 04:23 UTC inventory additionally found
fourteen empty historical folder-session directories; these are retained names,
not journal files or live sessions. The resumed product campaign subsequently
removed only those verified empty directories with nonrecursive `rmdir`, preserving
the failed VM saves/archives. The reported vn0 through vn3 units are unused.
Buffer counters returned to `dirtykvaspace=393216`, `dirtybufcount=6`, below
`hidirtybufspace=103030784`. Old failed runtime states remain preserved in their
saved VMs/archives; a reboot is not retroactive normal-close proof.
These establish healthy recovery and containment persistence; they do
not establish an encrypted-backend ENOSPC/persistence pass or a kernel repair.

The first workspace test run failed its SIGINT-cleanup fixture because the
background launch shell inherited ignored SIGINT/SIGQUIT. The test driver
recorded both dispositions as ignored, restored their defaults before launching
Cargo, and the unchanged complete test suite then passed. The first failed run
is retained; no product signal-handling code was changed to address that harness
condition.

The pinned source identifies `flstik` as the buffer-pressure wait in `bd_wait`.
The FUSE unlink path calls `vinvalbuf(..., V_SAVE, ...)` before removing the file.
The initial stacks alone did not identify the owner or original failed write;
the later mount metadata and matched controls above supply the additional
evidence. The original run's first write error was not directly captured, and
the failed libfuse reference startup does not prove the same live result with
every FUSE engine. Do not extend these findings into untested support claims.

Source references:
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/kern/vfs_bio.c
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/kern/vfs_subr.c
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/vfs/fuse/fuse_vnops.c
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/kern/vfs_cluster.c
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sbin/mount/mount.8

## Evidence and recovery state

Canonical ignored evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/dragonflybsd/`.

- Original case: `validation/installed-go-full-storage-20261129/20261128T230037Z-7fbb9856/`.
- Hypervisor, network and ordinary diagnostic records:
  `validation/hypervisor-diagnosis-20261129/20261129T023722Z/`.
- Console screenshots and DDB command log:
  `/srv/build/lurker-host-finish-20261128/dragonflybsd/vm-diagnosis/`.
- Verified private pre-recovery source/journal/credential archive:
  `/srv/build/lurker-host-finish-20261128/dragonflybsd/private-retained/20261128T233735Z-pre-recovery-002.tar.gz`,
  SHA-256 `7e060ed98faa6e7e489647ba7afeb93e0d9cce07c72817d6271ae87577238df2`.
  It is not a disk or RAM snapshot or a clean-close receipt.

Before the preservation below, no forced reset, panic or memory dump had been
performed. The first DDB visit
ended with normal `c`/CPU restart before the user stopped debugging. The user
subsequently authorized deeper diagnosis, documentation and a fix; that work is
now active. Old failed records must remain failed even if later recovery works.

Subsequent preservation uses stock libvirt full disk backup and `virsh save`,
with the guest still stopped inside DDB. All four disk backups completed
(75 GiB virtual total, zero remaining); the serialized VM state was saved and
the domain stopped successfully. Recovery cold-boots the same domain using
new writable overlays over the completed backups and a separate firmware file.
The original disks, firmware path and serialized failed VM state are retained.
This recovery boot is not proof that the storage bug is fixed.

The recovery guest accepts SSH commands and sudo. New boot identity:
`1795922737.907219350`; the kernel hash remains the recorded `dbc782...` value.
No old gocryptfs/CryFS/fuse-ext2 test workers or test mounts appeared in its
initial inventory. `/tmp` is tmpfs and was cleared by this cold boot; the original
live temporary state remains available in the saved VM and disk backups.

Preservation and recovery records:
`/srv/build/lurker-host-finish-20261128/dragonflybsd/vm-diagnosis/recovery-20261129T0330Z/`.
This directory is private and contains full guest memory and disks; treat it as
sensitive. `manifest.json` records all original and backup disk paths;
`domain-inactive.xml` and `domain-recovery.xml` record the configuration change.
Serialized VM state: 3718026296 bytes, SHA-256
`c9b3a8d014c8c926ea840ffd60239954ff46c5cf4330ea47dd6490253f4da12d`.
Disk hash/check validation is deferred until ordinary shutdown: libvirt changes
the backup bases' ownership while the recovery VM uses them. The completed
libvirt backup receipt is preserved; no disk hash pass is claimed yet.

The plain-UFS reproduction was subsequently preserved with a second `virsh save`:
`baseline-preserved-20261129T0345Z/baseline-failed-state.save`, 3990925378 bytes,
SHA-256 `4829c2d26922c695c6f807e5be9fb69d6d2f6269c182144cb90a48270ffc4bd7`.
Its current disk overlays were retained, and another empty overlay generation is
used for guard verification. The original incident and reproduction can each be
restored with their respective saved memory/configuration and matching disk
generation. They are not clean-close receipts.

After shutdown, libvirt restored ownership of the first writable overlays but
retained its ownership of the full backup bases. Their local hash checks remain
permission-blocked even with the VM off; the earlier assumption that shutdown
alone would release every file was incorrect. The four first-generation overlay
hashes and the concrete backing-file permission errors are recorded in
`baseline-preserved-20261129T0345Z/preserved-disk-and-memory-validation.json`.
No successful `qemu-img check` is claimed. The next empty overlays use explicit
virtual sizes from the saved QMP inventory, without opening the unreadable
ancestors during creation; QEMU itself can read the unchanged backing chain.

Control metadata and root session journals were exported separately without
crossing live mounts: `incident-controls-metadata-20261129.tar`, 348160 bytes,
95 entries, SHA-256
`7dc59dcbd9695374dcdce8c3aa11a90ee20e3d7976ac6474779c4c66bf086109`.
This private archive includes test passwords. A preceding live archive also
contains current ciphertext files and has filename-translation warnings; it is
not an atomic filesystem snapshot or the authoritative metadata archive.

The guard's build/test/native-control evidence, committed source inventory,
stage/native package, rollback package and private test credentials were exported
before reboot as `guard-validation-and-package-private-20261129.tar`,
228669440 bytes, 3908 entries, SHA-256
`a7212abf70393ed2cdf710238fc5eeb9e74524422646885f9c494ee1c19c7f7c`.
The archive completed without warnings and contains no device or unsafe-path
members. Post-reboot checks and ordinary shutdown/start observations are separate
JSON records beside it. The broader product work and eight prepared, unvalidated
harness changes remain outside this incident's completion claim.

## Investigation and repair acceptance

1. Identify the blocked buffer/worker dependencies and distinguish this case
   from pre-existing retained failures. Preserve live traces before recovery.
2. Determine whether an ordinary userspace integration repair or an established
   upstream/OS fix addresses the demonstrated cause. No locally invented kernel
   behavior or archived experimental mechanism is authorized.
3. Use matched bounded native controls to establish the relevant cause; isolate
   plain backing storage, FUSE/engine and the extra outer-container fixture as
   needed. Do not erase the original failure by substituting an easier workload.
4. Verify the fix with the original affected full-storage behavior, committed
   data checks, resumed writes, normal close/reopen, and a responsive guest.
   Verify ordinary shutdown separately. Recovery or larger resource limits alone
   do not establish a fix. This gate remains open for a real upstream kernel
   repair: refusing new sessions is verified containment, not a capacity-test pass.

Two harness defects are recorded separately: reports were placed on the backing
filesystem being exhausted, and default timeout handling could forcibly signal a
storage operation and then wait indefinitely. Prepared untested changes exist in
the worktree. They must not be called the cause of this kernel stall or its fix
without evidence.
