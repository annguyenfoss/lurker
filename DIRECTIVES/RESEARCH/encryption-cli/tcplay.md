# tcplay — TrueCrypt/VeraCrypt on DragonFly

Research checked **2026-12-01**. Scope: DragonFly's `tcplay(8)` command and
`libtcplay` at commit `ede102cd94449fe52fa9da25631d9f15af6d62ef`, the source
revision pinned by Lurker. The separate `bwalex/tc-play` project publishes a
`v3.3` source release; do not assume its executable, a current DragonFly base
executable, and Lurker's private wrapper have identical interfaces. This is
source/manual research; no volume operations were executed.

## Cheatsheet

`DEVICE` means a block device or an image already attached to a native virtual
disk. tcplay creates encrypted headers/mappings; it does not create an ordinary
image file, format the inner filesystem, or mount that filesystem.

```text
tcplay
├── --create --device DEVICE
│   ├── --cipher CIPHER
│   ├── --pbkdf-prf PRF
│   ├── --keyfile FILE                         Repeatable
│   └── --hidden [--cipher-hidden CIPHER]
│                 [--pbkdf-prf-hidden PRF] [--keyfile-hidden FILE]
├── --info --device DEVICE                    Authenticate and inspect header
├── --map NAME --device DEVICE                Expose decrypted device
│   ├── --keyfile FILE [--prompt-passphrase]
│   ├── --protect-hidden [--keyfile-hidden FILE]
│   ├── --use-backup | --use-hdr-file FILE
│   └── --allow-trim
├── --info-mapped NAME                        Inspect an existing mapping
├── --unmap NAME                              Remove mapping/cascade mappings
├── --modify --device DEVICE                  Rewrap header credentials
│   ├── --new-keyfile FILE                    Repeatable
│   ├── --new-pbkdf-prf PRF
│   ├── --save-hdr-backup FILE                Write modified header to file
│   └── --restore-from-backup-hdr              Restore on-device backup header
├── --cipher help                            List supported cipher chains
├── --pbkdf-prf help                          List supported PRFs
├── --help
└── --version
```

Creation and header modification change storage. Unmount the inner filesystem
before unmapping. Choose an existing mapping by name for `--info-mapped` and
`--unmap`; those actions do not require `--device`, despite the manual's overly
broad common-option wording.

## Actions and effects

| Action | Short form | Parameters and effect |
| --- | --- | --- |
| `--create` | `-c` | `--device DEVICE`; initializes an outer header and optionally a hidden volume. Device size supplies outer size; hidden size is prompted. Default creation erases the device first. |
| `--info` | `-i` | `--device DEVICE`; authenticates and reports header/volume information without creating a mapping. |
| `--map NAME` | `-m NAME` | `--device DEVICE`; authenticates and creates native device-mapper exposure. Filesystem mounting is separate. |
| `--info-mapped NAME` | `-j NAME` | Reports the live mapping. The original PBKDF PRF and header key CRC cannot be reconstructed from this mapping. |
| `--unmap NAME` | `-u NAME` | Removes the mapping and associated cipher-cascade mappings; dependent filesystem/partition mappings must be closed first. |
| `--modify` | — | Authenticates the old header and prompts for new credentials, optionally changing PRF. Rewraps existing master keys; it does not reencrypt payload data or change its cipher. |
| `--help` | `-h` | Displays usage. |
| `--version` | `-v` | Displays the built command's version. |

Exactly one action is selected. There is no LUKS-style keyslot list, independent
add-key operation, filesystem check, volume signing or certificate-management
action in this parser.

## Parameter reference

### Devices, credentials and interaction

| Parameter | Applies to | Meaning |
| --- | --- | --- |
| `-d`, `--device DEVICE` | Create/info/map/modify | Existing backing device. |
| `-k`, `--keyfile FILE` | Credential-consuming actions | Adds keyfile material to authentication; repeatable. With info/map, keyfile-only unlock is attempted before prompting unless `-p` is present. |
| `-f`, `--keyfile-hidden FILE` | Hidden creation or outer hidden protection | Repeatable keyfiles for the hidden credential. To unlock the hidden volume itself, supply its credential through ordinary `--keyfile` instead. |
| `-p`, `--prompt-passphrase` | Info/map | Ask immediately even with keyfiles; useful when both password and keyfile are required. |
| `-q`, `--batch-mode` | Parser-wide | Disables interactive behavior; this is not a password-from-stdin flag. The CLI has no `--password` argument. The library API accepts credentials separately. |
| `--no-retries` | Parser-wide | Sets credential attempts to one. Present in source even though absent from the manual's synopsis. |

The pinned library defines a 64-byte password limit. Preserve the distinction
between a byte limit and a Unicode-character count. Its manual describes up to
256 keyfiles, using at most the first 1 MiB of each. The private Lurker wrapper
deliberately uses only one credential, with stricter validation below.

### Creation and cryptographic selection

| Parameter | Meaning |
| --- | --- |
| `-b`, `--cipher CIPHER` | Selects an allowed single cipher or comma-separated cascade. `help` lists accepted chains. |
| `-a`, `--pbkdf-prf PRF` | Selects a compiled PBKDF2 profile, including its iteration count and TrueCrypt/VeraCrypt header family. `help` lists profiles. |
| `-g`, `--hidden` | Creates a hidden volume inside the outer volume; prompts for its size and credential. |
| `-y`, `--cipher-hidden CIPHER` | Hidden-volume cipher/cascade; defaults to outer selection. |
| `-x`, `--pbkdf-prf-hidden PRF` | Hidden-volume PBKDF profile; defaults to outer selection. |
| `-z`, `--insecure-erase` | Skips initial whole-device erase. This flag does not encrypt existing plaintext in place. |
| `-w`, `--weak-keys` | Historical entropy-source switch, selecting `urandom` instead of the source used by default. For header modification it changes fresh salt generation, retaining master keys. The upstream help labels it a testing option. |

Supported cipher strings in the pinned library:

```text
AES-256-XTS
TWOFISH-256-XTS
SERPENT-256-XTS
AES-256-XTS,TWOFISH-256-XTS,SERPENT-256-XTS
SERPENT-256-XTS,TWOFISH-256-XTS,AES-256-XTS
TWOFISH-256-XTS,AES-256-XTS
AES-256-XTS,SERPENT-256-XTS
SERPENT-256-XTS,TWOFISH-256-XTS
```

Each XTS layer consumes **64 bytes / 512 bits of combined key material**, split
into two 256-bit keys. The `256` in the algorithm name describes each component
key. It is not a `--key-size` setting; there is no arbitrary key-length or mode
selector here.

| PRF selector | Ordinary-volume iterations | System-profile iterations, where compiled |
| --- | ---: | ---: |
| `RIPEMD160` | 2,000 | 1,000 |
| `SHA512` | 1,000 | — |
| `whirlpool` | 1,000 | — |
| `RIPEMD160-VC` | 655,331 | 327,661 |
| `SHA512-VC` | 500,000 | — |
| `whirlpool-VC` | 500,000 | — |
| `SHA256-VC` | 500,000 | 200,000 |

The default compiled profile is `SHA512-VC`. Names ending in `-VC` select
VeraCrypt headers; other profiles select legacy TrueCrypt headers. Changing
between those families through header modification changes header format/KDF
metadata, not the payload cipher.

Hash choice selects the HMAC hash used by PBKDF2. Digest length follows that
algorithm; there is no separate hash-size, salt-size, iteration-count, PIM,
Argon2 or arbitrary sector-size CLI parameter in this pinned parser. A volume
supported by modern VeraCrypt is therefore not automatically supported here.

### Opening special volumes and controlling mappings

| Parameter | Applies to | Meaning |
| --- | --- | --- |
| `-e`, `--protect-hidden` | Info/map | Authenticates both outer and hidden credentials, limiting outer exposure to protect the hidden region. |
| `-s`, `--system-encryption DEVICE` | Info/map/modify | Parent physical disk for a system-encrypted partition specified by `--device`. |
| `--fde` | Special full-disk handling | Accesses the legacy full-disk layout. `--device` identifies the disk, not an individual partition. Do not combine with `--system-encryption`. |
| `--use-backup` | Info/map/modify | Reads the backup header at the end of the device instead of the primary. Parser disallows combining it with system-encryption/FDE flags. |
| `--use-hdr-file FILE` | Info/map/modify | Supplies an external ordinary header. |
| `--use-hidden-hdr-file FILE` | Info/map/modify | Supplies an external hidden header. |
| `-t`, `--allow-trim` | Map | Allows discard propagation; exposes allocation/discard patterns to the underlying storage. |

No user-selectable read-only mapping flag exists in this parser. Native
device-mapper behavior must be assessed independently of modern Linux tcplay
or VeraCrypt flags. `SIGINFO` or `SIGUSR1` requests progress for long-running
creation/entropy operations.

### Header changes and recovery

| Parameter with `--modify` | Meaning |
| --- | --- |
| `--new-keyfile FILE` | Replacement credential's keyfiles, repeatable. Old keyfiles are supplied with `--keyfile`; they are not automatically retained as new ones. |
| `--new-pbkdf-prf PRF` | Rewraps the existing master key under a new compiled PBKDF profile. Omission retains the authenticated profile. |
| `--save-hdr-backup FILE` | Writes the newly encrypted header to a file instead of replacing on-device headers. The usage synopsis incorrectly calls this `--save-hdr-to-file`; the actual accepted option is `--save-hdr-backup`. |
| `--restore-from-backup-hdr` | Uses the on-device backup to restore headers without changing password/keyfiles/PRF. Incompatible with new-keyfile/new-PRF selections. This flag is not the external-file restore operation. |

For recovery from an external file, `--use-hdr-file` selects that source for
`--modify`; consult the exact build before modifying either copy. Old backups
can still unlock the retained payload key with old credentials. This format
does not provide independent revocable LUKS keyslots.

## Lurker's private interface

Lurker builds patched `libtcplay` plus `native/dragonfly-tcplay/wrapper.c` as
**`lurker-tcplay`**, not the stock `tcplay` CLI above. Its accepted calls are:

```text
lurker-tcplay protocol
lurker-tcplay physical-protocol
lurker-tcplay create-header DEVICE password|keyfile CIPHER
lurker-tcplay map DEVICE password|keyfile MAPPER_NAME MAPPER_UUID
```

- Credentials arrive through an inherited stdin pipe, with no secret in argv.
  Passwords are nonempty, at most 64 bytes and contain no NUL. Keyfile-only
  authentication uses an empty password and one binary input stream.
- Creation selects only `AES-256-XTS`, `SERPENT-256-XTS`, or `TWOFISH-256-XTS`.
  It fixes `SHA512-VC`, 500,000 iterations/PIM 0 and 512-byte sectors.
- Mapping checks normal-volume geometry and the fixed header profile, rejects
  hidden volumes/cascades, and binds checked device identity. Only the
  restricted `lurker_vc_` mapping and `LURKER-VERACRYPT-` UUID namespaces are
  accepted. A normal vnode or verified physical data partition is required.
- Core owns initialization, filesystem format/mount/unmount and mapper teardown.
  The private wrapper supplies no header-change, header-backup or keyslot CLI.
- `protocol` reports `lurker-tcplay 2`; physical-device negotiation reports
  `lurker-tcplay physical 1`. These are internal protocol versions, not the
  upstream tcplay release number.

DragonFly LUKS1 is a **separate cryptsetup route**, not a tcplay action. Its
1.1.2-derived tool has different options from current Linux cryptsetup; see
`cryptsetup.md` and `DIRECTIVES/LLM/ENCRYPTION.md` for the corresponding scope.

## Sources

- DragonFly online manual: https://man.dragonflybsd.org/?command=tcplay&section=8
- Pinned parser, including actual long-option spellings: https://github.com/DragonFlyBSD/DragonFlyBSD/blob/ede102cd94449fe52fa9da25631d9f15af6d62ef/sbin/tcplay/main.c
- Pinned manual: https://github.com/DragonFlyBSD/DragonFlyBSD/blob/ede102cd94449fe52fa9da25631d9f15af6d62ef/sbin/tcplay/tcplay.8
- Pinned algorithms, default profile and iteration tables: https://github.com/DragonFlyBSD/DragonFlyBSD/blob/ede102cd94449fe52fa9da25631d9f15af6d62ef/lib/libtcplay/tcplay.c
- Pinned library constants and structure definitions: https://github.com/DragonFlyBSD/DragonFlyBSD/blob/ede102cd94449fe52fa9da25631d9f15af6d62ef/lib/libtcplay/tcplay.h
- Separate upstream project/release scope: https://github.com/bwalex/tc-play
- Separate upstream v3.3 manual: https://github.com/bwalex/tc-play/blob/v3.3/tcplay.8
- Lurker source: `native/dragonfly-tcplay/{sources.json,wrapper.c,lurker.patch}`,
  `scripts/build-dragonfly-tcplay.py`, `DIRECTIVES/LLM/ENCRYPTION.md`.
