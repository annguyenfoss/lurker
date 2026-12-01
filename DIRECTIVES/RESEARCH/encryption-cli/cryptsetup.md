# cryptsetup — LUKS1 and LUKS2

Research date: 2026-12-01. Baseline: upstream **v2.8.9** action manuals and this host's `cryptsetup 2.8.9 --help`. This is an upstream CLI reference, not a proposal to expose every option in Lurker. Commands below are templates, not executed tests. `DEV` means an encrypted device or image; `NAME` means its mapping under `/dev/mapper/`.

## Cheatsheet

```text
cryptsetup
├── luksFormat DEV --type luks1|luks2          Initialize header and first credential
├── open DEV NAME --type luks                 Unlock; luksOpen is an alias
├── close NAME                                Remove mapping; luksClose is an alias
├── status NAME                               Inspect an active mapping
├── resize NAME [--size SECTORS]               Resize mapping, not filesystem
├── refresh NAME                              Change activation/performance settings
├── isLuks DEV [--type luks1|luks2]             Detect format through exit status
├── luksDump DEV [--dump-json-metadata]         Inspect header; JSON is LUKS2 only
├── luksUUID DEV [--uuid UUID]                  Read or change UUID
├── luksAddKey DEV [NEW_KEYFILE]               Add an alternative unlocking credential
├── luksRemoveKey DEV [KEYFILE]                Remove the supplied credential
├── luksKillSlot DEV SLOT                      Remove a specific keyslot
├── luksChangeKey DEV [NEW_KEYFILE]            Replace an existing credential
├── luksConvertKey DEV                         Change LUKS2 keyslot PBKDF parameters
├── luksSuspend NAME                           Freeze I/O and evict the key
├── luksResume NAME                            Authenticate and resume I/O
├── luksHeaderBackup DEV --header-backup-file FILE
├── luksHeaderRestore DEV --header-backup-file FILE
├── token add|remove|import|export|unassign DEV  Manage LUKS2 token metadata
├── config DEV                                 Change LUKS2 label/slot priority
├── convert DEV --type luks1|luks2              Convert header format
├── reencrypt DEV                              Rotate volume key / change data encryption
├── repair DEV                                 Attempt metadata/re-encryption recovery
├── erase DEV                                  Erase every keyslot; luksErase is an alias
└── benchmark                                  Measure cipher / password KDF performance
```

`luksFormat` initializes encryption metadata; it does not create an inner filesystem, encrypt existing plaintext in place, or erase the entire payload area. `open` creates a decrypted block mapping; it does not mount a filesystem. `erase` removes access credentials, rather than overwriting every data sector.

## Cryptographic parameters

| Selection | CLI parameters | Meaning and boundaries |
| --- | --- | --- |
| Format | `--type luks1`, `--type luks2` | Format-time choice; existing volumes are detected during ordinary open. |
| Data cipher, mode, IV construction | `--cipher`, `-c`, e.g. `aes-xts-plain64`, `serpent-xts-plain64`, `twofish-xts-plain64` | Accepted combinations depend on kernel crypto support. IV hash embedded in a cipher specification is separate from the password hash. |
| Data key length | `--key-size BITS`, `-s BITS` | Bits, not bytes or hash length. AES-XTS uses two component keys: 512 bits combined means two 256-bit keys. On open, recorded header parameters govern encryption. |
| Password hash | `--hash HASH`, `-h HASH` | Selects the LUKS key-setup hash where applicable. LUKS1 uses a shared hash across slots; LUKS2 permits per-slot PBKDF2 settings. It does not select Argon2's internal hash. |
| Hash output length | No generic `--hash-size` | Selecting `sha256` versus `sha512` selects a defined algorithm and output size. This is independent of data-key size. |
| Password KDF | `--pbkdf pbkdf2\|argon2i\|argon2id` | LUKS1 supports PBKDF2 only; LUKS2 supports all three. |
| KDF target time | `--iter-time MS`, `-i MS` | Benchmarks a target password-processing time; not a literal iteration count. |
| Exact KDF iterations | `--pbkdf-force-iterations N` | Bypasses time calibration. PBKDF2 iterations and Argon2 passes have different meanings. |
| Argon2 memory / parallelism | `--pbkdf-memory KiB`, `--pbkdf-parallel N` | Not PBKDF2 options. Calibration and available resources can reduce requested costs. Read the stored result with `luksDump`. |
| Keyslot encryption | `--keyslot-cipher SPEC`, `--keyslot-key-size BITS` | LUKS2 only. Encrypts keyslot material; separate from the payload cipher/key size. |
| Encryption sector size | `--sector-size BYTES` | LUKS2 format/reencryption setting, normally 512–4096 in powers of two; kernel/filesystem support matters. LUKS1 retains 512-byte sectors. |
| Header layout | `--luks2-metadata-size BYTES`, `--luks2-keyslots-size BYTES`, `--offset SECTORS` | LUKS2 metadata/keyslot allocation and payload start. `--align-payload` is deprecated. Larger keyslot material can reduce usable slot capacity. |
| Salt | No supported CLI salt/length override | Generated and recorded by the format. It is not an ordinary user-supplied parameter. |
| Volume-key source | `--volume-key-file FILE`, `--volume-key-keyring DESC` | Supplies the actual encryption key where supported, bypassing credential recovery. Unlike an ordinary keyfile, possession can directly decrypt data. |
| New volume key | `--new-volume-key-file FILE`, `--new-volume-key-keyring DESC`, `--new-key-size BITS` | Reencryption-specific controls; distinguish old-key size from new-key size in the version's action manual. |
| Randomness | `--use-random`, `--use-urandom` | Selects the OS random source for generated volume keys; does not select a cipher or KDF. |
| Integrity | `--integrity ALG`, `--integrity-key-size BITS` | LUKS2 optional authenticated/integrity configuration. Requires compatible kernel and storage layout; ordinary XTS alone does not authenticate data. |

Keyslot addition, replacement or PBKDF conversion changes how the existing volume key is protected. It does **not** rotate that key or rewrite payload encryption. Changing the payload cipher or key requires reencryption.

## Credential and token controls

| Purpose | Parameters / behavior |
| --- | --- |
| Existing credential | `--key-file FILE` / `-d FILE`; `--keyfile-offset BYTES`; `--keyfile-size BYTES` / `-l BYTES`. `-` reads stdin as keyfile bytes, including newlines. Interactive password input is line-oriented. |
| New credential | `luksAddKey DEV NEW_KEYFILE` or `--new-keyfile FILE`; `luksChangeKey DEV NEW_KEYFILE`. New-input slicing uses `--new-keyfile-offset` and `--new-keyfile-size`. |
| Slot selection | `--key-slot SLOT` / `-S SLOT`. LUKS1 IDs 0–7; LUKS2 IDs 0–31, with actual capacity constrained by header space. In `open`, it restricts which slot is tried. |
| Old versus new slot | For `luksAddKey`, `--new-key-slot SLOT` selects the destination and makes `--key-slot` select the authenticating slot. Without `--new-key-slot`, legacy `--key-slot` selects the new slot. |
| Unbound slot | `luksAddKey --unbound` stores an independent key in LUKS2. Such a slot cannot unlock the data segment. |
| Prompt behavior | `--verify-passphrase` / `-y`, `--tries N` / `-T N`, `--timeout SECONDS` / `-t SECONDS`, `--force-password` where supported. `--force-password` bypasses an enabled quality check, not authentication. |
| Token activation | `--token-id ID`, `--token-type TYPE`, `--token-only`; `--new-token-id ID` for supported new-credential actions. External plugins can supply credentials. |
| Token metadata | `token add --key-description DESC [--key-slot SLOT]`; `remove --token-id ID`; `import`/`export --json-file FILE`; `unassign --token-id ID --key-slot SLOT`. `--token-replace` replaces a selected token; `--unbound` allows no slot assignment. |
| Plugin controls | `--disable-external-tokens`, `--external-tokens-path DIR`; `--disable-keyring` where supported. Token JSON and its plugin must agree. TPM/FIDO enrollment is typically performed by a separate tool such as `systemd-cryptenroll`, not a generic cryptsetup enrollment action. |

Multiple ordinary slots are alternative credentials. Adding a password does not automatically require the previous password and the new password together. Token objects are metadata and retrieval instructions; importing JSON alone does not provision hardware or create a usable credential.

## Inspection and maintenance actions

| Action | Important parameters and effects |
| --- | --- |
| `isLuks` | Optional `--type luks1\|luks2`, `--header FILE`. Use the exit code, not an assumed text response. |
| `luksDump` | `--dump-json-metadata` for LUKS2; `--dump-volume-key` to expose the authenticated raw volume key, optionally `--volume-key-file FILE`. `--key-slot` / `--unbound` select relevant material. Default dump reports metadata, not the raw volume key. |
| `luksUUID` | `--uuid UUID` mutates the stored UUID; omission prints it. |
| `luksHeaderBackup` / `luksHeaderRestore` | `--header-backup-file FILE`; optional `--header` for detached headers. Restore replaces metadata/keyslots, not the encrypted payload. Old backups can retain revoked credentials. |
| `luksRemoveKey` | Removes a slot matching the supplied credential; this differs from selecting a numeric slot. |
| `luksKillSlot` | Positional `SLOT`; normally authenticates with another credential. Batch/stdin behavior can disable confirmation safeguards. Removing the last usable slot loses ordinary access. |
| `luksChangeKey` | `--key-slot`, keyfile controls and KDF settings. May use spare slot space before removing the old credential; overwriting without spare space has a failure window. |
| `luksConvertKey` | LUKS2 only; `--key-slot`, `--pbkdf`, cost/hash and keyslot-encryption settings. Retains the password and payload key. |
| `config` | LUKS2 only; `--label`, `--subsystem`, `--priority ignore\|normal\|prefer --key-slot SLOT`. Priority controls automatic slot selection. |
| `convert` | Mandatory `--type luks1\|luks2`. Requires inactive mapping. LUKS2 → LUKS1 needs compatible metadata/features, PBKDF2 slots numbered below 8 and no unbound/reencryption slots. Header conversion is not cipher conversion. |
| `repair` | Repairs supported metadata damage and can recover interrupted LUKS2 reencryption. Cannot reconstruct a lost random volume key or arbitrary destroyed keyslot data. |
| `erase` | Removes all slots. On an ordinary LUKS device, payload remains encrypted. Hardware OPAL has additional destructive behavior described separately below. |
| `benchmark` | `--cipher`, `--key-size`, `--hash`, `--pbkdf`, KDF memory/parallel settings. Measures algorithms in memory; not a whole-device filesystem benchmark. |

Detached-header operations use `--header FILE`. Back up the matching header/keyslots and payload; a payload image alone is insufficient for a detached-header volume.

## Activation and I/O controls

- `open`: `--type luks`, optional slot/credential/token controls, `--test-passphrase` to check authentication without activating; `--readonly` for an upstream read-only mapping. These upstream options do not change Lurker's single-mount policy.
- Mapping geometry: `--size SECTORS` / `-b`, `--offset SECTORS` / `-o`, and where applicable `--skip SECTORS` / `-p`. Units are 512-byte sectors unless the individual option says otherwise. Existing LUKS header geometry usually determines offsets.
- `resize`: changes an active mapping's length with `--size`; does not resize its partition or filesystem. Shrink the filesystem before shrinking lower layers.
- Key handling: `--disable-keyring` avoids loading the volume key through the kernel keyring; `--link-vk-to-keyring` can link it to a selected keyring where supported. `--serialize-memory-hard-pbkdf` serializes expensive unlock attempts to reduce concurrent memory pressure.
- `refresh` or `open --refresh`: changes activation flags without removing the mapping. LUKS2 `--persistent` can record supported flags for later activation.
- I/O flags: `--allow-discards`, `--perf-same_cpu_crypt`, `--perf-submit_from_crypt_cpus`, `--perf-no_read_workqueue`, `--perf-no_write_workqueue`, `--perf-high_priority`. Kernel/version requirements differ. Discards reveal allocation patterns.
- Integrity-specific activation: `--integrity-no-journal`, `--integrity-inline` where supported. Format-specific integrity controls also include `--integrity-no-wipe` and `--integrity-legacy-padding`.
- `close`: `--deferred` schedules removal when the last opener closes; `--cancel-deferred` cancels pending removal. This is not a filesystem unmount command.
- `luksSuspend` freezes access and removes the active key; `luksResume` reloads it after authentication. Suspending storage used by the running system can block the tools needed to resume it.

## Reencryption

`reencrypt DEV` can rotate the data key or change cipher/mode. LUKS2 additionally supports online reencryption, sector-size changes and initialized/resumable operations. LUKS1 uses an offline path with temporary working files and weaker crash resilience.

| Purpose | Parameters |
| --- | --- |
| Select operation | Default reencryption; `--encrypt` to encrypt existing plaintext; `--decrypt` to remove encryption |
| Target / staging | `DEV` or LUKS2 `--active-name NAME`; `--init-only`, `--resume-only`, `--force-offline-reencrypt` |
| Crypto change | `--cipher`, `--new-key-size`, `--sector-size`; `--keep-key` retains the payload key; KDF controls govern new slot protection |
| Space and extent | `--reduce-device-size BYTES`, `--device-size BYTES`, `--header FILE`; these do not resize the inner filesystem automatically |
| Recovery policy | `--resilience checksum\|journal\|none`, `--resilience-hash HASH`, `--hotzone-size BYTES` for applicable LUKS2 modes |
| Progress | `--progress-json`, `--progress-frequency SECONDS` |
| Legacy LUKS1 controls | `--block-size MiB`, `--use-directio`, `--use-fsync`, `--write-log`; preserve the required working files |

Restricting reencryption to a particular keyslot/token can remove other slots. During in-place encryption/decryption, parts of the device are plaintext. Header backups do not replace payload backups for reencryption recovery.

## General controls and neighboring formats

`--verbose` / `-v`, `--debug`, `--debug-json`, `--batch-mode` / `-q`, `--test-args`, `--help` / `-?`, `--usage`, `--version` / `-V`. Here **`-h` means hash**, unlike Lurker's `-h` help shortcut. `--disable-locks` and `--disable-blkid` bypass important normal protections; they are not routine performance settings.

Upstream cryptsetup also handles plain dm-crypt, loop-AES, TCRYPT/VeraCrypt, BitLocker and older CoreStorage FileVault2. Lurker's other-format selection is separate from LUKS. TCRYPT supports `open --type tcrypt`, `tcryptDump`, `--veracrypt`, `--veracrypt-pim`, `--veracrypt-query-pim`, `--tcrypt-hidden`, `--tcrypt-system`, `--tcrypt-backup` and hash search restriction. It cannot create/change VeraCrypt headers. Modern APFS encryption is not the older FileVault2 compatibility path.

LUKS2's upstream `luksFormat --hw-opal` combines hardware OPAL and software encryption; `--hw-opal-only` omits software encryption. `erase --hw-opal-factory-reset` concerns the entire drive. These capabilities are outside Lurker's approved integration scope.

There is no LUKS message/file signing or public-key certification action. Hardware/token credential mechanisms are not signatures on user files.

## Lurker boundary and DragonFly divergence

Lurker exposes create, mount, unmount, Linux slot inspection/addition/removal and AES/Serpent/Twofish selection. Low-level crypto policy stays hardcoded in `DIRECTIVES/LLM/ENCRYPTION.md` and `crates/lurker-core/src/workflow.rs`; this research changes no profile. Linux LUKS2 uses Argon2id; Linux LUKS1 uses PBKDF2/SHA-512. Its `--slot` spelling belongs to Lurker, not cryptsetup's `--key-slot`.

DragonFly uses a **1.1.2-derived** native cryptsetup implementation, not this 2.8.9 interface. Lurker's DragonFly LUKS1 profile uses XTS/plain64, 512-bit combined keys, PBKDF2/SHA-256 and 5000 ms calibration. Do not assume LUKS2, JSON dumps, tokens, Argon2 or modern reencryption commands are available there. Lurker Linux keyslot management does not establish corresponding DragonFly CLI functionality.

## Sources

The action-specific manuals and conditional common-option text were read from the upstream maintainer's v2.8.9 source. Local `--help` confirmed the installed version; it omits some detail present in action manuals (for example `token unassign`). Availability still depends on installed build, crypto library and kernel.

- Upstream project and manuals: https://gitlab.com/cryptsetup/cryptsetup
- Versioned manual directory: https://github.com/mbroz/cryptsetup/tree/v2.8.9/man
- Common option definitions: https://github.com/mbroz/cryptsetup/blob/v2.8.9/man/common_options.adoc
- Action inventory: https://github.com/mbroz/cryptsetup/blob/v2.8.9/man/cryptsetup.8.adoc
- Formatting: https://github.com/mbroz/cryptsetup/blob/v2.8.9/man/cryptsetup-luksFormat.8.adoc
- Slot enrollment: https://github.com/mbroz/cryptsetup/blob/v2.8.9/man/cryptsetup-luksAddKey.8.adoc
- Credential replacement: https://github.com/mbroz/cryptsetup/blob/v2.8.9/man/cryptsetup-luksChangeKey.8.adoc
- KDF conversion: https://github.com/mbroz/cryptsetup/blob/v2.8.9/man/cryptsetup-luksConvertKey.8.adoc
- Header format conversion: https://github.com/mbroz/cryptsetup/blob/v2.8.9/man/cryptsetup-convert.8.adoc
- Tokens: https://github.com/mbroz/cryptsetup/blob/v2.8.9/man/cryptsetup-token.8.adoc
- Reencryption: https://github.com/mbroz/cryptsetup/blob/v2.8.9/man/cryptsetup-reencrypt.8.adoc
- DragonFly implementation: https://gitweb.dragonflybsd.org/dragonfly.git/tree/HEAD:/sbin/cryptsetup
