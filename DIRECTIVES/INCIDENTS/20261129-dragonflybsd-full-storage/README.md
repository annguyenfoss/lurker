# DragonFly BSD system-wide filesystem stall during bounded storage exhaustion

Status: investigation open; no verified fix. This is a severe release-blocking
failure of the private qualification environment. A kernel panic or complete VM
crash has not been observed: console switching, ICMP and SSH authentication
remain responsive while filesystem operations and new command sessions stall.
The broader Lurker completion goal remains paused; this incident investigation
and its necessary repair are the user's current instruction.

## Reproducible inputs and workload

- VM: `dragonflybsd-core-01`, UUID `794e1789-501c-491b-95b6-608488ea88eb`;
  DragonFly x86_64, 2 vCPUs, 4 GiB RAM. Last verified guest boot:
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

The pinned source identifies `flstik` as the buffer-pressure wait in `bd_wait`.
The FUSE unlink path calls `vinvalbuf(..., V_SAVE, ...)` before removing the file.
These establish the blocked operations, not the original buffer owner or causal
cycle. Existing older retained FUSE/mapping failures are a confounding input;
this run must not be attributed to one engine, backing filesystem or encryption
layer without further evidence and equivalent controls.

Source references:
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/kern/vfs_bio.c
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/kern/vfs_subr.c
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/sys/vfs/fuse/fuse_vnops.c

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

No forced reset, panic or memory dump has been performed. The first DDB visit
ended with normal `c`/CPU restart before the user stopped debugging. The user
subsequently authorized deeper diagnosis, documentation and a fix; that work is
now active. Old failed records must remain failed even if later recovery works.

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
   do not establish a fix.

Two harness defects are recorded separately: reports were placed on the backing
filesystem being exhausted, and default timeout handling could forcibly signal a
storage operation and then wait indefinitely. Prepared untested changes exist in
the worktree. They must not be called the cause of this kernel stall or its fix
without evidence.
