# age CLI reference

Research date: **2026-12-01**. Upstream scope: Go implementation **age v1.4.0**, including `age`, `age-keygen`, `age-inspect`, and the separately invoked `age-plugin-batchpass`. The release API reported publication at `2026-12-01T14:22:08Z`. Lurker embeds the independent Rust **age 0.12.1** library; it does not invoke this Go CLI. Commands below describe upstream capabilities, not newly supported Lurker options. Research only; examples were not executed.

## Cheatsheet

`RECIPIENT` below is a complete public recipient string; use an actual value, not the placeholder. Native post-quantum recipients are long, so recipient files are convenient.

```sh
# Key generation and public-key extraction
age-keygen -o identity.txt                       # v1.4 default: hybrid post-quantum
age-keygen -pq=false -o classic-identity.txt       # legacy X25519
age-keygen -y -o recipients.txt identity.txt       # derive public recipient(s)

# Recipient encryption; each recipient can decrypt independently
age -r RECIPIENT -o document.age document.txt
age -R recipients.txt -o document.age document.txt
age -e -i identity.txt -o document.age document.txt
age -d -i identity.txt -o document.txt document.age

# Shared passphrase; terminal prompt, no passphrase argument
age -p -o document.age document.txt
age -d -o document.txt document.age

# Text encoding, encrypted identity files, metadata
age -a -R recipients.txt -o document.age document.txt
age-keygen | age -p -o identity.age
age -d -i identity.age -o document.txt document.age
age-inspect --json document.age

# Plugin invocation; plugin installation and its setup are separate
age -e -j PLUGIN -o document.age document.txt
age -d -j PLUGIN -o document.txt document.age
```

`age -o` overwrites an existing output file. `age-keygen -o` refuses an existing file. Use distinct plaintext and ciphertext paths. Both tools default to standard output; omitted input means standard input. `age` processes one input file or stream, not a directory tree or archive.

## age actions and parameters

Place flags before the positional input. `--` terminates flag parsing. The Go flag parser also provides `-h`/`--help`.

| Parameter | Action / meaning | Restrictions |
| --- | --- | --- |
| `-e`, `--encrypt` | Encrypt; default operation | Explicitly required when encrypting with `-i` or `-j` |
| `-d`, `--decrypt` | Decrypt; detects armor and passphrase mode | Identity selection is needed for recipient-encrypted files |
| `-o`, `--output PATH` | Write to path instead of stdout | Existing output is replaced; `-` explicitly selects stdout |
| `-r`, `--recipient RECIPIENT` | Add a literal public recipient | Repeatable; can combine with `-R` and encryption-mode identities |
| `-R`, `--recipients-file PATH` | Add recipients from a text file | Repeatable; ignores empty/comment lines; `-` reads stdin and requires an explicit input path |
| `-p`, `--passphrase` | Encrypt with a prompted passphrase | Cannot combine with recipient/identity encryption; empty prompt offers a generated passphrase |
| `-a`, `--armor` | Produce ASCII-armored ciphertext | Encryption only; decoding is automatic on decrypt |
| `-i`, `--identity PATH` | Load private identities for decrypt, or derive recipients for explicit `-e` | Repeatable; `-` reads stdin and requires an explicit input path |
| `-j PLUGIN` | Use a plugin with an identity containing no plugin-specific data | Repeatable; explicit `-e` needed for encryption; no documented long alias |
| `--version` | Report executable version | No data operation |

Identity files can contain native/plugin identity lines, an age-passphrase-encrypted identity list, or one supported SSH private key. Blank lines and `#` comments are accepted in identity lists. Multiple identities are tried in order; one matching identity is sufficient. Supplying identities for a passphrase-encrypted input is an error in the ordinary CLI flow.

Binary ciphertext is normally refused when output is a terminal; explicit `-o -` overrides that check. Successful exit is `0` only after the whole operation completes. A decryption failure can leave authenticated partial output; command exit status still matters. This CLI does not offer Lurker's atomic output publication guarantee.

## Key generation, conversion and inspection

| Tool / parameter | Capability |
| --- | --- |
| `age-keygen [-o PATH]` | Generate native hybrid ML-KEM-768 + X25519 identity in v1.4; public recipient is included in comments and reported to stderr when output is redirected |
| `age-keygen -pq=false [-o PATH]` | Generate a classic X25519 identity instead; older instructions using `-pq` reflect the earlier opt-in default |
| `age-keygen -y [-o PATH] [INPUT]` | Extract recipient strings from identities; does not generate a new identity or convert one cryptographic key type into another |
| `age-keygen --version` | Report version |
| `age-inspect [--json] [INPUT]` | Inspect without private keys or decryption: format, recipient stanza types, post-quantum classification, armor and size breakdown |
| `age-inspect --version` | Report version |

Inspection is metadata interpretation, not proof that the ciphertext decrypts successfully or that a sender is authentic. An encrypted identity file is decrypted when used with `age -i`; protection is not configured by an `age-keygen` password flag.

There is no age keyring, certificate authority, keyserver, trust database, revocation certificate, expiry editor, or native in-place recipient rotation command. Rotate access by decrypting and encrypting a new file with the desired recipient set; previously distributed ciphertext remains accessible to its original recipients.

## Recipient types and plugins

| Type | Public / private representation | Constraints |
| --- | --- | --- |
| Native hybrid | `age1pq1…` / `AGE-SECRET-KEY-PQ-1…` | ML-KEM-768 + X25519; v1.4 default generation; cannot mix with classic keys in one encryption |
| Native classic | `age1…` / `AGE-SECRET-KEY-1…` | X25519; legacy warning/policy applies in v1.4 |
| SSH RSA | `ssh-rsa …` / supported SSH private key file | Minimum RSA modulus 2048 bits; recipient linkage is visible from ciphertext |
| SSH Ed25519 | `ssh-ed25519 …` / supported SSH private key file | Recipient linkage is visible; SSH signature capability is not used for age signing |
| Tagged hardware recipient | `age1tag1…` or `age1tagpq1…` | Native encryption to P-256 or ML-KEM-768 + P-256 hardware public recipients; matching private operation normally needs a plugin |
| General plugin | `age1PLUGIN1…` / `AGE-PLUGIN-PLUGIN-1…` | Executes `age-plugin-PLUGIN` found in `PATH`; plugin supplies setup, formats and private operations |

SSH private files can use PKCS#1, PKCS#8 or OpenSSH containers when the contained key type is supported; encrypted keys prompt for their password when relevant. The native SSH feature does not fetch keys from `ssh-agent` or hardware tokens. A separate plugin can provide its own hardware integration. Unsupported but structurally valid SSH recipient types in `-R` files are skipped with a warning.

Plugins load only when explicitly selected by a supplied recipient or identity, not merely because an incoming ciphertext names a recipient type. `-j` is for plugins that need no encoded identity data. Tagged recipients let senders encrypt without installing a hardware plugin; v1.4 writes revised tag-v2 stanzas, requiring updated hardware plugins for decryption.

### v1.4 post-quantum policy environment

| Variable | Values / effect |
| --- | --- |
| `AGE_PQC_REQUIRED` | `ALLOW_INSECURE` is current default; `ALLOW_ONLY_DECRYPT` blocks non-PQ encryption; `YES` also blocks non-PQ decryption |
| `AGE_PQC_WARNINGS` | `VERBOSE` adds detail; `SILENCE_I_KNOW_ITS_NOT_SAFE` suppresses warnings |

These are version-specific Go CLI controls. They do not configure Lurker's embedded Rust library.

## Cryptographic parameters

| Property | Upstream format / implementation | User selectable? |
| --- | --- | --- |
| File key | Fresh random 128-bit key per encrypted file | No key-size or raw-key CLI flag |
| Payload cipher | ChaCha20-Poly1305, 256-bit derived key, 64 KiB streaming chunks | Fixed; no AES/mode/chunk-size selector |
| Key derivation / header MAC | HKDF-SHA-256 / HMAC-SHA-256 | Fixed; no hash or hash-output-length selector |
| Native public-key scheme | Hybrid ML-KEM-768 + X25519 or classic X25519 | Select by recipient; `age-keygen -pq=false` creates classic keys |
| Password wrapping | scrypt; `N=2^logN`, `r=8`, `p=1`; fresh 16-byte random salt | Ordinary `age -p` exposes no work-factor/salt flag; Go implementation default `logN=18` |
| Password decryption cost | Work factor recorded in ciphertext | Go CLI normally rejects factors above 22 |
| Armor | Canonical textual encoding around ciphertext | `-a`; no change to cryptography |

The 128-bit file key and 256-bit derived payload key are different quantities. SHA-256's output size is not a user-adjustable age key size. Recipient choice changes file-key wrapping, not the payload cipher. No generic `--cipher`, `--hash`, `--key-size`, `--hash-size`, `--salt`, or `--iterations` exists in ordinary `age`.

### Optional batchpass plugin

The separately installed official `age-plugin-batchpass` supplies noninteractive passphrase handling through `age -e -j batchpass` and `age -d -j batchpass`. These controls belong to the plugin, not ordinary `age -p`:

| Environment variable | Meaning |
| --- | --- |
| `AGE_PASSPHRASE` | Password text; mutually exclusive with descriptor input |
| `AGE_PASSPHRASE_FD` | Read password from this descriptor number; strips trailing newlines |
| `AGE_PASSPHRASE_WORK_FACTOR` | Encryption `logN`, range 1–30, default 18 |
| `AGE_PASSPHRASE_MAX_WORK_FACTOR` | Decryption maximum `logN`, range 1–30, default 22 |

For example, descriptor input can be supplied with `AGE_PASSPHRASE_FD=3 age -e -j batchpass -o document.age document.txt 3<passphrase.txt`. Ordinary `age -d` will still reject work factors above its own maximum; the plugin's allowance does not change the ordinary CLI. Upstream recommends native identities for automation where practical.

## Signing and certification

**age has no native signing, signature verification, key certification, or key-signing action.** Its authenticated encryption detects ciphertext modification, but it does not identify a sender: anyone possessing a public recipient can produce an encrypted file. SSH keys do not change that property. Use a distinct signature system if sender authentication or key certification is required; OpenPGP and OpenSSL signing are covered in their own references.

## What Lurker currently exposes

```sh
lurker encrypt --type age --public-key recipients.txt input output.age
lurker encrypt --type age --passphrase input output.age
lurker decrypt --type age --private-key identity.txt input.age output
lurker decrypt --type age --passphrase input.age output
```

- `--public-key` is a **recipient file path** here, unlike upstream `age -r`, which accepts a literal recipient. Repeat the Lurker option for multiple files.
- The current parser tries Rust X25519, tagged classic, tagged post-quantum and SSH recipients. It does **not** parse the Go CLI's native `age1pq1…` recipients. Do not assume a v1.4 `age-keygen` default output works with current Lurker recipient encryption.
- It can load supported SSH keys and passphrase-encrypted identity files through Rust callbacks. Its SSH-file dispatch recognizes OpenSSH and RSA PEM prefixes; this is narrower than assuming every upstream PKCS#8 path works.
- Output encryption is binary; armored input is accepted during decryption. No armor-output switch, identity generation, metadata-inspection command, generic plugin runner, work-factor control, or Go post-quantum environment-policy interface is exposed.
- Lurker prompts and stages file output itself. `-F` controls replacement. Upstream flag spellings and output-overwrite behavior are not interchangeable with Lurker's.

Local evidence: `crates/lurker-core/Cargo.toml`, `Cargo.lock`, `crates/lurker-core/src/file_crypto/age_backend.rs`, and `crates/lurker-cli/src/file_cli.rs`.

## Primary sources

Tag-specific manuals and CLI source establish the actions/options above. The v1 format specification establishes algorithm and size distinctions; it is an evolving specification, so the tool-tag scope remains authoritative for CLI availability.

- https://github.com/FiloSottile/age/releases/tag/v1.4.0
- https://github.com/FiloSottile/age/blob/v1.4.0/doc/age.1.ronn
- https://github.com/FiloSottile/age/blob/v1.4.0/doc/age-keygen.1.ronn
- https://github.com/FiloSottile/age/blob/v1.4.0/doc/age-inspect.1.ronn
- https://github.com/FiloSottile/age/blob/v1.4.0/doc/age-plugin-batchpass.1.ronn
- https://github.com/FiloSottile/age/blob/v1.4.0/cmd/age/age.go
- https://github.com/FiloSottile/age/blob/v1.4.0/scrypt.go
- https://c2sp.org/age
