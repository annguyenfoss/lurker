# GnuPG OpenPGP CLI

Research checked **2026-12-01**. Scope: upstream `gpg` 2.x and the current upstream manual/source, including newer 2.6-era commands. The source snapshot is `41b0886d05a733a0808af26b8b616ff1c21363e4` dated 2026-11-30. This is a capability reference, not a claim that every supported OS ships that version. Check the installed binary with `gpg --version` and `gpg --dump-options`. `gpgsm` handles CMS/X.509 and is a separate interface; this file covers OpenPGP.

## Cheatsheet

Examples are upstream commands, not Lurker commands. They were not executed. `FPR` means a verified full fingerprint; `SIGNER_FPR` identifies the signing key and `RECIPIENT_FPR` the encryption recipient.

```sh
# Discover available algorithms and keys
gpg --version
gpg --with-colons --list-config curve
gpg --with-colons --with-subkey-fingerprint --list-keys
gpg --list-secret-keys
gpg --show-keys public.asc

# File encryption: public-key, passphrase, or either credential
gpg --output file.gpg --recipient RECIPIENT_FPR --encrypt file
gpg --output file.gpg --symmetric file
gpg --output file.gpg --recipient RECIPIENT_FPR --encrypt --symmetric file
gpg --output file --decrypt file.gpg

# Message/file signing and verification
gpg --local-user SIGNER_FPR --output file.sig --detach-sign file
gpg --verify file.sig file
gpg --local-user SIGNER_FPR --armor --output text.asc --clear-sign text.txt
gpg --local-user SIGNER_FPR --recipient RECIPIENT_FPR --sign --encrypt file

# Generate and maintain keys; passphrase entry uses the normal agent/Pinentry
gpg --full-generate-key
gpg --quick-generate-key 'Alice <alice@example.org>' ed25519 cert,sign 1y
gpg --quick-add-key FPR cv25519 encr 1y
gpg --quick-set-expire FPR 2y
gpg --change-passphrase FPR
gpg --armor --output public.asc --export FPR
gpg --import public.asc

# Certify another person's verified public-key/user-ID binding
gpg --local-user SIGNER_FPR --quick-sign-key TARGET_FPR 'Bob <bob@example.org>'
gpg --local-user SIGNER_FPR --quick-lsign-key TARGET_FPR
gpg --check-signatures TARGET_FPR
```

The combined `--encrypt --symmetric` example creates alternative ways to decrypt, not a requirement to supply both credentials. Signing additionally requires the signing private key.

## Action reference

`gpg` expresses actions as long options. Most invocations select one action; documented combinations include signing, public-key encryption and passphrase encryption. Put options before positional filenames; `--` terminates option parsing.

| Action | Parameters and result |
| --- | --- |
| `--encrypt`, `-e` | Encrypt a file/stdin to recipients chosen by `--recipient` and related options. |
| `--symmetric`, `-c` | Encrypt using a passphrase-derived key; combinable with `--encrypt` and/or `--sign`. |
| `--decrypt`, `-d` | Decrypt to stdout or `--output`; also verifies an enclosed signature. |
| `--sign`, `-s` | Produce an embedded signed message; combinable with encryption. |
| `--detach-sign`, `-b` | Separate signature; `--armor` optionally emits text armor. |
| `--clear-sign`, `--clearsign` | Human-readable signed text. Text canonicalization means this is unsuitable for preserving arbitrary bytes. |
| `--verify SIGNATURE [DATA]` | Verify a signed message, or a detached signature with its explicit data file. `--assert-signer FPR` can constrain the expected signer on versions supporting it. |
| `--add-recipients`, `--change-recipients` | Rewrite recipient session-key packets with `--recipient` selections without decrypting the bulk payload. The latter removes prior recipients; both remove symmetric session-key packets. Newer-version capability. |
| `--multifile`, `--encrypt-files`, `--decrypt-files`, `--verify-files` | Process separate files. Multifile verification does not support detached signatures. |
| `--store` | Literal-data packet only; no encryption or signature. |
| `--list-keys`, `-k`; `--list-secret-keys`, `-K` | List public or locally known secret keys, optionally filtered by key selectors. |
| `--show-keys FILE` | Inspect key material in a file without importing it. |
| `--fingerprint [KEY]` | Display key fingerprints; combine listing with `--with-subkey-fingerprint` to identify subkeys. |
| `--check-signatures`, `--check-sigs` | List keys and verify their certifications/signatures. |
| `--list-packets [FILE]` | Inspect OpenPGP packets; diagnostic rather than a stable application protocol. |
| `--generate-key`, `--gen-key` | Interactive generation using current defaults; creates a revocation certificate under `openpgp-revocs.d`. Batch generation accepts a parameter file. |
| `--full-generate-key`, `--full-gen-key` | More complete interactive algorithm, size/curve, identity and expiry choices. `--expert` reveals additional choices. |
| `--quick-generate-key UID [ALGO [USAGE [EXPIRE]]]` | Direct key generation. Explicit algorithm/usage can mean primary-key-only creation. `default default EXPIRE` retains the ordinary primary/subkey combination. |
| `--quick-add-key FPR [ALGO [USAGE [EXPIRE]]]` | Add a subkey; e.g. `rsa4096`, `ed25519`, `cv25519`, subject to installed support and compatible usage. |
| `--quick-add-adsk FPR ADSK_FPR` | Add an additional decryption subkey reference. This deliberately grants another decryption route; it is not a signature-only relationship. |
| `--quick-set-expire FPR EXPIRE [SUBFPRS...]` | Update primary-key expiry or selected subkeys. A quoted `'*'` selects eligible non-revoked, non-expired subkeys. `0` removes expiry. |
| `--quick-add-uid KEY NEW_UID` | Add an identity. |
| `--quick-revoke-uid KEY UID` | Revoke an identity. |
| `--quick-set-primary-uid KEY UID` | Select the primary identity. |
| `--quick-update-pref KEY` | Update identity preferences to configured defaults. |
| `--change-passphrase KEY`, `--passwd KEY` | Change private-key protection; does not replace the public/private keypair or re-encrypt existing messages. |
| `--sign-key KEY`, `--lsign-key KEY` | Certify public-key identities; `lsign` marks certifications non-exportable by default. |
| `--quick-sign-key FPR [UIDS...]`, `--quick-lsign-key FPR [UIDS...]` | Certify specified identities without the interactive edit menu; restrict by full target fingerprint. |
| `--quick-tsign-key FPR TRUSTSPEC [UIDS...]` | Current-source trust-signature operation. Version-gate it; this is certification plus introducer delegation. |
| `--quick-revoke-sig FPR SIGNING_FPR [UIDS...]` | Revoke certifications made by the named signing key. |
| `--generate-revocation KEY`, `--gen-revoke KEY` | Generate a revocation certificate. Importing/merging it applies the revocation; exporting/publishing distributes the change. |
| `--generate-designated-revocation KEY`, `--desig-revoke KEY` | Generate a certificate using an authorized designated revoker. |
| `--edit-key KEY` | Interactive key, identity, certification, trust and hardware-token management; subcommands below. |
| `--import FILE` | Merge public keys, protected secret keys or revocation material into local state. `--import-options` and `--import-filter` control selection. |
| `--export [KEYS...]` | Export public keys; `--armor`, `--output`, `--export-options` and `--export-filter` shape the result. |
| `--export-secret-keys [KEYS...]` | Export secret material. `--export-options backup` retains GnuPG backup metadata. |
| `--export-secret-subkeys [KEYS...]` | Export usable secret subkeys while making the primary secret component unusable in that exported copy. |
| `--export-ssh-key KEY` | Export the selected authentication-capable public key in SSH format. This does not convert GPG signatures to SSH signatures. |
| `--delete-keys KEY`; `--delete-secret-keys KEY`; `--delete-secret-and-public-key KEY` | Remove local public, secret or both components. Deletion does not revoke copies held elsewhere. |
| `--locate-keys UID`; `--locate-external-keys UID` | Locate keys using configured discovery mechanisms; the external form forces external lookup. |
| `--receive-keys FPRS`, `--recv-keys FPRS` | Fetch from a configured keyserver. |
| `--send-keys FPRS` | Publish public keys/certifications to a keyserver; external side effect. |
| `--refresh-keys [KEYS...]`; `--search-keys TERMS`; `--fetch-keys URIS` | Refresh, search or fetch remote key material. |
| `--export-ownertrust`; `--import-ownertrust` | Back up/restore local ownertrust assignments separately from public-key export. |
| `--update-trustdb`; `--check-trustdb` | Recompute or check the local trust database. |
| `--quick-set-ownertrust KEY VALUE`; `--tofu-policy POLICY KEYS` | Update local trust policy; quick ownertrust is a newer-source command. |
| `--card-status`; `--card-edit`, `--edit-card`; `--change-pin` | Inspect/manage supported smartcards and PINs, separately from file passphrases. |
| `--print-md ALGO [FILES...]`, `--print-mds` | Digest file data. This is hashing, not signing or certification. |
| `--enarmor`; `--dearmor` | Encode/decode ASCII armor without encryption. |
| `--version`; `--help`; `--dump-options`; `--list-config` | Discover installed algorithms/options and configuration values. |

### `--edit-key` subcommands

| Purpose | Subcommands |
| --- | --- |
| Selection and inspection | `uid N`, `key N`, `check`, `pref`, `showpref`, `showphoto` |
| Certification | `sign`, `lsign`, `nrsign`, `tsign`, `delsig`, `revsig`; prefixes can combine local/non-revocable/trust characteristics |
| Identities | `adduid`, `addphoto`, `deluid`, `revuid`, `primary` |
| Preferences and annotations | `setpref`, `keyserver`, `notation` |
| Subkeys and lifecycle | `addkey`, `delkey`, `revkey`, `expire`, `passwd`, `change-usage`, `cross-certify` |
| Delegation and local trust | `addrevoker`, `addadsk`, `trust`, `enable`, `disable` |
| Hardware-backed keys | `addcardkey`, `keytocard`, `bkuptocard FILE`, `keytotpm`; availability depends on build/hardware |
| Cleanup and persistence | `clean`, `minimize`, `save`, `quit` |

Removing a certification, identity or subkey from the local keyring cannot retract already distributed copies. Use the corresponding revocation operation when the change must be communicated. Hardware transfer may replace local secret material with a card/TPM reference; keep an appropriate backup before doing so.

## Parameters and cryptographic choices

| Parameter | Selection and limitations |
| --- | --- |
| `--recipient KEY`, `-r KEY` | Repeat for multiple recipients; full verified fingerprints avoid ambiguous identity matching. |
| `--recipient-file FILE` | Encrypt using public material from a file without importing it. |
| `--hidden-recipient KEY`, `-R KEY`; `--hidden-recipient-file FILE` | Omit identifying recipient key IDs in corresponding packets. This does not hide all message metadata. |
| `--encrypt-to KEY`; `--no-encrypt-to` | Add or suppress configured self/extra recipients. |
| `--local-user KEY`, `-u KEY`; `--default-key KEY` | Select a signing private key. Appending `!` to an exact subkey fingerprint forces that key rather than automatic subkey selection. |
| `--try-secret-key KEY`; `--try-all-secrets` | Control trial decryption, especially hidden recipients. |
| `--cipher-algo NAME` | Force the payload cipher, e.g. `AES` (128-bit), `AES192`, `AES256` or `TWOFISH` where installed. Algorithm names encode symmetric key size; there is no independent generic payload-key-bit flag. Can override recipient compatibility. |
| `--personal-cipher-preferences LIST` | Rank acceptable payload ciphers while respecting recipient capability intersection. |
| `--digest-algo NAME` | Choose the digest for message signatures, e.g. SHA256 or SHA512; distinct from the passphrase KDF digest. |
| `--cert-digest-algo NAME` | Choose the digest used in public-key certifications. Public-key algorithm compatibility still applies. |
| `--personal-digest-preferences LIST` | Preferred signature digests, with compatibility negotiation. |
| `--compress-algo none\|zip\|zlib\|bzip2` | Payload compression. `--compress-level N`/`-z N` and `--bzip2-compress-level N` tune compression effort. |
| `--personal-compress-preferences LIST` | Rank compression choices compatible with recipients. |
| `--default-preference-list LIST`; edit `setpref` | Set advertised preferences carried in a key's identity self-signatures; does not re-encrypt prior files. |
| `--s2k-mode N` | Symmetric-passphrase string-to-key mode. Documented modes: `0` simple, `1` salted, `3` iterated and salted (default). The first two are legacy choices. |
| `--s2k-digest-algo NAME` | Digest for passphrase derivation. The reviewed manual gives SHA-1 as default; that statement is about S2K, not the default signature digest. |
| `--s2k-cipher-algo NAME` | Fallback cipher for passphrase encryption when other cipher preferences/overrides are absent. |
| `--s2k-count N` | Iterated-S2K encoded byte-count work factor, **not simply a PBKDF2 iteration count**. Accepted range 1024–65011712; unsupported intermediate values round upward. Default calibrated through the agent. Applies to mode 3. |
| `--use-ocb-sym` | Request OCB authenticated encryption for symmetric-only messages on supporting versions. |
| `--force-ocb` | Force OCB instead of preference-selected CFB+MDC; requires compatible readers. `--force-aead` is a deprecated alias in the reviewed source. |
| `--chunk-size N` | OCB plaintext chunk size `2^N` bytes, documented normal range 6–22. This is not a key size or hash length. |
| `--default-new-key-algo STRING` | Default public-key/subkey algorithm configuration. Explicit quick-generation arguments or full interactive generation provide per-key choices. |
| Quick key `ALGO`, `USAGE`, `EXPIRE` | Examples: `rsa4096`, `ed25519`, `cv25519`; `cert`, `sign`, `auth`, `encr` according to algorithm; `1y`, ISO date, `never`. RSA bits and ECC curve names select different kinds of public-key parameters. |
| `--require-pqc-encryption`; quick algorithm `pqc` | Present in current upstream source. Hybrid/post-quantum encryption availability and algorithm names depend on GnuPG/Libgcrypt versions; not a portable 2.4 baseline. |
| `--homedir DIR`; `--options FILE`; `--no-options` | Select local state and configuration. Isolation requires managing both GnuPG home and the agent/keybox behavior, not only suppressing `gpg.conf`. |
| `--armor`, `-a`; `--output FILE`, `-o FILE` | Text armor and explicit output destination. `-` means stdout. |
| `--set-filename STRING`; `--max-output BYTES` | Control embedded filename metadata and bound decoded output. Embedded filenames should not determine trusted output paths. |

**No generic hash-output-size knob.** Selecting SHA256 versus SHA512 selects fixed 256- versus 512-bit digest output. Signature digest, passphrase S2K digest, symmetric cipher key bits, RSA modulus bits and ECC curve parameters are separate choices. They cannot be substituted for one another.

**Argon2:** the reviewed upstream `gpg.texi` documents S2K modes 0/1/3 and exposes no Argon2 memory/time/parallelism CLI parameters. Do not infer an available GnuPG CLI switch from RFC 9580's Argon2 S2K definition or another OpenPGP implementation. Recheck the actual target version before expanding this statement beyond this source snapshot.

Agent-managed local secret-key protection has its own calibration/configuration. File-message `--s2k-*` parameters must not be presented as a complete control surface for how every locally stored private key is protected.

## Signing, certification and trust

- **Message signature:** a private signing key signs file/message content. `--verify` checks the signature with the public key. A good signature establishes the key relationship; the verifier still needs an authenticated signer identity and acceptable policy.
- **Key certification:** `--sign-key`/`--quick-sign-key` signs a public key plus selected user-ID binding. It is an identity assertion about that binding, not encryption and not signing a private-key file.
- **Local certification:** `--lsign-key` is normally kept local. Exporting local signatures is possible only through an explicit export option, so “local” should not be described as cryptographically impossible to export.
- **Self-signature/subkey binding:** key and preference maintenance creates signatures by the primary key to bind identities/subkeys and their capabilities.
- **Ownertrust:** your local judgment of another key holder's reliability as an introducer. `trust`/ownertrust import does not itself publish a public certification. Trust signatures (`tsign`) are a separate mechanism for signed delegation.
- **Revocation:** a signed withdrawal of a key, identity, subkey or certification. Local deletion alone does not perform revocation.

Signing and encryption keys can have different capabilities. An encryption-only subkey cannot be assumed to certify other keys. User identity/fingerprint checks should precede certification. Refreshing keys helps obtain revocations but does not authenticate a newly discovered identity automatically.

## Scripting interface

| Option | Use |
| --- | --- |
| `--batch`, `--no-tty` | Disable interactive command questions/TTY use; private-key agent/Pinentry behavior still requires explicit handling. |
| `--pinentry-mode loopback` | Let the caller supply passphrases, when allowed by the agent; otherwise normal Pinentry provides private-key prompts. |
| `--passphrase-fd N` | Read the first line from an inherited descriptor. With modern GnuPG, combine with batch mode and loopback as appropriate. Keep input data on a different descriptor. |
| `--passphrase-file FILE` | Alternative first-line passphrase source; creates a secret-file handling obligation. Avoid literal `--passphrase SECRET` in argv. |
| `--status-fd N` | Machine status channel, separate from plaintext/ciphertext output and human diagnostic stderr. |
| `--with-colons` | Stable key-listing format; do not parse human key listings. |
| `--command-fd N` | Structured dialog input paired with status output; quick commands are simpler for supported key operations. |
| `--no-auto-key-retrieve`, `--auto-key-locate clear` | Suppress implicit online discovery for a controlled local-key workflow. |
| `--no-symkey-cache` | Avoid relying on cached passphrase credentials for symmetric messages. |

Check exit status **and** relevant status records. For signatures, match `VALIDSIG` fingerprints and expected signer policy; human “good signature” text alone is insufficient. Decryption output must remain unpublished until successful integrity/decryption completion. `--dry-run` is explicitly incomplete upstream and is not a guarantee that an arbitrary invocation has no side effects.

## Lurker integration boundary

Current Lurker exposes `encrypt --type gnupg`, `decrypt --type gnupg` and `keys --type gnupg`. It uses installed `gpg`/`gpg2` as the login user. It does **not** expose GPG signing, verification, key generation, certification, revocation, keyserver operations, or low-level crypto selection.

The adapter accepts full 40/64-hex fingerprints or recipient public-key files, supports passphrase/public-key encryption together as alternative decryption routes, uses the ordinary local keyring/agent for private-key decryption, disables implicit key retrieval, suppresses compression and the embedded original filename, and publishes through private output staging. Its GnuPG `--key-file` input contains a **first-line passphrase**, not arbitrary binary entropy as in LUKS/VeraCrypt keyfiles. Explicit passphrase decryption uses an isolated temporary GnuPG home to avoid silently succeeding through another local private key.

Local implementation evidence: `crates/lurker-cli/src/file_cli.rs`, `crates/lurker-core/src/file_crypto/gpg.rs`, and `DIRECTIVES/PLAN/FILE_ENCRYPTION.md`. The upstream actions cataloged here are research, not newly approved Lurker features or defaults.

## Sources

Primary source snapshot, used for the action/parameter tables and version-sensitive distinctions:

- https://github.com/gpg/gnupg/blob/41b0886d05a733a0808af26b8b616ff1c21363e4/doc/gpg.texi
- https://github.com/gpg/gnupg/blob/41b0886d05a733a0808af26b8b616ff1c21363e4/doc/DETAILS

Upstream manual navigation and cross-checks, retrieved 2026-12-01:

- https://www.gnupg.org/documentation/manuals/gnupg/Invoking-GPG.html
- https://www.gnupg.org/documentation/manuals/gnupg/Operational-GPG-Commands.html
- https://www.gnupg.org/documentation/manuals/gnupg/OpenPGP-Key-Management.html
- https://www.gnupg.org/documentation/manuals/gnupg/OpenPGP-Options.html
- https://www.gnupg.org/documentation/manuals/gnupg/GPG-Esoteric-Options.html

No keys were generated/imported, no keyring was changed and no encryption or signing operation was run for this research.
