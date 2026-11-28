# Historical observations — not release qualification

These results belong to the original exact artifacts and scopes. Withdrawal does
not erase them, reinterpret failures as passes, or promote them to product support.
The chronological host report is retained at
`DIRECTIVES/PLAN/HOST_FINISH_20261128/results/dragonflybsd.md`.

Native host: `adjutant@dragonflybsd-core-01`, DragonFly 6.5-DEVELOPMENT stock source
`e17b9176356e3afb3427d71c21108a8a849cd4d5`, kernel SHA-256
`dbc7827922fed75bf63ef0678fd5884f007c178ecc610d5a1ffe467d92ba3d62`.
No kernel patch or deep-memory inspection was installed/performed for this work.

| Experiment | Actual evidence | Limit |
| --- | --- | --- |
| Go native port/ABI | C/Go layout, syscall/time/dirent/parser controls; native compilation and full mounted pilots | Local port plus custom broker; no installed product qualification |
| Go close identity/recovery | `20261128T142017Z-dbf4b801`: original failed fixture recovered separately, original worker wait0; new parent-close pilot passed | Original failed receipt remains failed |
| Shared Go builder | `20261128T143754Z-f28e4907`: 19 builder tests and native pinned build | Build delivery proof for an experimental port, not release approval |
| Caller-chosen Go target | `20261128T144949Z-8d082735`: separate old-fixture recovery, new three-mount pilot, nonempty/symlink/source-target refusals, ancestor replacement, busy/signal, hashes and reconnect | Newer ancestor-access/terminal-receipt changes were not fully retested |
| CryFS full patched engine | `20261128T142107Z-47705f60` built; `20261128T142823Z-92a3dc15` passed staged HAMMER2/ext4/UFS1 pilots and nine normal closes | Depends on withdrawn custom locked-key allocator/bootstrap; not eligible first-release support |
| CryFS startup timeout | `20261128T142519Z-11369040` failed with the old 45-second authentication limit; later valid starts measured about 50–57 seconds | Original worker11428 retained; later passing artifact does not repair that session |
| Cryptomator directory sync | `20261128T143925Z-5ec1a4c2`: actual CryptoFS directory mapping, native force, held-across-rename and invalid/released/live handle controls | Custom adapter/provider; mounted proof was a separate step |
| Cryptomator privacy failure and recovery | `20261128T144151Z-77f84b10` failed foreign listing; `20261128T144631Z-f97ee804` separately verified original hashes and normally closed worker13035 | Original privacy failure preserved |
| Cryptomator03 mounted pilot | `20261128T145043Z-f0ff2884`: directory sync, eleven namespace operations, actual caller/foreign denial, busy/signal, reopen/append/final five hashes/reconnect, three exits0 | Private custom provider/bridge; installed CLI/helper/Slint and package closure unfinished |
| Four backing containers | `20261128T145357Z-662c23fb`: ext4/UFS1/HAMMER2/NTFS each passed three engines, outer close/reopen/reverify and final close | Twelve staged experimental cells; CryFS depends on the withdrawn arena; no device/reboot/product qualification |
| exFAT | Same run: backing create/mount and Go initialization0; harness symlink creation returned ENOSYS78 before any inner worker | No exFAT engine lifecycle pass; failed fixture and outer backing retained at withdrawal checkpoint |
| Workspace integration | `20261128T154204Z-67c5a577`, source `02e93eaa4f17bf85bc4e1a926176d15c79e7b909`, cancelled during workspace-check after the user's reminder | Not a compiler/test failure claim, not a passing workspace check; test/broker/exFAT stages did not run; later core adapter was not covered |
| New shared CryFS/Cryptomator builder and core adapter | Source samples preserved | New shared CryFS build/closure, newest generalized Cryptomator bridge/builder and full Rust create/mount/close/discovery were not qualified |

Representative artifact identities:

- Shared-builder Go engine:
  `7ef5fbcaf0213e9c83f7866cd4eb4c136fd031dcda5bc6bb4036afb70e0fd072`.
- Caller-target01 Go broker:
  `fc08088a32e24daf961ca8b2835c6088b3e1889f948f1ed63fc42bc511f375c4`.
- Patched CryFS engine:
  `94579000afd30e9a88318dcf3583e127e164ca4fab52155bf4ca3428b1530a3a`.
- Cryptomator03 broker:
  `027194d5811769cef6acd11cd733fa4c6cc5b7422f5309e3783a79446f5a115a`.
- Cryptomator03 bridge:
  `4912b187150acae82354c4389e425c2281d39c9cc2f053fc979e6308f77195e8`.

The archive's `evidence-index.json` copies the 192-file/1769666-byte collector
index: original native paths, local evidence paths, byte counts and hashes.
Raw logs/receipts remain under canonical ignored evidence:

`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/dragonflybsd/validation/resumed-native-repairs/`

Native terminal source snapshots were preserved with complete restore inventories
under `~/.cache/lurker/host-finish-20261128-dragonflybsd/terminal-run-sources`.
Operations001–010 archived81 terminal source trees. This archive does not include
fixture credentials, private encryption keys, data images or JVM/binary payloads.
Do not infer their availability from source samples; verify the actual retained
host/artifacts before any future review.

## Withdrawal validation completed

`20261128T161134Z-3efd387d` passed on rollback source
`deef414c935d9510bd18cd7c4d2b55f52fd6ba7f`: archive/baseline isolation, exact
worker-free exFAT normal close, 19 builder regression tests, workspace check and
134 workspace tests (zero failures; five existing native tests ignored).
The default tests exercised the restored baseline, including43 desktop tests;
no archived sample, experimental engine or custom provider was executed.
The native runner finished and released its host lock. See
`withdrawal-evidence-index.json` for final result/log/cleanup hashes.
