# Retained native resources and withdrawal

This is an account of failed experiments, not authorization to resume them.
Product rollback does not justify killing workers, forced unmount, discarding
ciphertext or claiming that disappearance proves normal close.

The last experimental runner `20261128T154204Z-67c5a577` was cancelled during
ordinary Cargo compilation. Its native result records `workspace-check=cancelled`;
the job's aggregate status is `failed`. It never reached the queued engine stages.
There is no live runner lock at the withdrawal inventory. No new experiment is
queued. Compiler caches and all failed receipts are retained.

Inventory at withdrawal:

`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/dragonflybsd/preflight/invention-withdrawal-001.json`

SHA-256: `3e7fc0cd120429e7ed6236c9841f37fe1bb27ce24df8310d8e8cc18c488185dc`.
Boot remained `1795847076.868399450`.

| Retained state / resource | Observation and ownership | Safe next action |
| --- | --- | --- |
| `/var/run/ldf-e85f559514ea0de1` | CryFS worker9026/broker9025; failed ext4 normal unmount; broker in native wait, b/s aliases retained; missing plaintext mount row does not prove completed close | Preserve exact fixture and wait/birth/FSID evidence; no force, PID kill or pathname replacement |
| Old ext4 outer session `8803-1795864399985867254-0` | `/tmp/lhfb-o8wfh45l`; vn4/5 plus recorded LUKS1 mapper; associated with the previous failed inner session | Keep attached until inner resources can be safely resolved; do not run recursive listing/stat of its unmounting m path |
| Probe processes9272/9274/9275/9276/9277/9283 | Two `ls -la` probes are stuck in native filesystem waits, with their launch chain retained | Preserve as failed probes; do not repeat the directory listing or classify them as zombies from parentheses |
| `/var/run/ldf-547bf7fc01b221dd` | CryFS worker10057/broker10056/sudo10055; old authentication timeout; no plaintext mount, b/s aliases retained | Preserve; old paused broker does not provide verified close authority |
| Old UFS1 outer session `9849-1795866965134123248-0` | `/tmp/lhfb-3xwpqo2p`; vn6/7 plus recorded LUKS1 mapper | Preserve while inner worker/aliases remain unresolved |
| `/var/run/ldf-502a8206f8f48c92` | CryFS image06 worker11428/broker11427; old startup timeout, no plaintext mount, b/s aliases retained | Preserve original failed receipt and live worker identity; a newer passing image is not a repair |
| `/var/run/ldf-f188c67069c4bebd` | Historical worker5163; no matching live process at later observations; original wait status unknown, two aliases retained | Do not claim clean close or infer ownership release from absence |
| `/var/run/ldf-02757b45ffa5154f` | Historical worker5519 recorded exit86; broker5518/sudo5517 still observed, aliases retained | Preserve nonzero wait; no normal-close pass |
| `/var/run/ldf-4c64bfa873154cbc` | Historical worker5783 pre-auth failure; wait uncertain, two aliases retained | Preserve and reconcile exact old metadata separately |
| exFAT outer session `17937-1795880273755728648-0` | `/tmp/lhfb-dv93b92g`; original Go fixture9e433d0a92533bc5 failed before any inner worker | Ordinary close through the unchanged qualified disk product is permitted after exact session/fixture checks; record its actual result separately |
| `/dev/vbd1s1@LKLWORK` | `/var/lurker-native-fresh-20261127/lkl-work`; pre-existing ordinary build storage | Outside this experiment's teardown; no experimental LKL execution or automatic detach |

All failed Go sessions and the failed Cryptomator privacy session were separately
normally closed under their recorded recovery runs. Their original failed receipts
are still failures. New successful pilot plaintext/source/state mounts were closed.
Retained root-owned pilot directories contain forensic artifacts; they were not
installed as Lurker's public product backend or helper capabilities. Do not modify
an immutable image needed by a retained worker merely to make the tree look clean.
They are not on the product's normal backend discovery paths and must not be
activated by a release builder/service.

The existing native disk product remains distinct:

- Source: `8ca1a4e26d5f3701c379bb256382a72b388e2078`.
- Binary: `/opt/lurker-native-fresh-20261127/candidate/bin/lurker`.
- SHA-256: `9d6fb4e4a24ab192ec7dfcb8a3720035969517276c312354f4b0f622d6e3e93b`.

Stock FUSE2 was unchanged. The separate FUSE3 prerequisite was built from unchanged
upstream source with its documented custom-I/O option. No kernel change was made.
Do not remove a system prerequisite or reboot the VM as an undocumented substitute
for recovering the failed sessions. Any later host teardown must preserve original
failures and distinguish normal close from shutdown/crash cleanup.

## Completed disposable-backing cleanup

Withdrawal verification run `20261128T161134Z-3efd387d` normally closed the exact
worker-free exFAT outer session `17937-1795880273755728648-0` through the unchanged
qualified8ca disk binary. It checked the original failed inner receipt had zero
brokers, compared the exact source/session/target and product hash, then required
unmount exit0, target absence and byte-equivalent remaining old disk sessions.
There was no force. The failed inner receipt SHA-256 remains
`0bbe072edee95e96cf5d3b429d0a40d8eabad688915bc41ddbd687ef10c0f64c`.

Native cleanup receipt:
`/tmp/lurker-matrix-1300/runs/20261128T161134Z-3efd387d-dragonflybsd/exfat-normal-close.json`.
The original encrypted image/key/failed receipt remain preserved. This is cleanup
of a disposable backing, not an exFAT directory-engine qualification pass. The
two older failed ext4/UFS1 outer sessions and their associated failed CryFS
resources remain separately retained as listed above.
