# CGD — NetBSD `cgdconfig`

Checked **2026-12-01** against NetBSD-current manuals (rendered collection `NetBSD 11.99`) and upstream trunk source: `cgdconfig.c` revision 1.64 (2026-03-17), `params.c` revision 1.35, and `cgdconfig.8` revision 1.59. This is an upstream capability reference, not a change to Lurker's supported options. Older installed NetBSD releases can differ.

## Cheatsheet

Illustrative commands only. `DEV` is a backing partition or attached image device; `cgd0` is the decrypted mapping. Attaching does not create a filesystem or mount it.

```sh
# Generate parameters; does not encrypt existing plaintext in place.
cgdconfig -g -k argon2id -V ffs -o vault.params aes-xts 512

# First attachment of a new, unformatted vault: confirm password by re-entry.
cgdconfig -V re-enter cgd0 DEV vault.params
# Create the intended filesystem separately, then unconfigure.
cgdconfig -u cgd0

# Subsequent attachment verifies the existing filesystem.
cgdconfig cgd0 DEV vault.params
cgdconfig -lv cgd0

# Produce alternative credentials/KDF parameters for the SAME data key.
cgdconfig -G -k argon2id -o new.params vault.params

# Batch configuration and teardown, using a cgd.conf-format file.
cgdconfig -C -f vaults.conf
cgdconfig -U -f vaults.conf
```

Keep the parameters file with its corresponding ciphertext backup. Recreating a file with the same visible settings generates a different salt/key and does not recover the old data.

## Actions and options

| Action | Syntax / parameters | Result |
| --- | --- | --- |
| Configure one | `cgdconfig [-enpv] [-V METHOD] CGD DEV [PARAMS]` | Derive the data key from parameters, attach the mapping, optionally check the decrypted structure. Default params pathname is `/etc/cgd/` plus the backing device basename. |
| Configure all | `-C [-enpv] [-f CONFIG]` | Process `/etc/cgd/cgd.conf` or the selected configuration. |
| Generate parameters | `-g [-Sv] [-V METHOD] [-i IV] [-k KEYGEN] [-o OUT] [-P PARAMS] ALGORITHM [KEYBITS]` | Generate salts and key-derivation settings. Default output is stdout. |
| Replace credential derivation | `-G [-enpSv] [-i IV] [-k KEYGEN] [-o OUT] [-P PARAMS] OLD_PARAMS` | Obtain old/new credentials and generate an equivalent parameters file retaining the data key; no data-sector rewrite. |
| List state | `-l [-v[v]] [CGD]` | List one or all mappings; extra verbosity includes more configuration information. |
| Supply a data key directly | `-s [-nv] [-i IV] CGD DEV ALGORITHM [KEYBITS]` | Read the raw key from stdin, bypassing passphrase derivation. This is different from `-p`. |
| Print one data key | `-t PARAMS` | Derive and output the key in base64. Exposes the encryption key. |
| Print configured-list keys | `-T [-f CONFIG]` | Derive and output keys for the configuration entries. |
| Unconfigure one | `-u [-nv] CGD` | Remove the decrypted mapping; unmount its filesystem first. |
| Unconfigure all | `-U [-nv] [-f CONFIG]` | Remove mappings listed by the configuration. |

| Modifier | Meaning / applicability |
| --- | --- |
| `-e` | Echo the passphrase while obtaining it. |
| `-p` | Obtain passphrases as newline-separated stdin input instead of the terminal; failed verification unconfigures rather than prompting again. |
| `-n` | Report configuration/unconfiguration steps without applying them; not a universal harmless flag for every action. |
| `-v` | Increase verbosity; repeat where supported. |
| `-f FILE` | Select the batch configuration file. |
| `-o FILE` | Select generated parameters output. |
| `-k METHOD` | Choose a key generator; the parser accepts repeated `-k` generators and combines their outputs. |
| `-i METHOD` | Choose IV handling, normally `encblkno1`; compatibility `encblkno8` is for old CBC volumes. |
| `-V METHOD` | Override the verification policy. |
| `-S` | Generate shared-key subkey derivation metadata. |
| `-P PARAMS` | With shared generation, reuse a shared derivation from another parameters file. |
| `-b N` | Source-level blocksize override parsed in the checked trunk; omitted from the public manual/usage. Treat as undocumented implementation detail, not a portable tuning API or a sector-size selector. |

There is no `isCgd`, LUKS-style header dump, token/keyslot API, or built-in filesystem mount action. Mapping state comes from `-l`; the external parameters file supplies the configuration. `-G` is the credential-change mechanism, not a cipher-conversion or full data-key-rotation action.

## Cipher, IV and key-length choices

| `ALGORITHM` | Accepted key bits | Notes |
| --- | --- | --- |
| `adiantum` | 256 | Added in NetBSD 10.0. |
| `aes-xts` | 256 or 512 | Total XTS key material: two AES-128 or two AES-256 keys. Default is 256 total. |
| `aes-cbc` | 128, 192 or 256 | Default 128. |
| `3des-cbc` | 192 | Legacy compatibility; parity bits reduce effective key material. |
| `blowfish-cbc` | 40–448, multiples of 8 | Legacy compatibility; default 128. |

These choices are defined by the kernel driver; arbitrary cipher names cannot be supplied. `encblkno1` versus old `encblkno8` affects CBC IV derivation. It does not change AES-XTS or Adiantum operation. CGD provides confidentiality, without authenticated-sector tamper detection.

## Parameters file and KDF controls

Generation stores structured settings in the parameters file, rather than exposing every value as a CLI flag. Relevant fields are:

```text
algorithm aes-xts;
iv-method encblkno1;
keylength 512;
verify_method ffs;
keygen argon2id {
    iterations 3;
    memory 262144;
    parallelism 2;
    version 19;
    salt <cgd-length-encoded-base64-value>;
};
```

The numeric example matches Lurker's fixed profile, not upstream's calibrated defaults. The `salt` placeholder is not executable syntax. Use a generated value and retain it exactly.

| Field / key generator | Controls and behavior |
| --- | --- |
| `algorithm`, `keylength` | Data cipher and data-key bits; positional `ALGORITHM KEYBITS` selects them during generation. |
| `iv-method` | IV compatibility setting selected by `-i`. |
| `keygen argon2id` | Password KDF with `iterations`, `memory` in KiB, `parallelism`, `version`, and `salt`. Available when the utility is built with Argon2 support. Generation calibrates costs; values can be represented explicitly in a parameters file. |
| `keygen pkcs5_pbkdf2/sha1` | PBKDF2-HMAC-SHA-1, with `iterations` and `salt`. Still the checked source's default generator when `-k` is omitted. |
| `keygen pkcs5_pbkdf2` | Historical incompatible PBKDF2 implementation, retained for old configurations; not the correctly named SHA-1 method. |
| `keygen storedkey` | `key` stores key material in the file; file secrecy now matters directly. Also used as an XOR correction by `-G`. |
| `keygen randomkey`, `urandomkey` | Fresh ephemeral key from the respective random device; cannot reproduce the key after teardown. `-G` rejects these generators. |
| `keygen shell_cmd` | `cmd` runs a shell command whose stdout supplies key material. A parameters file can therefore execute code. |
| Multiple `keygen` blocks | Their outputs are XORed to obtain the effective key. They are combined ingredients, not independent alternative keyslots. |
| `shared NAME algorithm KDF subkey INFO` | Derive distinct keys from a shared master derivation; checked implementation supports `hkdf-hmac-sha256`. Generate through `-S`, optionally `-P`. |

SHA-1 in a generator name selects its HMAC primitive. SHA-256 in shared derivation selects HKDF's primitive. Neither gives a generic configurable “hash size” option. Cipher key length, KDF output length, salt length, and hash digest length are different quantities. The checked generator creates 128-bit salts; parameters encode the salt length with the salt bytes. `blocksize` also exists in source serialization, but is not a documented general crypto tuning interface.

## Verification, credentials and recovery

Verification policies are `none`, `disklabel`, `mbr`, `gpt`, `ffs`, `zfs` when built with ZFS support, and `re-enter`. Structural checks recognize expected decrypted data; they are not authentication tags. `none` cannot detect a mistyped password. Before a new filesystem exists, `re-enter` avoids rejecting a correct key just because the expected structure is absent.

`-G` preserves the cipher, IV method and data key by adding a stored XOR correction to the new derivation. Keeping the old parameters file keeps the old credential usable. Merely replacing the preferred file does not revoke a previously copied old credential/parameters pair; data-key rotation requires a separate migration that rewrites data under a new key.

The payload is not a self-describing LUKS container. Losing its parameters, especially salts and derivation metadata, can lose access even when the password is known. CGD has no signing, certificate, public-key-recipient or key-certification interface.

## Lurker boundary

Lurker's NetBSD adapter fixes `aes-xts`/512 total key bits, Argon2id v19, 262144 KiB, 3 iterations and parallelism 2. It accepts passwords, not arbitrary upstream key generators or raw keys. It strictly validates its parameters profile and rejects `shell_cmd` and additional generators. The verifier is `ffs` for FFS and `disklabel` for its other supported filesystems.

For file containers preserve `<image>.cgdparams`. Physical-device recovery parameters live under `/var/db/lurker-cgd/`, bound to the checked partition identity. Upstream options listed here are not additional `lurker` arguments and do not change the approved profile.

## Sources

- https://man.netbsd.org/cgdconfig.8
- https://man.netbsd.org/cgd.4
- https://github.com/NetBSD/src/blob/trunk/sbin/cgdconfig/cgdconfig.c
- https://github.com/NetBSD/src/blob/trunk/sbin/cgdconfig/params.c
- https://github.com/NetBSD/src/blob/trunk/sbin/cgdconfig/cgdconfig.8
- https://github.com/NetBSD/src/blob/trunk/sys/dev/cgd_crypto.c
- Local Lurker policy: `DIRECTIVES/LLM/ENCRYPTION.md`; implementation: `crates/lurker-core/src/bsd/netbsd.rs`, `crates/lurker-core/src/bsd/physical.rs`.

Research only. No attachment, encryption, formatting, credential change or native runtime test was executed.
