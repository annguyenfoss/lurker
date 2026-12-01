# PEFS — FreeBSD CLI reference

Researched 2026-12-01. Upstream scope is `freebsd-pefs/pefs` revision `5648456b44dc21a3c013891ef28cfa04d7968947` (2026-08-29), including its manual and command parser. This is upstream capability research; commands were not exercised on a filesystem. PEFS requires a FreeBSD kernel module compatible with the running kernel, alongside the userspace utility.

## Cheatsheet

Examples use disposable paths. Mounting and key changes alter filesystem state.

```sh
pefs showalgs                                      # List algorithms and aliases
pefs mount                                        # List PEFS mounts
pefs addchain -fZ -a aes256-xts -i 600000 CIPHERDIR # Create a password-verification chain
pefs mount CIPHERDIR PLAINDIR                      # Mount; does not load a key
pefs addkey -c -a aes256-xts -i 600000 PLAINDIR     # Verify chain, then load key
pefs showkeys PLAINDIR                             # Active key fingerprints, not secrets
pefs getkey PLAINDIR/file                          # File's key fingerprint
pefs showchains -i 600000 PLAINDIR                 # Follow chain from supplied parent
pefs unmount PLAINDIR                              # Normal close
```

There is no `format`, `dump`, `ispefs`, standalone filename encrypt/decrypt, signing, or certificate command in the checked parser. Unmounted data remains ordinary underlying files with encrypted names and contents. `mount` and loading a key are separate operations.

## Actions and accepted parameters

| Action | Parameters after action | Behavior |
| --- | --- | --- |
| `mount` | `[-o OPTIONS] [FROM FILESYSTEM]` | Invoke native mount with PEFS type. With no arguments, list mounts. |
| `unmount` / `umount` | `[-fv] FILESYSTEM` | Native unmount; `-f` forces it, `-v` is verbose. |
| `addkey` | `[-cCpv] [-a ALG] [-i ITERATIONS] [-j PASSFILE] [-k KEYFILE] FILESYSTEM` | Derive and load a key; normally also follow its keychain if found. |
| `delkey` | `[-cCpv] [-i ITERATIONS] [-j PASSFILE] [-k KEYFILE] FILESYSTEM` | Derive the fingerprint and remove matching loaded keys. Algorithm selection is unnecessary for fingerprint derivation. |
| `flushkeys` | `FILESYSTEM` | Remove every loaded key. Open encrypted files become unavailable. |
| `getkey` | `[-t] FILE` | Report the file's key identity. With `-t`, return a check result without displaying it. |
| `setkey` | `[-cCpvx] [-a ALG] [-i ITERATIONS] [-j PASSFILE] [-k KEYFILE] DIRECTORY` | Change directory's default key for newly created children. `-x` loads a missing key. Does not recursively re-encrypt existing contents. |
| `showkeys` / `status` | `[-t] FILESYSTEM` | List active key identities. `-t` checks whether a key exists without printing the list. |
| `addchain` | `[-fpPvZ] [-a ALG] [-i ITERATIONS] [-j PASSFILE] [-k KEYFILE] [-A ALG] [-I ITERATIONS] [-J PASSFILE] [-K KEYFILE] FILESYSTEM` | Add a parent-to-child key relationship to `.pefs.db`. |
| `delchain` | `[-fFpv] [-i ITERATIONS] [-j PASSFILE] [-k KEYFILE] FILESYSTEM` | Remove a parent-indexed chain entry; `-F` follows and removes all elements in that chain. |
| `showchains` | `[-fp] [-i ITERATIONS] [-j PASSFILE] [-k KEYFILE] FILESYSTEM` | Display the chain reached from the supplied parent key. |
| `randomchain` | `[-fv] [-n MIN] [-N MAX] FILESYSTEM` | Deprecated random dummy-chain generator. Parser supports these count flags; the manual synopsis incorrectly shows credential flags. |
| `showalgs` | None | List supported cipher/key-size names. |

Source of action/flag coverage: upstream `pefs_ctl.c` command table, individual `getopt` strings and usage output. The parser includes `status` and `umount` aliases absent from the manual synopsis.

## Crypto choices and credential controls

| Control | Meaning and limits |
| --- | --- |
| `-a ALG` / `-A ALG` | Select primary/parent and secondary/child algorithms respectively. Accepted canonical names: `aes128-xts`, `aes192-xts`, `aes256-xts`, `camellia128-xts`, `camellia192-xts`, `camellia256-xts`. Each also accepts the name without `-xts`. Upstream default is AES-128-XTS. |
| Key size | Encoded in the algorithm name; there is no independent key-size flag. The number is the component cipher key size: XTS uses separate data and tweak keys derived internally. `aes256-xts` is not a 256-bit combined XTS key. |
| `-i N` / `-I N` | Primary/child PBKDF2-HMAC-SHA-512 iteration count; upstream default 50,000. Parser accepts zero, which takes the non-PBKDF2 derivation path. This describes the upstream interface, not a recommended setting. |
| Hash, digest size, KDF | No CLI selector for hash algorithm, digest length, HKDF parameters, salt, Argon2 or scrypt. SHA-512's 512-bit output is distinct from the selected cipher key length. Kernel key expansion uses HMAC-SHA-512 with separate contexts for data, tweak and filenames. |
| `-j FILE` / `-J FILE` | Read primary/child passphrase from a file. Primary `-j -` reads stdin. The first line excluding newline is used; repeated passfiles concatenate passphrase pieces. Cannot combine primary `-j` with `-p` or child `-J` with `-P`. |
| `-k FILE` / `-K FILE` | Add primary/child keyfile material. Primary `-k -` reads stdin. Unlike a passfile, this is key material mixed into derivation; by itself it does not suppress a password prompt. |
| `-p` / `-P` | Suppress primary/child passphrase prompting; combine with keyfile material for keyfile-only use. These do not accept a literal password. |
| `-c` / `-C` | Require keychain lookup / disable keychain lookup. Normally a missing chain is ignored. `-c` is useful for detecting an incorrect password against an initialized verification chain. |
| `-Z` | For `addchain`, use a zero child key, creating a chain entry that can verify the parent credential. |
| `-f` | For chain operations, bypass the PEFS-mounted-filesystem check so `.pefs.db` can be manipulated in the underlying directory. For unmount, force unmount. |
| `-F` | For `delchain`, remove the whole reachable chain. Distinct from lowercase `-f`. |
| `-o OPTIONS` | Pass mount options to the OS mount utility; affects mounting rather than the key derivation profile. |
| `-v`, `-t`, `-x` | Verbose output, action-specific test mode, and `setkey` add-missing-key behavior. Only accepted on actions shown above. |

Algorithm and derivation details were checked directly in upstream `sbin/pefs/pefs_key.c` and `sys/fs/pefs/pefs_crypto.c`.

## Keychains, persistence and changing credentials

`.pefs.db` contains internally encrypted parent-to-child relationships. It lives in the underlying directory, where it remains accessible before unlocking. `.pefs.conf` is a **symlink**, whose target text is `ALGORITHM:ITERATIONS`; it is a parameter declaration, not a path to a configuration file. Chain records already retain their cipher information.

Loading any arbitrary key is normally allowed: a successful `addkey` alone does not prove the password matches existing files. A zero-child verifier chain plus `addkey -c` provides that check. Keep the database and exact derivation settings with the encrypted files.

`delkey` and `flushkeys` unload keys from the mounted instance; they do not securely erase ciphertext or change credentials protecting existing files. `setkey` changes the directory's default key without recursively converting existing children. There is no general `change-password` or in-place re-encryption action. A parent-to-child chain can provide a new credential path to the same child data key; migrating actual file keys requires a separate data-copy workflow. Retained old database copies can retain old credential paths.

PEFS metadata for individual files is carried in encrypted filenames. Copying or renaming raw ciphertext outside PEFS must preserve those names; `getkey` only reports an identity and is not a raw-key export command.

## Lurker exposure

Lurker currently exposes directory create, mount and unmount, with a fixed `aes256-xts:600000` profile. Creation writes `.pefs.conf` and invokes `addchain -fZ`; mounting invokes `mount`, then `addkey -c`. It supports either password or binary keyfile authentication. It closes through normal OS unmount and deliberately does not flush keys before checking whether unmount succeeds.

Lurker does not expose PEFS algorithm/KDF tuning, keychain administration, per-directory `setkey`, fingerprint inspection or force-unmount controls. It requires administrator-controlled official `pefs-kmod` runtime files and checks the package kernel build identifier against the running kernel. See `crates/lurker-core/src/bsd/pefs.rs` for this integration boundary and `docs/support-status.md` for qualified backing filesystems.

## Sources

All upstream file links below pin the inspected revision. The manual's internal date is 2009; its age is not the revision date.

- https://github.com/freebsd-pefs/pefs/tree/5648456b44dc21a3c013891ef28cfa04d7968947
- https://github.com/freebsd-pefs/pefs/blob/5648456b44dc21a3c013891ef28cfa04d7968947/sbin/pefs/pefs.8
- https://github.com/freebsd-pefs/pefs/blob/5648456b44dc21a3c013891ef28cfa04d7968947/sbin/pefs/pefs_ctl.c
- https://github.com/freebsd-pefs/pefs/blob/5648456b44dc21a3c013891ef28cfa04d7968947/sbin/pefs/pefs_key.c
- https://github.com/freebsd-pefs/pefs/blob/5648456b44dc21a3c013891ef28cfa04d7968947/sys/fs/pefs/pefs_crypto.c
