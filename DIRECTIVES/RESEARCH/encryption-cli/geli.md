# GELI — FreeBSD `geli` / `geom eli`

Checked **2026-12-01** against FreeBSD **releng/15.0** manual and implementation. This is an upstream CLI reference, not a change to Lurker's supported parameters. No storage commands below were executed. GELI encrypts GEOM block providers; creating a filesystem and mounting it are separate operations.

## Cheatsheet

`PROVIDER` means an explicitly selected disposable or existing encrypted provider, not a literal disk to copy blindly. `geli ACTION` and `geom eli ACTION` select the same GEOM class.

```text
geli
├── init [-bdgPRTv] [-a AUTH] [-B BACKUP] [-e CIPHER]
│        [-i ITERATIONS] [-J PASSFILE] [-K KEYFILE]
│        [-l KEYBITS] [-s SECTOR_BYTES] [-V METADATA_VERSION] PROVIDER ...
├── label ...                         Alias for init
├── attach [-Cdprv] [-n 0|1] [-j PASSFILE] [-k KEYFILE] PROVIDER ...
├── detach [-fl] PROVIDER ...
├── stop ...                          Alias for detach
├── onetime [-dRT] [-a AUTH] [-e CIPHER] [-l KEYBITS] [-s SECTOR_BYTES] PROVIDER
├── configure [-bBdDgGrRtT] PROVIDER ...
├── setkey [-pPv] [-i ITERATIONS] [-j OLD_PASSFILE] [-J NEW_PASSFILE]
│          [-k OLD_KEYFILE] [-K NEW_KEYFILE] [-n 0|1] PROVIDER
├── delkey [-afv] [-n 0|1] PROVIDER
├── kill [-av] [PROVIDER ...]
├── backup [-v] PROVIDER FILE
├── restore [-fv] FILE PROVIDER
├── suspend [-v] (-a | PROVIDER ...)
├── resume [-pv] [-j PASSFILE] [-k KEYFILE] PROVIDER
├── resize [-v] -s OLD_PROVIDER_BYTES PROVIDER
├── version [PROVIDER ...]
├── clear [-v] PROVIDER ...
├── dump [-v] PROVIDER ...
├── list [-a] [NAME ...]
├── status [-ags] [NAME ...]
├── load [-v]
├── unload [-v]
└── help
```

Examples of command shapes, with passwords prompted interactively:

```sh
geli init -e AES-XTS -l 256 -i 600000 -s 4096 PROVIDER
geli attach PROVIDER
geli dump PROVIDER
geli backup PROVIDER metadata.backup
geli setkey -n 1 PROVIDER
geli detach PROVIDER
```

`init` changes persistent metadata. `setkey`, `delkey`, `clear`, `restore`, `kill` and resizing also modify storage or credentials. An ordinary close unmounts the filesystem before `detach`.

## Actions and important distinctions

| Action | Purpose and parameter behavior |
| --- | --- |
| `init` / `label` | Generate a new random master key and write metadata in the provider's final sector. Initialize slot 0. `-B FILE` selects the automatic metadata backup destination; default `/var/backups/<prov>.eli`; `-B none` disables it. `PROV` in the filename expands per provider. Multiple providers receive the same supplied credentials but independently generated salts. |
| `attach` | Unlock metadata and expose `PROVIDER.eli`. `-C` verifies credentials without attaching. `-n 0\|1` restricts which encrypted master-key copy is tried; otherwise try both. `-r` creates a read-only provider. `-d` enables detach on last close after a writable open. |
| `detach` / `stop` | Remove the decrypted provider and clear its keys from memory. `-l` defers detach until the last close, including read-only consumers. `-f` forces detach even when open. |
| `onetime` | Attach using an ephemeral random master key, with no persistent unlock credential. Useful for swap or temporary storage. Its `-d` auto-close option can detach during filesystem creation, so it is unsuitable for that temporary-filesystem flow. |
| `configure` | Toggle persistent flags, not cipher/KDF/key size. `-b`/`-B`: boot attach on/off; `-d`/`-D`: echo passphrase length at boot on/off; `-g`/`-G`: encrypted-root boot support on/off; `-r`/`-R`: automatic expansion on/off; `-t`/`-T`: TRIM passthrough on/off. |
| `setkey` | Add or replace a slot's encrypted copy of the existing master key. It does not re-encrypt payload sectors. `-n` chooses slot 0 or 1. An attached provider supplies the master key from memory, so existing credentials are unnecessary. A detached provider or metadata backup requires a valid old credential. Without `-n`, change the slot used for attach or the first successfully decrypted slot. |
| `delkey` | Overwrite the selected slot. `-f` permits deleting the last copy; `-a` destroys both without requiring `-f`. A currently attached provider remains attached and can still be rescued with `setkey` while its master key is in memory. Detached-provider/backup use requires `-n`. |
| `kill` | Destroy all stored master-key copies and force detach. `-a` affects every attached GELI provider. Read-only attached providers are detached without rewriting their metadata. A usable metadata backup can still restore access. |
| `backup` / `restore` | Copy/restore GELI metadata, not payload data. Restore rejects a size mismatch unless `-f`. Use `resize`, rather than backup/restore relocation, for a grown provider. Old backups preserve old encrypted master-key copies and can undo a later credential revocation. |
| `suspend` / `resume` | Suspend drains in-flight I/O, clears GELI keys and blocks further I/O; resume authenticates and reloads them. Not available for `onetime`. Filesystem caches may still hold plaintext. Resume's executable and credential files must remain accessible outside the suspended provider. |
| `resize` | Relocate metadata and update recorded provider size after underlying growth, supplying the old size with `-s`. This is distinct from resizing the filesystem. Automatic expansion is normally enabled; `-R` disables it. |
| `clear` | Zero metadata, including encrypted master-key copies. Does not overwrite all ciphertext sectors. |
| `dump` | Inspect on-disk metadata without unlocking or dumping plaintext. |
| `version` | Without providers, show userland/kernel GELI versions; with providers, show their metadata versions. |
| `list` / `status` | Generic GEOM inspection. `list -a` includes geoms without providers. `status -g` reports geoms instead of providers; `-a` with `-g` includes providerless geoms; `-s` emits script-friendly output. |
| `load` / `unload` / `help` | Generic GEOM module management and command discovery. |

`-v` increases verbosity where listed. Generic `geom -p PROVIDER` inspects the provider's geom; `geom -t` displays the topology tree.

## Cryptographic parameters

| Choice | Upstream control | Meaning / limitation |
| --- | --- | --- |
| Cipher and mode | `init` / `onetime -e AES-XTS\|AES-CBC\|Camellia-CBC\|NULL` | Default is AES-XTS. `NULL` deliberately does not encrypt. These are the names listed in the scoped manual; available hardware acceleration depends on FreeBSD's crypto framework. |
| Data-key length | `-l BITS` | AES-XTS accepts `128` or `256`, interpreted per AES component key: combined XTS material is 256 or 512 bits. AES-CBC/Camellia-CBC accept 128, 192, 256. The documented default is 128 for these ciphers. |
| Sector authentication | `-a HMAC/SHA1\|HMAC/RIPEMD160\|HMAC/SHA256\|HMAC/SHA384\|HMAC/SHA512` | Optional data-integrity protection. Omission means encryption without sector authentication. Consumes space and throughput; distinct from the password KDF. |
| Password KDF work | `init` / `setkey -i ITERATIONS` | PBKDF2-HMAC-SHA-512 in the scoped implementation. Unspecified initialization calibrates approximately two seconds of work. Zero disables PBKDF2 processing. No Argon2/scrypt selector or memory/parallelism flags. Changing iterations with `setkey` requires exactly one defined slot and replacing that slot. |
| KDF digest / digest size | No CLI selector | SHA-512 is an implementation choice, with a fixed 512-bit digest. `-a` does not change it, and `-l` does not select a hash size. |
| Salt | No CLI selector | Generated randomly for initialization; not an arbitrary user-supplied salt flag. |
| Decrypted sector size | `-s BYTES` at creation | Controls logical encryption sectors and IV granularity. Compatibility/alignment depend on the provider. In `resize`, `-s` instead means the old provider size. |
| Metadata compatibility | `init -V VERSION` | Request older metadata for older GELI implementations; may remove available features. Inspect with `version`/`dump`. |
| TRIM disclosure | `-T`, later `configure -t/-T` | Disable/enable BIO_DELETE passthrough. TRIM can disclose allocation patterns and is not a reliable erase operation. |

## Credentials and slots

- There is one random master key for the provider's lifetime and **two alternative encrypted copies**, indexed 0 and 1. Either populated slot can unlock the same payload. Slot credentials can be different.
- Each slot's user key may combine a passphrase and keyfile. Repeated passfile/keyfile options concatenate the respective parts in command order; they are required components, not independent unlock alternatives.
- `-j`/`-k` supply existing passphrase/keyfile components; uppercase `-J`/`-K` supply newly enrolled components for `init`/`setkey`.
- A passfile contributes only its first line, excluding the newline. A keyfile contributes binary contents. `-` selects standard input. Without passfiles, a passphrase is normally prompted.
- `-p` omits the old/current passphrase component; `-P` omits the new passphrase component. They conflict with the corresponding `-j`/`-J` options. Keyfile-only initialization uses `-P -K FILE`.
- GELI has no public-key recipients, key certification, signature creation or verification, or in-place master-key rotation command. Changing the wrapping credential with `setkey` is not payload-key rotation.

## Lurker boundary

Lurker uses GELI on FreeBSD for create/unlock/close through its guarded native lifecycle. Its creation policy is **AES-XTS `-l 256`, PBKDF2 600000 iterations, 4096-byte encrypted sectors**; explicit Btrfs/XFS uses 512-byte sectors. Authentication is password **or** one binary keyfile, without combining them. These constants are not upstream defaults.

Lurker does not expose GELI's general keyslot administration, authentication-algorithm selection, metadata repair/backup management, boot flags, suspend/resume or arbitrary crypto tuning as terminal options. Upstream read-only and force-detach switches are documented here as upstream capabilities; they do not add Lurker access-mode or forced-close controls.

Local policy references: `DIRECTIVES/LLM/ENCRYPTION.md`, `crates/lurker-core/src/workflow.rs`, `crates/lurker-core/src/bsd/freebsd.rs`.

## Sources

The manual's revision date is 2024-04-24 in the scoped FreeBSD branch; this is not a claim that GELI is a separately versioned 2024 release. Branch URLs can evolve. No native FreeBSD runtime validation was performed for this research.

- FreeBSD GELI manual: https://raw.githubusercontent.com/freebsd/freebsd-src/releng/15.0/lib/geom/eli/geli.8
- Generic GEOM commands: https://raw.githubusercontent.com/freebsd/freebsd-src/releng/15.0/sbin/geom/core/geom.8
- PBKDF2 implementation: https://raw.githubusercontent.com/freebsd/freebsd-src/releng/15.0/sys/geom/eli/pkcs5v2.c
- XTS key-material doubling in the kernel: https://raw.githubusercontent.com/freebsd/freebsd-src/releng/15.0/sys/geom/eli/g_eli.c
- HMAC implementation fixing the digest to SHA-512: https://raw.githubusercontent.com/freebsd/freebsd-src/releng/15.0/sys/geom/eli/g_eli_hmac.c
- Online manual entry point: https://man.freebsd.org/cgi/man.cgi?query=geli&sektion=8
