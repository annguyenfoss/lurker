# OpenBSD softraid CRYPTO / RAID1C — `bioctl`

Research checked **2026-12-01**. Scope: OpenBSD-current `bioctl(8)` (manual dated 2026-10-19), `softraid(4)`, and upstream source listed below. This is the native tool's interface, including features Lurker does not expose. No storage operations were executed.

## Cheatsheet

`CHUNK`, `OTHER`, `REPLACEMENT`, and `KEYDISK` stand for deliberately selected RAID partitions; `VOLUME` is the resulting virtual `sdN` disk. Commands describe privileged native operations. Prepare backing devices/RAID partitions separately. Formatting and filesystem mounting are separate steps.

```text
bioctl softraid0                                  List volumes/chunks
bioctl -v VOLUME                                  Detailed volume information
bioctl -c C -l CHUNK softraid0                     Create OR assemble/unlock CRYPTO
bioctl -c 1C -l CHUNK,OTHER softraid0               Create OR assemble/unlock RAID1C
bioctl -c 1C -l CHUNK softraid0                     Assemble existing degraded RAID1C
bioctl -c C -l CHUNK -k KEYDISK softraid0           Keydisk authentication
bioctl -c C -l CHUNK -r auto softraid0             Calibrate KDF on creation
bioctl -c C -l CHUNK -s softraid0                  Read passphrase from stdin
bioctl -c C -l CHUNK -p PASSFILE softraid0          Read passphrase file
bioctl -P VOLUME                                  Change passphrase
bioctl -P -r ROUNDS VOLUME                        Change passphrase and KDF cost
bioctl -d VOLUME                                  Detach virtual disk
bioctl -O CHUNK VOLUME                            Mark a mirror component offline
bioctl -R REPLACEMENT VOLUME                      Start degraded mirror rebuild
sysctl hw.sensors.softraid0                       Kernel health/status sensors
```

**Creation and unlocking share `-c`:** existing metadata determines assembly. There is no separate `open`, `isLuks`, or `luksDump` equivalent. Passing an unintended blank partition can create a volume. Upstream examples and this sheet are not a metadata-presence check.

## Action and parameter reference

### Shared CRYPTO and RAID1C controls

| Action / option | Parameters and effect |
| --- | --- |
| `-c C` | One encrypted chunk, without redundancy. Operates against controller `softraid0`. |
| `-c 1C` | Encrypted mirror. At least two chunks to create; at least one to assemble an existing array. Can support more than two mirror members upstream. |
| `-l CHUNK[,CHUNK...]` | RAID partition device list, required with `-c`. These are storage providers, not ordinary encrypted-image paths. A file needs a separately configured `vnd` provider and partition layout. |
| `-d VOLUME` | Detach the virtual volume by its exact disk name. Unmount filesystems first. Does not erase ciphertext or format a filesystem. |
| `-P VOLUME` | Authenticate old passphrase, then establish a new passphrase/KDF wrapping. Changes authentication, rather than re-encrypting every payload sector. No LUKS-style independently managed user keyslots are exposed. |
| `-r ROUNDS` | New-volume or passphrase-change KDF work factor. `auto` is default; numeric parser accepts 16 through `2^30`. Opening uses the recorded KDF parameters. |
| `-k KEYDISK` | Native keydisk authentication through a special device. A keydisk is not a generic binary keyfile or a passphrase text file. |
| `-p PASSFILE` | Passphrase from a root-owned file with exact mode `0600`. Source reads the first newline-terminated text line; this is not arbitrary binary-key input. |
| `-s` | Noninteractive passphrase input through stdin instead of the terminal. Suppresses prompts, confirmation, and retry. Passphrase change consumes old then new passphrase. |
| `-C noauto` | Prevent automatic boot assembly. Explicit later assembly still works. |
| `-C force` | Override certain creation metadata checks. This is an upstream option with metadata-loss consequences, not ordinary unlocking. Multiple `-C` flags use commas, e.g. `-C force,noauto`. |
| `-i` or no action option | Display controller/volume information. |
| `-h`, `-v` | Human-readable sizes and more verbose information. `-h` is not help. |
| `-q` | For an `sd` device, report vendor/product/revision/serial; not a cryptographic header dump. |

### RAID1C maintenance

| Action / option | Parameters and effect |
| --- | --- |
| `-O CHUNK VOLUME` | Mark a component offline. Use the assembled volume as the final argument, not `softraid0`. |
| `-R REPLACEMENT VOLUME` | Rebuild into a replacement RAID partition. Cannot change the array's member count. Use a full device path. |
| Existing single-member assembly | `-c 1C -l SURVIVING_CHUNK softraid0`; missing members become offline and require rebuilding before they rejoin. No native `--degraded` switch is documented. |
| Status | `bioctl VOLUME`, `bioctl -v softraid0`, and `sysctl hw.sensors.softraid0` expose array/member state and rebuilding health. |

An intact array must not be confused with a freshly discovered replacement. Rebuild is a separate maintenance action; merely reconnecting a missing member is not its completion.

### Related actions outside encryption management

`bioctl` also controls hardware RAID devices. `-a` (alarm), `-b`/`-u` (enclosure blinking), `-H` (hardware hot spare), and `-t` (patrol) belong to its hardware-controller interface. They are not encryption/key-management parameters. Other `-c` disciplines (`0`, `1`, `5`, `c`) provide striping, ordinary mirroring, parity, or concatenation and are outside these two encrypted formats.

## Cryptographic choices

| Property | Upstream behavior / CLI tunability |
| --- | --- |
| Payload cipher/mode | Current creation code fixes AES-XTS-256. No cipher/mode selector in `bioctl`. |
| Payload key size | Two 256-bit AES keys per XTS key pair, 512 bits combined. This is not AES with a 512-bit component key. No key-length option. |
| Password KDF | Newly generated authentication uses `bcrypt_pbkdf`; cost selected with `-r`. Existing older PKCS#5 PBKDF2 metadata can be derived by the checked source. No user-facing KDF-algorithm selector. |
| Automatic KDF cost | Source calibrates approximately one second of thread CPU work, minimum 16 rounds. With automatic passphrase change, an existing higher bcrypt round count is retained. Calibration depends on the host. |
| Salt | Generated randomly; current source stores a 128-byte PBKDF salt. No salt-size/content CLI option. |
| Hash algorithm / hash size | No selectable digest or output-length knob. Internal key masking/checking uses fixed algorithms; the checked kernel source uses AES-ECB-256 for masking and HMAC-SHA1 for the key check. This is not a selectable whole-disk data-authentication scheme. |
| Payload authentication | XTS encryption does not itself authenticate data sectors. Mirror redundancy is not a data MAC. |
| Sector size / PBKDF memory / parallelism | No `bioctl` crypto selector for these. Device/filesystem geometry is separate from cryptographic algorithm settings. |
| Signing and public-key recipients | No signing, verification, certificate, or public-key-recipient interface. |

The kernel defines legacy AES-XTS-128 metadata identifiers as well. Their presence in headers is not a documented `bioctl` create-time algorithm choice.

## Recovery and format limitations

- No documented `bioctl` action for header export/restore, cipher conversion, payload re-encryption, metadata repair, or independent keyslot addition/removal. Device imaging/backups and OS recovery procedures are separate tools/workflows; ordinary `bioctl` output is not a restorable header backup.
- CRYPTO has a single chunk and no redundancy. RAID1C mirrors encrypted sectors and requires the same credential to unlock the volume; mirror members are not separate recipient keys.
- Passphrase replacement does not invalidate independently retained old metadata/ciphertext copies. Maintain protected backups accordingly.
- Filesystem creation, filesystem checks, filesystem resize, and mount/unmount belong to separate native utilities. Do not infer them from the encryption assembly command.
- The keydisk and passphrase workflows are documented authentication alternatives. The CLI does not expose LUKS-style add-a-second-passphrase/keyslot commands or a direct keydisk-to-passphrase conversion action.

## What Lurker currently uses

Lurker's OpenBSD adapters use `-s -C noauto -c C` or `-s -C noauto -c 1C`, adding `-r auto` when creating. They send the passphrase over stdin and use `bioctl -d` for native close. The CRYPTO mount path checks native metadata before assembly so a missing header cannot become accidental creation.

Lurker fixes AES and accepts passwords for these backends. Native keydisks, arbitrary `-r`, `bioctl -P`, mirror rebuild, and offline-member maintenance are not Lurker CLI controls. Lurker creates two-member RAID1C, tracks a recovery descriptor, and offers `--member` and an explicit `--degraded` policy. Those are wrapper policy/identity checks, not native flags. Supported physical providers and file-backed routes retain their existing qualification boundaries.

Local references: `crates/lurker-core/src/bsd/openbsd.rs`, `crates/lurker-core/src/bsd/raid1c_native.rs`, and `DIRECTIVES/LLM/ENCRYPTION.md`.

## Sources

- OpenBSD-current `bioctl(8)` actions and CLI flags: https://man.openbsd.org/bioctl.8
- OpenBSD-current `softraid(4)` disciplines, member model, status and limits: https://man.openbsd.org/softraid.4
- Upstream `bioctl.c`, source identification `1.159 2025/04/18`: https://github.com/openbsd/src/blob/master/sbin/bioctl/bioctl.c
- Upstream kernel crypto implementation, source identification `1.148 2026/06/05`: https://github.com/openbsd/src/blob/master/sys/dev/softraid_crypto.c
- Upstream crypto constants and PBKDF metadata structures: https://github.com/openbsd/src/blob/master/sys/dev/softraidvar.h

The `master`/OpenBSD-current references move. Confirm the target release's installed manual and source before translating these capabilities into a new Lurker integration.
