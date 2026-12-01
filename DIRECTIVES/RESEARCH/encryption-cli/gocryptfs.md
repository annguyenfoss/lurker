# gocryptfs CLI reference

Checked 2026-12-01 against upstream **v2.7.0**, the version pinned by Lurker. This is an upstream capability reference, not a proposal to expose every flag in Lurker. Commands below are examples, not executed tests. `CIPHERDIR` stores encrypted files; `MOUNTPOINT` exposes plaintext.

## Cheatsheet

```text
gocryptfs -init CIPHERDIR                         Initialize normal vault
gocryptfs CIPHERDIR MOUNTPOINT                    Mount normal vault
gocryptfs -passwd CIPHERDIR                       Change wrapping password
gocryptfs -passwd -scryptn 17 CIPHERDIR            Change password/KDF cost
gocryptfs -info CIPHERDIR                         Inspect config metadata
gocryptfs -fsck CIPHERDIR                         Check integrity/consistency
gocryptfs -init -reverse PLAINDIR                 Initialize reverse view
gocryptfs -reverse PLAINDIR CIPHERVIEW            Mount read-only encrypted view
gocryptfs -masterkey=stdin CIPHERDIR MOUNTPOINT    Recover using master key
gocryptfs -speed                                 Benchmark crypto implementations
gocryptfs -version                               Version/build details
gocryptfs -h                                     Short help
gocryptfs -hh                                    Full help
fusermount3 -u MOUNTPOINT                         Linux normal unmount
umount MOUNTPOINT                                Native unmount where applicable
```

The main actions `-init`, `-passwd`, `-info`, and `-fsck` are mutually exclusive. There is no gocryptfs unmount subcommand. Reverse mode reads existing plaintext and generates ciphertext on demand; it is not an in-place encryption operation. `-fsck` checks rather than repairs damaged ciphertext and reports corruption with exit code 26. Source [1, 7].

## Cryptographic and format choices

| Parameter | Scope and meaning |
| --- | --- |
| Default | AES-256-GCM contents, AES-EME names, HKDF-separated keys. |
| `-aessiv` | Initialize AES-SIV content encryption; implied by reverse mode. |
| `-xchacha` | Initialize XChaCha20-Poly1305 content encryption. Alternative to AES-SIV; not usable for reverse mode. |
| `-hkdf=false` | Legacy key derivation compatibility; default true. XChaCha requires HKDF. |
| `-scryptn N` | `N` here means **log2(scrypt cost)**, range 10–28, default 16. Applicable to initialization and password change. |
| `-plaintextnames` | Leave names and symlink targets readable. |
| `-deterministic-names` | Omit per-directory name randomization/diriv files. Identical names across directories become linkable. |
| `-longnamemax N` | Hash encrypted names exceeding N bytes; range 62–255, default 255. |
| `-raw64=false` | Legacy padded filename encoding; default uses unpadded Base64. |
| `-longnames=false` | Legacy recovery knob for pre-v0.9 layouts using explicit master keys; normally ignored. |

The master key is always **32 bytes / 256 bits**. AES-SIV derives a 64-byte combined authentication/encryption key; its `AES-SIV-512` implementation label does not mean a 512-bit AES primitive. All content backends use 16-byte authentication tags. File-content cipher choice is recorded in configuration and cannot be changed by supplying a different mount flag to a normal existing vault. Source [3, 8].

The password KDF produces a 32-byte wrapping key. Generated configurations use a random 32-byte salt, scrypt `r=8`, `p=1`, and `N=2^scryptn`; default logN 16 requires approximately 64 MiB. There is no CLI selector for a different password-hash algorithm, hash output size, salt length, scrypt r/p, AES key size or authentication-tag size. Password changes rewrap the existing master key rather than re-encrypt every stored file. Source [4, 7].

## Credentials and recovery

| Option | Purpose |
| --- | --- |
| Interactive prompt | Ordinary password input. |
| `-passfile FILE` | Read first line as password, not an arbitrary binary keyfile. Repeated inputs concatenate their first lines. |
| `-extpass CMD` | External password supplier. Repeat for separately specified executable/arguments. |
| `-fido2 DEVICE` | FIDO2 token-based initialization/unlock; requires external FIDO2 utilities. |
| `-fido2-assert-option OPTION` | Repeatable FIDO2 assertion controls. |
| `-masterkey=stdin` | Bypass password/config recovery using the raw master key. Nondefault format choices must be supplied explicitly. |
| `-config FILE` | Override configuration path for actions using configuration. |

`-passwd` updates the encrypted master-key record; FIDO2-protected vaults reject password changes. Master-key recovery can reset a forgotten password but cannot establish that an incorrectly supplied master key is valid. Preserve the original configuration until recovery is verified. No public-key recipients, independent LUKS-style keyslots, signing, key certification, or signature-verification actions exist. Source [1, 7].

## Mount and operational flag inventory

The parser accepts single- or double-dash long options, `-name=value`, and `--` to terminate parsing. Boolean defaults can be overridden with `=false`. `-o LIST` translates gocryptfs options; `-ko LIST` forwards kernel mount options. Platform/FUSE support still governs availability. Source [2].

| Group | Options |
| --- | --- |
| Access and permissions | `-rw`, `-ro`, `-allow_other`, `-acl`, `-force_owner UID:GID`, `-dev`, `-nodev`, `-exec`, `-noexec`, `-suid`, `-nosuid`, `-context LABEL` |
| Mount identity/layout | `-fsname NAME`, `-nonempty`, `-ko LIST`, `-o LIST` |
| Runtime/lifecycle | `-fg` / `-f`, `-idle DURATION` / `-i`, `-notifypid PID`, `-nosyslog` |
| Performance/features | `-openssl auto\|true\|false`, `-noprealloc`, `-serialize_reads`, `-readdirplus`, `-kernel_cache`, `-sharedstorage`, `-noxattr` |
| Reverse exclusions | `-exclude PATH` / `-e`, `-exclude-wildcard PATTERN` / `-ew`, `-exclude-from FILE`, `-one-file-system` |
| Diagnostics/path translation | `-ctlsock PATH`, repeatable `-badname GLOB`, `-debug` / `-d`, `-fusedebug`, `-quiet` / `-q`, `-cpuprofile FILE`, `-memprofile FILE`, `-trace FILE`, `-wpanic` |
| Test-only | `-zerokey` replaces the master key with zeroes. |
| Accepted but ignored | `-devrandom`, `-forcedecode`, `-nofail` |

`-openssl` chooses an implementation, not a different on-disk cipher. `-readdirplus` affects Linux only. Shared-storage mode disables attribute caching and hardlink tracking; it is not a distributed write-locking guarantee. `-noprealloc` reduces protection against storage-exhaustion corruption. `-allow_other` needs host FUSE permission and implies permission enforcement. Reverse-only filters are repeatable except `-one-file-system`; idle auto-unmount applies to forward mode. Source [1, 2].

## gocryptfs-xray

```text
gocryptfs-xray FILE                            Inspect ciphertext block layout
gocryptfs-xray -aessiv FILE                    Interpret AES-SIV layout
gocryptfs-xray -xchacha FILE                   Interpret XChaCha layout
gocryptfs-xray -dumpmasterkey gocryptfs.conf   Authenticate and print secret key
gocryptfs-xray -encrypt-paths SOCKET          Translate stdin paths via ctlsock
gocryptfs-xray -decrypt-paths SOCKET          Reverse translation via ctlsock
```

Additional flags are `-0` for NUL-separated paths, `-fido2 DEVICE` for token-protected master-key extraction, `-version`, and standard Go help. The three operations `-dumpmasterkey`, `-encrypt-paths`, and `-decrypt-paths` are mutually exclusive. Plain ciphertext inspection reports layout/nonce/tag fields; it does not establish successful authenticated decryption. Source [5].

## Lurker integration

Lurker initializes with `-q -init -scryptn 16 -passfile /dev/stdin` and uses a supervised foreground engine. It exposes password-based create/mount/unmount with the fixed default cryptographic profile. It does not expose reverse mode, alternate content ciphers, FIDO2, password changes, fsck, xray or arbitrary FUSE flags. This research does not change that policy.

DragonFly uses patched gocryptfs and Go-FUSE syscall/ABI adapters plus Lurker's native mount lifecycle. The engine remains the login user and receives an inherited FUSE descriptor. That integration does not establish an upstream standalone DragonFly installation or universal support for every upstream mount option. See `native/folder/gocryptfs/dragonfly/README.md` and `crates/lurker-core/src/folder.rs`.

## Sources

Pinned upstream sources avoid confusing current development options with Lurker's engine. The reference is a source/manual review; no vault creation, mount, integrity scan or recovery command was executed.

1. v2.7.0 manual — https://raw.githubusercontent.com/rfjakob/gocryptfs/v2.7.0/Documentation/MANPAGE.md
2. Argument parser — https://raw.githubusercontent.com/rfjakob/gocryptfs/v2.7.0/cli_args.go
3. Crypto constants and derivation — https://raw.githubusercontent.com/rfjakob/gocryptfs/v2.7.0/internal/cryptocore/cryptocore.go
4. Scrypt parameters — https://raw.githubusercontent.com/rfjakob/gocryptfs/v2.7.0/internal/configfile/scrypt.go
5. Xray actions — https://raw.githubusercontent.com/rfjakob/gocryptfs/v2.7.0/gocryptfs-xray/xray_main.go
7. Action dispatch — https://raw.githubusercontent.com/rfjakob/gocryptfs/v2.7.0/main.go
8. Mount configuration and cipher selection — https://raw.githubusercontent.com/rfjakob/gocryptfs/v2.7.0/mount.go
