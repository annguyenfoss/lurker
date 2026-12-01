# CryFS CLI reference — stable 1.x

Checked **2026-12-01** against upstream **1.0.3**, commit `5d0cc36785d93e12250696a3ffc928042f2e8d61`, the revision pinned by Lurker. This is an upstream capability reference, not a proposal to expose every option in Lurker. CryFS 2.x alpha has different arguments and is excluded.

## Cheatsheet

Examples are templates; none were executed during this research. `CIPHERDIR` holds ciphertext; `MOUNTPOINT` exposes plaintext.

```sh
cryfs --help
cryfs --version
cryfs --show-ciphers
cryfs CIPHERDIR MOUNTPOINT                 # Create if absent; otherwise unlock and mount
cryfs --foreground CIPHERDIR MOUNTPOINT    # Keep daemon in foreground
cryfs --cipher aes-256-gcm --blocksize 16384 CIPHERDIR MOUNTPOINT
cryfs --config /path/to/cryfs.config CIPHERDIR MOUNTPOINT
cryfs --unmount-idle 10 CIPHERDIR MOUNTPOINT
cryfs -o noatime CIPHERDIR MOUNTPOINT
cryfs-unmount MOUNTPOINT
cryfs-unmount --immediate MOUNTPOINT
```

There is no separate upstream `create`, `init`, `mount`, `passwd`, `add-key`, `dump`, `fsck`, `sign` or `verify-signature` subcommand in this version. The main command creates or opens storage based on the configuration it finds. Files are encrypted/decrypted through the mounted filesystem, rather than individual CLI file commands.

Sources: upstream parser [S1], manual [S2], unmount parser [S3].

## Actions and all public options

| Action / parameter | Effect and scope |
| --- | --- |
| `cryfs [OPTIONS] CIPHERDIR MOUNTPOINT` | Find `cryfs.config`, authenticate and mount; initialize a new vault when configuration is absent. A missing/moved config must not be treated as an intentional request to replace existing data. |
| `-h`, `--help` | Show syntax/options and environment controls. |
| `--version` | Display executable version. |
| `--show-ciphers` | Enumerate compiled supported cipher names; does not require vault paths. |
| `-c FILE`, `--config FILE` | Alternative configuration path; default `CIPHERDIR/cryfs.config`. This file contains encrypted data-key/configuration material and is required to recover the vault. |
| `--cipher NAME` | Select cipher for creation; when opening, require the stored cipher to match. Does not convert an existing vault. |
| `--blocksize BYTES` | Unsuffixed integer ciphertext block size for creation. Determines storage granularity, not key/hash size. Defaults to **16384** in the actual 1.0.3 source. |
| `-f`, `--foreground` | Unix foreground operation; Ctrl-C stops it. Without it, Unix normally backgrounds. Windows 1.0.3 always runs in foreground and warns that the flag has no effect. |
| `--unmount-idle MINUTES` | Numeric idle duration; parser accepts a floating-point number. The 1.x syntax is minutes, not `10m`/`1h` duration strings. |
| `--logfile FILE` | Logging destination; otherwise foreground stdout/background syslog. |
| `--create-missing-basedir` | Create absent ciphertext directory without the usual confirmation. |
| `--create-missing-mountpoint` | Create absent mountpoint without the usual confirmation. |
| `--allow-filesystem-upgrade` | Permit an old vault's format upgrade. May change compatibility with older clients. |
| `--allow-integrity-violations` | Permit continuation despite integrity/history failures; weakens rollback/manipulation protection. This is not a repair operation. |
| `--allow-replaced-filesystem` | Accept a different vault identity at a previously known base path; bypasses that replacement check. |
| `--missing-block-is-integrity-violation=true\|false` | Stored policy for treating absent ciphertext blocks as an integrity violation. Default false. Enabling it prevents normal use by multiple clients because authorized remote deletions cannot be distinguished from attack. |
| `-o OPTION`, `--fuse-option OPTION` | Pass mount options to the host FUSE implementation. Repeat for additional options; availability/meaning depends on that implementation. `allow_other` or `allow_root` expands plaintext access beyond the owner; these two options are mutually exclusive. |
| `-- [FUSE OPTIONS]` | Legacy FUSE passthrough retained with a deprecation warning in 1.0.3. Prefer `-o`. |
| `cryfs-unmount MOUNTPOINT` | Request normal unmount; may wait for users of the filesystem. Successful command output does not establish that teardown has finished. |
| `cryfs-unmount --immediate MOUNTPOINT` | Request immediate non-waiting unmount; can fail if users hold the filesystem. Not a force-discard switch. |
| `cryfs-unmount -h`, `--help`, `--version` | Help/version for the unmount executable. |

Coverage is the complete public argument set registered by the two 1.0.3 parsers [S1, S3]. Positional parser names `base-dir` and `mount-dir` are implementation details rather than additional user actions.

## Cryptographic parameters

### Cipher selection

The exact accepted names in the pinned cipher registry are [S4, S5]:

| Family | Accepted `--cipher` names | Content-key bits |
| --- | --- | --- |
| XChaCha20-Poly1305 | `xchacha20-poly1305` | 256 |
| AES | `aes-128-gcm`, `aes-256-gcm`, `aes-128-cfb`, `aes-256-cfb` | 128 / 256 as named |
| Twofish | `twofish-128-gcm`, `twofish-256-gcm`, `twofish-128-cfb`, `twofish-256-cfb` | 128 / 256 as named |
| Serpent | `serpent-128-gcm`, `serpent-256-gcm`, `serpent-128-cfb`, `serpent-256-cfb` | 128 / 256 as named |
| CAST-256 | `cast-256-gcm`, `cast-256-cfb` | 256 |
| MARS | `mars-128-gcm`, `mars-256-gcm`, `mars-448-gcm`, `mars-128-cfb`, `mars-256-cfb`, `mars-448-cfb` | 128 / 256 / 448 as named |

GCM and Poly1305 variants authenticate ciphertext. Upstream explicitly warns that the CFB choices do not ensure integrity. Listing an available cipher is not a recommendation to choose it.

**Upstream 1.0.3 default is `xchacha20-poly1305`, with 16384-byte blocks.** The bundled manpage still says AES-256-GCM / 32768 bytes; the actual `CryConfigConsole.h` defaults and parser are authoritative for this revision [S1, S6]. Lurker deliberately selects AES-256-GCM instead.

### Password KDF, keys and hashes

| Item | Upstream 1.0.3 behavior / tunability |
| --- | --- |
| Password wrapping | scrypt derives configuration-encryption keys. Configuration protects randomly generated vault data keys. |
| New-key default scrypt | `N=1048576` (`2^20`), `r=4`, `p=8`, random 32-byte salt. CLI entry point passes `SCrypt::DefaultSettings` [S7, S8]. |
| Existing vault KDF | Reads serialized N/r/p/salt from stored parameters rather than replacing them with new defaults [S9]. |
| KDF selection / costs | No public 1.0.3 `--scrypt-*`, PBKDF/hash selector, iteration, memory, parallelism or salt flag. Source-level constructors are not CLI options. |
| Cipher key size | Encoded by cipher name; no independent `--key-size` flag. |
| Hash output length | No configurable CLI hash or digest-length parameter. A block size is measured in bytes of storage; cipher suffixes such as `256` describe key bits. |
| Keyfiles / recipients | No keyfile/recipient/public-key/secret-key CLI action in the pinned parser. Password input can come from the terminal or stdin in noninteractive mode. |
| Signing | No signing, signature verification, certificate issuance or key certification. |

Source-level scrypt parameters can impose substantial mounting resource/time costs. They are independent of the filesystem's ordinary mounted-I/O cipher/block parameters.

## Credentials, environment and lifecycle

| Environment | Meaning |
| --- | --- |
| `CRYFS_FRONTEND=noninteractive` | Use supplied/default settings without interactive option questions; read the password once, without creation confirmation. Supply it through a private input channel, not argv. |
| `CRYFS_NO_UPDATE_CHECK=true` | Disable optional network version/security-update checks. |
| `CRYFS_LOCAL_STATE_DIR=PATH` | Set local client identity/integrity-history location; default `$HOME/.cryfs`. Preserve its relationship to the vault; deleting it discards history used for rollback/replacement checks. |

Password change is **not implemented** as a public stable 1.0.3 CLI command. Upstream documents migration to a fresh vault with a new password. Merely rewrapping the same data key would not revoke an old password/configuration copy [S2]. There is no separate keyslot system or exposed full data-key rotation command.

Do not import obsolete `--extpass` examples into this reference: that option is absent from the pinned 1.0.3 parser. No recovery/fsck executable is supplied by the inspected main/unmount CLI surface. Copying a live vault between clients and suppressing integrity checks is not an equivalent recovery guarantee.

## Relationship to Lurker

Lurker exposes `create`, `mount` and `unmount` for `--type cryfs`, with a password and a fixed **AES-256-GCM / 16384-byte / upstream scrypt** profile. Generic size, alternate cipher, keyfile and destructive replacement options are rejected. Initialization uses a private temporary mount and publication; normal mounts use a supervised foreground engine.

Lurker sets noninteractive/no-update-check environment controls. Its own session supervision and native mount ownership are additional integration behavior, not upstream CLI features. FreeBSD builds the pinned engine without source patches; Linux, macOS, NetBSD, OpenBSD and DragonFly select integration patches. These change platform/lifecycle/persistence behavior and do not add user-selectable crypto controls. See local `scripts/build-folder-backends.py`, `native/folder/cryfs/README.md`, `crates/lurker-core/src/folder.rs`, `folder_supervisor.rs` and `folder/dragonfly.rs`.

## Primary sources

All source paths below are pinned to the inspected 1.0.3 commit. Manual omissions/default conflicts are resolved against parser/implementation source. This was documentation/source research; no vault creation, mounting, unmounting, credential operation or native lifecycle test was performed.

- S1 — Main argument parser: https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/src/cryfs-cli/program_options/Parser.cpp
- S2 — Upstream manual, including passphrase limitations: https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/doc/man/cryfs.1
- S3 — Unmount parser, including the manual's omitted `--immediate`: https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/src/cryfs-unmount/program_options/Parser.cpp
- S4 — Cipher registry: https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/src/cryfs/impl/config/CryCipher.cpp
- S5 — Exact cipher names/key sizes: https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/src/cpp-utils/crypto/symmetric/ciphers.h
- S6 — Actual defaults: https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/src/cryfs/impl/config/CryConfigConsole.h
- S7 — Default scrypt settings: https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/src/cpp-utils/crypto/kdf/Scrypt.h
- S8 — CLI's scrypt selection: https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/src/cryfs-cli/main.cpp
- S9 — Stored KDF parameters: https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/src/cpp-utils/crypto/kdf/SCryptParameters.cpp
- S10 — Unmount completion messages: https://github.com/cryfs/cryfs/blob/5d0cc36785d93e12250696a3ffc928042f2e8d61/src/cryfs-unmount/Cli.cpp
