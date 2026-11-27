- NetBSD
  - exFAT
    - **Completion:** 4/5
    - **Completion judgement:** The installed CGD container and GPT routes have actual-user payload, normal-close, reopen and append proof. One bounded mounted deletion/absence supplement remains unexecuted, alongside a finite ledger correction. This is minor live qualification, so 5/5 is premature; no new filesystem implementation is demonstrated necessary.
    - **Filesystem support:** 4/5, fixed and unchanged.
    - **Remaining works:**
      - **NETBSD-EXFAT-NAMESPACE:** Execute only the retained CGD exFAT namespace case: clone the closed retained image and mandatory parameters, preserve originals, verify prior hashes, create/sync/unlink/rmdir as UID/EUID 1300, close/reopen normally and prove absence plus preserved hashes. Coordinate the shared idle gate after the separately owned retained ZFS fixture is resolved; ZFS engineering is not additional exFAT work.
      - **NETBSD-EXFAT-LEDGER:** Correct the exFAT applicability entries to name the actual installed `8e09ac8` artifacts and container continuation/device receipts, and incorporate the namespace outcome. Preserve original failed receipts and the settled CryFS limitation.
    - **Complexity:**
      - **NETBSD-EXFAT-NAMESPACE — Low:** A prepared sequential controller uses the working native CGD route and a closed 256 MiB image. Remaining work is a small real storage case with identity/hash checks; shared host readiness is its scheduling dependency.
      - **NETBSD-EXFAT-LEDGER — Low:** Bounded evidence-pointer/artifact correction; no product or prerequisite code change.

Evidence was independently inspected locally and through SSH. Fresh inventories
were observed at 2026-11-27T19:01:19Z and 19:01:34Z; read-only receipt retrieval
followed (guest UTC; the report round is dated November 28).
The assessed pre-documentation source is
`25d480a92052551cc7b61a7ca9bef9417a4af684`.
Private observations are under
`target/goal-validation/pair-progress-20261128/netbsd/exfat/`.

The actual installed prefix is
`/opt/lurker-native-fresh-20261127-netbsd/installed-8e09ac8`, built from
`8e09ac8779bfd022bff05a8753d351db5611a552`.
Fresh remote hashes match the retained install manifest: CLI
`29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7`, helper
`6b95679559a70cc9accab82adaa3db5c98e441a66331ac438e1f6fefd1f3d8f2`, desktop
`6b9832cd907889d8c51e6c6cf313ed5c7eb6b87d19d3b6d517aa69a6edda12d4`.
The package receipt records SHA-256
`b5b886763cdd8edcc44e20db0332963e6c9be3e3568a9899da6f3ef8cb8803c0`.
Current `bsd/netbsd.rs`, `bsd/netbsd/filesystems.rs`,
`bsd/netbsd/physical.rs` and `bsd/netbsd_access.rs` have no diff against that
installed source. The adapter uses `mkexfatfs`, native `mount.exfat`, CGD and
trusted ReFUSE/puffs capability checks; normal writes use caller ownership and
`umask=077`. History shows the prerequisite/permission integration at
`a90fcfd`, `091bd71` and `8e09ac8`. Dirty NetBSD LKL syscall/builder WIP is
preserved cut experimental work, not a pending exFAT dependency.

Under `target/goal-validation/native-fresh-20261127/hosts/netbsd/`:

- `validation/final-installed8e-matrix.json` contains exFAT container/device create and native mount identity, UID 1300 payload writes, UID 32767 denial, successful rename/directory fsync, fixed-mode 0700 and hardlink ENOSYS 78. The device CGD append/final verify passed with all five hashes matching and normal close. Its overall failed status is the distinct CryFS backing failure.
- The container's initial `inner.log`, freshly reread remotely, shows the failed inner receipt write (`PermissionError`), not a failed CGD payload reopen. `validation/final-cgd-container-continuation.json` independently supplies the missing CGD continuation: UID/EUID 1300 append and final verification match, both close operations return zero and no mount remains. The actual remote receipt `/var/tmp/lurker-native-fresh-20261127-netbsd/validation/final-cgd-container-continuation/result.json` has the same SHA-256 `5b7c825eb19f56f7ce547fb56d1e2db62e327877f773f2bb6664c5ecc832d6be`; its four exFAT mount/close logs were reread.
- `validation/exfat8e-inner-failure.tgz` retains the controlled CryFS backend diagnostic: `publish new encrypted block: Function not implemented`. `device/final-installed8e/exfat-retained/case-evidence.tgz` retains the GPT create/mount/close and failed CryFS receipts. This native atomic-publication restriction is settled; do not schedule a speculative CryFS workaround.
- The executed `build/final-installed-{matrix,device-matrix}.py` feature function performs hardlink and rename, but no mounted unlink/rmdir/absence case. Its `source.unlink()` deletes a closed encrypted image on host FFS and cannot supply that proof.
- `build/namespace-supplement/frozen-plan.json` is explicitly source-only, with six CGD scopes and five healthy CryFS backings. Its exFAT scope is CGD only. `namespace-round.py` requires every CGD/vnd unit idle and preserves the existing exFAT source through cloning. No executed namespace receipt was located; its designated remote control/plaintext directories are freshly confirmed absent.
- `cases/applicability-final.json` calls the CGD entry installed8e, but still attaches `dac5010` source, CLI/package identities and old retest pointers. Its CryFS entry retains an older engine/control pointer. Correct these references without erasing failures or changing finalized support.
- `validation/final-helper-gui8e.json` records installed-helper and real desktop-callback success. `validation/reboot-installed8e.json` and `root-five-reboot-audit8e.json` cover representative mounted reboots; they do not constitute a separate exFAT reboot receipt. No extra reboot task is inferred from that bounded coverage.

Fresh host state is NetBSD 11.1 GENERIC amd64, booted November 27 08:44:31.
No exFAT mount, FUSE daemon or build/test controller is active. The retained
exFAT image still exists as a caller-owned 0600 file of 268435456 bytes, with
its 197-byte mandatory sidecar. `vfs.generic.usermount=0` and putter is
root:wheel 0600. A separate retained ZFS pool
`lurker_1524-1795774893237520885-5` remains ONLINE over cgd0/vnd0, with zero
reported read/write/checksum errors; its stopped phase-A controller PID 1533
is absent. The actual phase-A receipt records an import-alias guard stop.
This retained fixture prevents the namespace controller's all-maps-idle gate;
it is storage state, not a running job. No hook is installed.

This assessment ran no tests/builds or capability probes and made no guest
changes. It read selected raw logs/receipts and artifact metadata, not secret
files or image contents. The missing initial exFAT inner receipt stays missing;
controlled later failure and CGD continuation evidence remain separate. Shared
frontend/representative reboot evidence is not relabeled as exFAT-specific.
The fixed support ceiling includes the documented native/CryFS limitations;
completed and cut work remains closed.
