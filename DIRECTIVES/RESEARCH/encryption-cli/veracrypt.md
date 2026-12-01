# VeraCrypt CLI reference

Checked **2026-12-01**. Scope: upstream **1.26.31**, release published 2026-11-02, and its Unix/Windows interfaces. Lurker pins source revision `7afc449f2bc69366e8b67b82ad66201325d318c3`. This is upstream capability research, not a proposal to expose every feature in Lurker. Commands below are examples, not executed storage tests.

## Cheatsheet — Unix

Place `-t` first to select terminal mode. Most actions prompt for omitted credentials/options. `VOLUME` means a container file or device. `MOUNTED` can identify a mounted volume by its source path, mount directory, or `--slot N`.

```text
veracrypt -t --help
veracrypt -t --version
veracrypt -t --create VOLUME --size 4G --encryption AES --hash SHA-512 --volume-type normal
veracrypt -t VOLUME MOUNTPOINT
veracrypt -t --mount VOLUME
veracrypt -t --list --verbose
veracrypt -t --volume-properties MOUNTED
veracrypt -t --unmount MOUNTED
veracrypt -t --change VOLUME
veracrypt -t --backup-headers VOLUME
veracrypt -t --restore-headers VOLUME
veracrypt -t --create-keyfile KEYFILE
veracrypt -t --test
```

Creation overwrites the selected target. Header restoration changes recovery metadata. An unqualified `--unmount` affects **all** mounted VeraCrypt volumes. Use an explicit target for scoped operations. Sources: [U], [C].

## Actions

| Action | Purpose and relevant parameters |
| --- | --- |
| `-c`, `--create [VOLUME]` | Create normal/hidden file or device volume; `--size`, `--volume-type`, `--encryption`, `--hash`, `--filesystem`, credential options, `--random-source`, `--quick` |
| `--mount [VOLUME]`, or positional `VOLUME [MOUNTPOINT]` | Open volume and normally mount its filesystem; credential, hidden-protection, filesystem and mount options |
| `-u`, `--unmount [MOUNTED]` | Close selected mount, or all mounts if omitted; `--slot`, optionally `--force` |
| `-d`, `--dismount [MOUNTED]` | Deprecated alias for unmount in 1.26.31 |
| `--emergency-unmount` | Linux recovery cleanup after ordinary unmount fails; distinct from normal close, present in the pinned parser |
| `-l`, `--list [MOUNTED]` | Inspect mounted volumes; `--verbose` adds information |
| `--volume-properties [MOUNTED]` | Inspect an unlocked volume's properties; not an unauthenticated LUKS-style header dump |
| `-C`, `--change [VOLUME]` | Replace password/keyfiles/PIM/header KDF; current credential options and `--new-password`, `--new-keyfiles`, `--new-pim`, `--new-hash` |
| `--backup-headers [VOLUME]` | Interactive external header backup |
| `--restore-headers [VOLUME]` | Restore from internal backup or external backup; prompts for recovery choices |
| `--create-keyfile [FILE]` | Generate random keyfile; optionally choose random source/hash |
| `--auto-mount=devices,favorites` | Discover and mount device volumes, saved favorites, or both |
| `--list-token-keyfiles` | Enumerate token keyfiles; separate `--list-securitytoken-keyfiles` and `--list-emvtoken-keyfiles` narrow the class |
| `--import-token-keyfiles`, `--export-token-keyfile`, `--delete-token-keyfiles` | Manage keyfile objects on supported tokens; `--token-lib` chooses PKCS #11 provider |
| `--load-preferences`, `--save-preferences` | Load defaults before processing options, or save preferences |
| `--test`, `--version`, `-h`/`--help` | Algorithm self-tests, version and local command reference |

The parser generally accepts one main command at a time. Token-management operations are not OpenPGP key generation or signing. Sources: [U], [C].

## Cryptographic parameters

| Parameter | Upstream selection and limits |
| --- | --- |
| `--encryption NAME` | Creation cipher/cascade; not a method of converting an existing volume's data cipher |
| `--hash NAME` | Header KDF selection for create/open/change; also selects the RNG mixing hash where applicable |
| `--new-hash NAME` | Replacement header KDF during `--change` |
| `--pim N`, `--new-pim N` | Header KDF cost selector; `0` means default, not zero iterations |
| `--random-source FILE` | Additional randomness input for creation/key operations |
| `--volume-type normal\|hidden` | On-disk volume layout; hidden-volume creation has its own workflow |

### Cipher, mode and key sizes

Single ciphers: **AES, Serpent, Twofish, Camellia, Kuznyechik**. Unix cascade names:

```text
AES-Twofish                 AES-Twofish-Serpent
Camellia-Kuznyechik          Camellia-Serpent
Kuznyechik-AES               Kuznyechik-Serpent-Camellia
Kuznyechik-Twofish           Serpent-AES
Serpent-Twofish-AES          Twofish-Serpent
```

VeraCrypt fixes the data mode to **XTS**. Each cipher has a 256-bit primary key and a separate 256-bit XTS secondary key. A single-cipher XTS setup therefore uses 512 bits of key material; this does not mean a 512-bit AES primitive. Cascades use separate key pairs per cipher. There is no generic Unix `--key-size`, cipher-mode selector or block-size selector. Source: [E], [A].

### Header KDF and hash sizes

PBKDF2-HMAC choices: **SHA-512, SHA-256, BLAKE2s-256, Whirlpool, Streebog**. Their digest lengths belong to the algorithms; there is no independent `--hash-size` option. Digest length and payload cipher key length are separate concepts.

**Argon2id is also supported by 1.26.31.** The Unix parser recognizes its KDF name `Argon2` and alias `Argon2id`; BLAKE2b-512 is associated with Argon2id, not another PBKDF2 choice. Use the KDF name rather than assuming that every hash name means PBKDF2. Sources: [H], [K].

For non-system PBKDF2 volumes, a positive PIM gives `15000 + 1000 × PIM` iterations. PIM `0` uses the default 500000. Argon2id PIM controls both memory and time, with fixed parallelism 1:

- Positive PIM `p`: memory `min(64 + 32 × (p − 1), 1024)` MiB.
- Time: `3 + floor((p − 1)/3)` for `p ≤ 31`; `13 + p − 31` for `p > 31`.
- Default/PIM `0`: 416 MiB, 6 iterations, equivalent to PIM 12.

These are upstream non-system profiles. Windows boot encryption has separate PBKDF2 rules. Raw memory/time/parallelism switches are not exposed by the Unix CLI. Source: [P].

## Credential and hidden-volume parameters

| Parameters | Meaning |
| --- | --- |
| `-p`, `--password PASSWORD` | Current password; an empty string permits keyfile-only authentication |
| `--stdin --non-interactive` | Read current password from first stdin line; text mode required; mutually exclusive with `--password` |
| `-k`, `--keyfiles LIST` | Comma-separated keyfiles/directories; directories are nonrecursive; escape a filename comma as `,,`; `-k ""` disables keyfile prompts |
| `--new-password`, `--new-keyfiles`, `--new-pim`, `--new-hash` | New values for credential/header-KDF change; not new independent unlock slots |
| `--legacy-password-maxlength` | Apply the old 64 UTF-8-byte password limit |
| `--protect-hidden=yes\|no` | When opening an outer volume, protect the hidden region against writes |
| `--protection-password`, `--protection-keyfiles`, `--protection-pim`, `--protection-hash` | Authenticate the hidden volume whose area must be protected |
| `--token-lib PATH`, `--token-pin PIN` | PKCS #11 library and token authentication |

Upstream permits password plus one or more keyfiles. These form a **combined required credential**, not independent LUKS-like alternatives. Keyfiles can reference `token://slot/N/file/NAME` and supported EMV tokens through `emv://slot/N`. A header backup preserves the master-key access encoded by that header; restoring an older header can restore old credentials. Sources: [U], [B].

For upstream hidden creation, first create a fully initialized outer volume without a filesystem, then create the hidden volume, then mount the outer volume with hidden protection before formatting/filling the outer filesystem. Do not quick-format the outer volume. Mounting the outer volume without protection can overwrite the hidden data. Sources: [U], [V].

## Filesystem, mount and process parameters

| Parameters | Meaning |
| --- | --- |
| `--size BYTES[K\|KiB\|M\|MiB\|G\|GiB\|T\|TiB]`, `--size=max` | New volume size; device workflows may determine size from the device |
| `--filesystem TYPE`, `--filesystem=none` | Create/mount filesystem; `none` leaves the decrypted virtual device without a filesystem mount |
| `--fs-options OPTIONS` | Pass filesystem mount options to the OS; unavailable on macOS |
| `-m`, `--mount-options LIST` | `ro`/`readonly`, `headerbak`, `nokernelcrypto`, `system`, `ts`/`timestamp`; Linux also `kernelntfs` |
| `--filesystem=ntfs3`, `--filesystem=kernel-ntfs` | Linux mount-only native NTFS driver selection; creation uses `NTFS` |
| `--slot N` | Mounted-volume slot selection |
| `--quick` | Skip full initialization for new normal volumes; allocation and confidentiality implications differ from full initialization |
| `-f`, `--force` | Action-dependent overwrite/shared mount/forced close; not a generic safe retry |
| `--no-size-check` | Skip file size versus free-space check |
| `--allow-insecure-mount` | Permit mount directory found in the caller's `PATH` |
| `--background-task`, `--explore` | Start background task/open file manager |
| `--non-interactive`, `--display-password`, `-v`/`--verbose` | Prompt/output behavior |
| `--allow-screencapture` | macOS window capture behavior |
| `--use-dummy-sudo-password` | Linux/FreeBSD authorization-cache detection |

Creation filesystem support depends on OS and installed formatters. Upstream Unix examples include FAT, Ext2/3/4, NTFS, exFAT and Btrfs on Linux; FAT, HFS-family, exFAT and APFS on macOS; BSD builds have their own formatter branches. This is independent of Lurker's additional formatter/driver routes. For device write protection upstream uses `--mount-options=ro`; merely passing a read-only filesystem option does not necessarily prevent journal replay. Sources: [U], [C].

Unix password stdin is locale-decoded then converted to UTF-8. Avoid passwords/PINs in command-line arguments because process listings/history may expose them. Sources: [U], [C].

## Windows differences

Windows uses slash switches and two entry points; Unix flags do not transfer directly. Windows support in Lurker remains planned.

| Entry point | Action/options |
| --- | --- |
| `VeraCrypt.exe` | Mount `/v VOLUME /l LETTER /q`; auto mount `/a [devices\|favorites]`; unmount `/u [LETTER]` (`/d` deprecated); cancel active mount `/cancelmount`; clear cached credentials `/w` |
| Mount credentials | `/p`, `/pim`, repeated `/k`, `/hash`; `/tryemptypass`; `/tokenlib`, `/tokenpin` |
| Mount behavior | Repeated `/m` for `ro`, `rm`, `ts`, `sm`, `bk`, `recovery`, `noattach`, `label=...`; `/f` forces close/shared mount |
| Cache/UI/process | `/c [y\|n\|p\|f]`, `/h [y\|n]`, `/q [background\|preferences]`, `/s`, `/e`, `/b`, `/nowaitdlg`, `/secureDesktop`, `/protectMemory`, `/protectScreen`, `/DisableDeviceUpdate`, `/signalExit`, `/help` |
| `VeraCrypt Format.exe` | `/create FILE /size SIZE /encryption NAME /hash NAME /filesystem TYPE`; `/p`, repeated `/k`, `/tokenlib`, `/tokenpin`; `/dynamic`, `/quick`, `/force`, `/silent`, `/nosizecheck`, `/FastCreateFile`; `/noisocheck` relates to Rescue Disk checks |

Windows cascade spellings use nesting such as `AES(Twofish(Serpent))`, rather than the Unix hyphenated form. `/hash argon2` or `/hash argon2id` selects Argon2id. Windows creation filesystem choices include None/FAT/NTFS/ExFAT/ReFS. Its documented slash interface does not provide direct counterparts for every Unix header/credential-change action. `/FastCreateFile` and recovery options have special risks; they are not equivalent to normal full initialization or verified-header mounting. Source: [W].

## Signing and public-key operations

VeraCrypt provides no message signing, detached signature verification, public-key encryption or certificate/key-signing CLI. Token objects here contain **keyfile bytes**, not a public-key recipient/signature infrastructure. Sources: [U], [W].

## Lurker boundary

Lurker exposes create/mount/unmount for normal VeraCrypt volumes and selects **AES, Serpent or Twofish**, fixed **SHA-512**, **PIM 0**, and **password or one binary keyfile**. It intentionally does not expose cascades, hidden volumes, adjustable KDF/hash/PIM, combined password-and-keyfile authentication or upstream maintenance actions.

Linux privileged mounting uses `cryptsetup --type tcrypt --veracrypt`; creation and other native routes use private engines with restricted integration contracts. Therefore this upstream command catalog is not a promise that Lurker's private helper binaries accept these flags. DragonFly uses its own pinned tcplay wrapper, covered separately. Local evidence: `DIRECTIVES/LLM/ENCRYPTION.md`, `crates/lurker-core/src/workflow.rs`, `native/bsd-veracrypt/README.md`.

## Sources

- [R] Release metadata: https://api.github.com/repos/veracrypt/VeraCrypt/releases/latest
- [U] Upstream Unix manual: https://veracrypt.io/en/Command%20Line%20Usage%20for%20Unix.html
- [C] Pinned Unix argument parser: https://github.com/veracrypt/VeraCrypt/blob/7afc449f2bc69366e8b67b82ad66201325d318c3/src/Main/CommandLineInterface.cpp
- [E] Cipher/mode table: https://veracrypt.io/en/Encryption%20Algorithms.html
- [A] Pinned cipher registry: https://github.com/veracrypt/VeraCrypt/blob/7afc449f2bc69366e8b67b82ad66201325d318c3/src/Volume/EncryptionAlgorithm.cpp
- [H] Hash/KDF distinction: https://veracrypt.io/en/Hash%20Algorithms.html
- [K] Pinned KDF registry: https://github.com/veracrypt/VeraCrypt/blob/7afc449f2bc69366e8b67b82ad66201325d318c3/src/Volume/Pkcs5Kdf.cpp
- [P] KDF costs/PIM: https://veracrypt.io/en/Personal%20Iterations%20Multiplier%20%28PIM%29.html
- [B] Header recovery: https://veracrypt.io/en/Program%20Menu.html
- [V] Hidden protection: https://veracrypt.io/en/Protection%20of%20Hidden%20Volumes.html
- [W] Pinned Windows manual: https://github.com/veracrypt/VeraCrypt/blob/7afc449f2bc69366e8b67b82ad66201325d318c3/doc/html/en/Command%20Line%20Usage%20for%20Windows.html
