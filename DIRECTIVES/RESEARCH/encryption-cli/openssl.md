# OpenSSL — CMS, keys, signatures and certificates

Checked **2026-12-01**. Scope: upstream OpenSSL **3.5** manuals, **4.1** additions, and read-only `-help` from this host's OpenSSL **4.1.0**. This is a capability reference, not a proposal to expose every option in Lurker. Commands below are examples, not executed qualification tests. Available algorithms depend on the exact build, providers and security policy. LibreSSL is a different implementation and is not assumed compatible.

## Cheatsheet

Placeholders such as `message.bin`, `recipient.pem` and `ca.cnf` must be replaced with your own files. Output commands create or replace their named output files.

```sh
# Discover the installed interface and algorithms.
openssl version -a
openssl cms -help
openssl list -cipher-algorithms
openssl list -digest-algorithms
openssl list -public-key-algorithms
openssl list -kdf-algorithms
openssl list -providers

# CMS recipient envelope: authenticated content encryption, DER-family output.
openssl cms -encrypt -binary -aes-256-gcm -stream -outform DER \
  -in message.bin -out message.cms -recip recipient.pem
openssl cms -decrypt -binary -inform DER -in message.cms \
  -recip recipient.pem -inkey recipient.key -out recovered.bin
openssl cms -cmsout -inform DER -in message.cms -print -noout

# A detached CMS signature; verify the data AND certificate chain.
openssl cms -sign -binary -in message.bin -signer signer.pem \
  -inkey signer.key -md sha256 -outform DER -out message.p7s
openssl cms -verify -binary -inform DER -in message.p7s \
  -content message.bin -CAfile trust-anchors.pem -out verified.bin

# Generate an encrypted private key, then derive its public part.
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 \
  -aes-256-cbc -out identity.key
openssl pkey -in identity.key -pubout -out identity.pub
openssl pkey -in identity.key -check -noout

# Sign/verify a file with an RSA or EC key, without a CMS envelope.
openssl dgst -sha256 -sign identity.key -out message.sig message.bin
openssl dgst -sha256 -verify identity.pub -signature message.sig message.bin

# Ed25519 example: do not force an external digest selector.
openssl pkeyutl -sign -rawin -inkey ed25519.key -in message.bin -out message.sig
openssl pkeyutl -verify -rawin -pubin -inkey ed25519.pub \
  -in message.bin -sigfile message.sig

# A CSR proves possession of the corresponding private key.
openssl req -new -key identity.key -subj '/CN=Example' -out identity.csr
openssl req -in identity.csr -verify -noout

# Self-signed certificate: this does not establish external trust.
openssl req -new -x509 -key identity.key -subj '/CN=Example' \
  -days 365 -out identity.pem

# Issue a certificate using an existing CA and explicit extension policy.
openssl x509 -req -in identity.csr -CA ca.pem -CAkey ca.key \
  -CAcreateserial -days 365 -sha256 -extfile leaf.cnf \
  -extensions leaf -out identity.pem
openssl verify -CAfile ca.pem identity.pem
```

A CA certificate must authorize certificate signing; the leaf's extensions must match its intended use. A CSR's requested extensions are inputs to policy, not authority to grant arbitrary CA privileges.

## CMS action inventory

`openssl cms ACTION [OPTIONS]`. CMS is a structured message format; `cms` is not a general-purpose keystore.

| Action | Purpose and principal parameters |
| --- | --- |
| `-encrypt` / `-decrypt` | Recipient envelope; certificates with `-recip`, private key `-inkey`, content cipher such as `-aes-256-gcm`, and credential controls below |
| `-sign` / `-verify` | SignedData; signer certificate/key, digest and trust-chain options |
| `-resign` | Add a signer to existing SignedData; reuses an appropriate existing digest rather than necessarily reading the original data |
| `-sign_receipt` / `-verify_receipt FILE` | Generate/check CMS signed receipts; receipt requests are added while signing |
| `-digest_create` / `-digest_verify` | DigestedData; integrity against a stored digest, without authenticated signer identity |
| `-data_create` / `-data_out` | Wrap/extract Data; no encryption or signature |
| `-EncryptedData_encrypt` / `-EncryptedData_decrypt` | Content encryption with a directly supplied shared key; no recipient-key distribution envelope |
| `-compress` / `-uncompress` | CompressedData; requires build support, separate from encryption |
| `-cmsout` | Parse/re-encode a CMS object; add `-print`, `-noout`, `-certsout FILE` for inspection/extraction |

These actions are independently selected, not an automatic sign-and-encrypt pipeline. `-digest HEX` is a precomputed-digest input for supported signing operations, **not** a digest-algorithm selector. Use `-md NAME` for the latter. Sources: the versioned CMS manuals listed below.

### CMS parameters

| Area | Parameters and distinctions |
| --- | --- |
| Files and encoding | `-in`, `-out`, `-inform DER\|PEM\|SMIME`, `-outform`, `-rctform`; default message encoding is S/MIME, not DER |
| Binary fidelity | `-binary` avoids text canonicalization; `-crlfeol`, `-asciicrlf`, `-text` are text/MIME processing controls |
| Streaming | `-stream` / `-indef`, `-noindef`; streamed ASN.1 uses indefinite lengths (BER), even with the `DER` output selector |
| Certificate recipient | Repeat `-recip CERT`; trailing certificate operands are another encryption form. Use `-keyopt NAME:VALUE` after the relevant recipient for controls such as RSA-OAEP |
| Shared-key recipient | `-secretkey HEX`, `-secretkeyid HEX`; the supplied key can wrap the generated content key in a KEK recipient. This differs from directly keyed EncryptedData |
| Password recipient | `-pwri_password PASSWORD`; 4.1 `-kekcipher CIPHER` selects a non-AEAD password-wrapping cipher when content uses AEAD. This password option takes a literal value, not the generic `file:` passphrase-source syntax |
| Key-agreement wrapping | `-wrap CIPHER`, `-aes128-wrap`, `-aes192-wrap`, `-aes256-wrap`, build-dependent `-des3-wrap` |
| KEM recipients | `-recip_kdf NAME`, `-recip_ukm HEX` appeared in 3.6; algorithm/provider and CMS-recipient support must all be present |
| Private-key loading | `-inkey FILE_OR_URI`, `-keyform`, `-passin SOURCE`; `-originator CERT` participates in supported key-agreement decryption |
| Signers | Repeat `-signer CERT` with its `-inkey KEY`; `-certfile FILE` supplies additional certificates; `-md DIGEST`, `-keyopt` customize compatible signing algorithms |
| Signature form | Detached by default; `-nodetach` embeds the content. `-cades` adds/checks CAdES signing-certificate attributes |
| Signature attributes | `-nocerts`, `-noattr`, `-nosmimecap`, `-no_signing_time`; stripping attributes changes interoperability and available algorithm combinations |
| Detached verification | `-content FILE`; `-signer FILE` is an output of verified signers when verifying, unlike its input role when signing |
| Trust | `-CAfile`, `-CApath`, `-CAstore`, `-certfile`, `-nointern`; standard validation controls include `-purpose`, `-auth_level`, `-attime`, `-crl_check`, `-crl_check_all`, `-x509_strict` |
| Verification bypasses | `-noverify` skips certificate trust verification; `-nosigs`, `-no_content_verify`, `-no_attr_verify` skip corresponding cryptographic checks. A successful bypassed check is not full verification |
| Multiple signers | Normally require every signature to verify; `-verify_partial` permits partial success in 4.1. `-verify_retcode` requests verification-specific failure codes |
| Receipts | `-receipt_request_all`, `-receipt_request_first`, `-receipt_request_from`, `-receipt_request_to`, `-receipt_request_print` |
| Presentation | `-to`, `-from`, `-subject`, `-nameopt`, `-econtent_type`, `-keyid`; MIME headers alone do not supply signer authentication |

The local 4.1 help confirms this parameter inventory. The CMS manual records AES-GCM as its supported AEAD family. Choosing an available EVP cipher does not guarantee CMS support for that cipher. GCM provides authenticated ciphertext, but an ordinary recipient envelope does **not** authenticate a named sender. Signing is separate.

## Key and signature operations outside CMS

| Command/action | Main parameters | Meaning |
| --- | --- | --- |
| `genpkey` | `-algorithm`, repeated `-pkeyopt NAME:VALUE`, `-paramfile`, `-genparam`, `-out`, `-outform`, `-pass`, cipher selector | Generate a key or domain parameters; a cipher selector encrypts the serialized private key, not future message contents |
| `pkey` | `-in`, `-pubin`, `-pubout`, `-check`, `-pubcheck`, `-text`, `-text_pub`, `-noout`, `-outform`, cipher selector, `-passin`, `-passout` | Inspect/check/convert a key, extract its public part, or change its storage protection; no certificate issuance |
| `pkeyutl -sign/-verify` | `-inkey`, `-pubin`/`-certin`, `-rawin`, `-digest`, `-sigfile`, `-pkeyopt`, `-passin` | Low-level signatures; raw-message versus already-digested input must be explicit |
| `pkeyutl -verifyrecover` | RSA key and signature input | Recover the supported signature payload; not ordinary file-signature verification |
| `pkeyutl -encrypt/-decrypt` | `-pkeyopt rsa_padding_mode:oaep`, `rsa_oaep_md:sha256`, relevant key | Direct public-key operation on small inputs; not a substitute for an arbitrary-length file envelope |
| `pkeyutl -derive` | `-peerkey`, `-kdf`, `-kdflen`, algorithm-specific `-pkeyopt` | Derive shared material with compatible own/peer keys |
| `pkeyutl -encap/-decap` | `-out`, `-secret`, key and optional `-kemop` | KEM ciphertext and shared-secret operations; not a self-contained encrypted-file format |
| `dgst` | `-sha256` or another digest, `-sign`, `-verify`, `-signature`, `-sigopt`, `-binary`/`-hex` | Hash a file or create/verify a simple signature; no certificate chain is embedded or validated |
| `mac` | `-macopt`, `-digest`, `-cipher`, algorithm name | Keyed authentication such as HMAC; all key holders can create tags, unlike public-key signatures |
| `pkcs8` | `-topk8`, `-v2 CIPHER`, `-v2prf PRF`, `-iter N`, `-saltlen N`, `-scrypt`, `-scrypt_N/r/p` | Protect/convert a private-key container; key-file KDF parameters do not alter a CMS envelope's password KDF |

The `genpkey` algorithm determines its generation parameters. Examples include RSA `rsa_keygen_bits`, `rsa_keygen_pubexp`; RSA-PSS restrictions; EC `ec_paramgen_curve` and encoding; fixed-size Ed25519/X25519 algorithms; and version/provider-specific ML-DSA, ML-KEM and SLH-DSA families. Encryption, signature and key-agreement algorithms are not interchangeable.

In 3.5+, `pkeyutl -digest` implies `-rawin`, and EdDSA implicitly uses raw input. Earlier versions require explicit `-rawin` for these workflows. Do not request a pluggable external digest for ordinary Ed25519/Ed448. `dgst` one-shot signature support and size limits depend on release; the portable Ed25519 example above uses `pkeyutl`.

## Certificate and public-key signing

“Signing a key” in this workflow normally means issuing an **X.509 certificate** that binds a public key to an identity and usage constraints. It does not mean signing or sharing the private-key file.

| Command/action | Parameters to research/use |
| --- | --- |
| `req -new` | Existing `-key` or `-newkey ALGORITHM`, `-pkeyopt`, `-keyout`, `-subj`, `-config`, `-section`, `-addext`, `-extensions`, digest selector, `-sigopt`; creates a signed CSR |
| `req -verify` | Verify the CSR's self-signature; does not establish trusted identity |
| `req -x509` | Create a self-signed certificate, or supported issuer mode with `-CA`/`-CAkey`; `-days`, validity dates, `-set_serial`, extensions, `-copy_extensions` |
| `x509 -req` | Sign a CSR with `-CA`/`-CAkey` or self-sign using `-key`; `-CAserial`, `-CAcreateserial`, `-set_serial`, validity, digest, `-extfile`, `-extensions` |
| `x509` inspection | `-text`, `-noout`, `-pubkey`, `-subject`, `-issuer`, `-serial`, `-dates`, `-fingerprint`, `-checkend`, `-checkhost`, `-checkemail`, `-checkip` |
| `ca` issuance | `-config`, `-name`/`-section`, `-policy`, `-in`/`-infiles`, `-cert`, `-keyfile`, `-md`, `-extensions`, `-extfile`, validity, `-batch`; maintains issuance database/serial state |
| `ca` lifecycle | `-revoke CERT` plus reason/compromise controls; `-gencrl` plus update validity; `-status SERIAL`, `-updatedb`, `-valid CERT` |
| `verify` | `-CAfile`/`-CApath`/`-CAstore`, `-untrusted`, `-purpose`, `-verify_hostname`/email/IP, `-attime`, `-crl_check`/`-crl_check_all`, `-CRLfile`, `-show_chain`, policy controls |
| `pkcs12` | Parse/export keys and certificates with `-export`, `-inkey`, `-certfile`, `-chain`, `-name`, `-passin`/`-passout`; `-keypbe`, `-certpbe`, `-macalg`, `-iter`, `-macsaltlen` select container protection |

`x509 -CA` is a small issuance interface, not a full CA database. `ca` has shared mutable issuance state and must not be treated as a concurrent database service. `verify` validates according to the supplied trust store and policy; parsing a certificate or checking its fingerprint is different. Revocation checks require explicit configuration and suitable CRL/OCSP evidence; a default successful signature check is not proof of current non-revocation.

## What can be selected?

| Property | Actual selector and limits |
| --- | --- |
| Content cipher and key length | CMS cipher name, e.g. `-aes-128-gcm` / `-aes-256-gcm`; the cipher defines its key length. No universal CMS `--key-size` flag |
| Public/private key algorithm and size | `genpkey -algorithm` plus algorithm-specific `-pkeyopt`; EC curve and PQ parameter sets replace an arbitrary bit count |
| Signature hash | CMS `-md`, `dgst -sha256`, request/certificate digest selector, or applicable `pkeyutl -digest`; compatibility depends on the signing algorithm |
| Hash output length | SHA-256/SHA-512 sizes are fixed. `dgst -xoflen BYTES` controls SHAKE XOF output and is not a generic signing digest-size option |
| Password KDF | Private-key containers have `pkcs8` selectors; `enc` has its own PBKDF controls. CMS password-recipient CLI does not expose a universal PBKDF/hash/iteration suite |
| Standalone derivation | `kdf -keylen BYTES -kdfopt NAME:VALUE KDF_NAME`; parameters such as digest, salt, iterations and memory costs depend on the selected KDF/provider. It does not automatically construct a CMS recipient |
| Public-key padding/wrapping | CMS `-keyopt` / `pkeyutl -pkeyopt`, e.g. RSA padding/digest choices; distinct from content cipher and private-key storage cipher |
| Algorithm availability | `-provider`, `-provider-path`, `-propquery`, configuration; inspect `openssl list`. Legacy algorithm loading and FIPS restrictions change the available set |

Passphrase-source options (`-passin`, `-passout`, `genpkey -pass`) accept forms such as `file:PATH`, `fd:N`, `stdin`, `env:NAME`, or `pass:TEXT` where supported. An interactive prompt or a separately supplied file descriptor avoids embedding the secret in process arguments. `fd:` is not supported on Windows. `cms -pwri_password` and `-secretkey` are literal arguments, so a wrapper should not pass their secrets in argv; Lurker uses a library route for these credentials.

`openssl enc` is a **separate raw symmetric format**. Its selectors include `-CIPHER`, `-e`/`-d`, `-pbkdf2`, `-iter`, `-md`, `-salt`, `-saltlen`, `-S`, `-K`, `-iv`, `-a`. The command does not provide GCM/CCM authenticated encryption. Neither `enc -pbkdf2` nor its digest flags transfer to `cms`.

## Version boundaries and Lurker

- CMS default content encryption changed from 3DES to AES-256-CBC in **3.5**; Lurker explicitly chooses AES-256-GCM, so it does not inherit that default.
- CMS `-recip_kdf`/`-recip_ukm` are **3.6+**; `-verify_partial` is **4.1+**. Engine options were removed in **4.0**; provider-based controls remain.
- Lurker currently exposes file encrypt/decrypt, certificates, a shared AES keyfile, or a passphrase. It does **not** expose signature generation/verification, CSR/certificate issuance, arbitrary cipher/KDF/hash selection, or CA administration.
- Lurker's certificate-only path calls `openssl cms`; password/shared-key paths use matching OpenSSL library APIs. The fixed profile uses AES-256-GCM content encryption; a shared AES keyfile contains 32 raw bytes or 64 hexadecimal digits. Password recipients use the implementation's fixed 1,400,000-iteration PBKDF2-HMAC-SHA1/RFC3211 wrapping parameters, separately from content GCM.
- Lurker creates private staged output before publication. A direct `openssl cms -decrypt -out ...` example does not inherit that application safeguard; do not treat partially produced output as authenticated success before the command completes successfully.

Local evidence: `crates/lurker-core/src/file_crypto/cms.rs`, `cms/library.rs`, `crates/lurker-cli/src/file_cli.rs`. Research and read-only help only; no keys, signatures, ciphertext, mounts or trust stores were changed.

## Sources

The versioned manuals below define the options summarized in their corresponding sections. The 3.5 references provide a maintained baseline; the 4.1 references identify checked newer controls rather than implying every target OS ships 4.1.

- CMS baseline: https://docs.openssl.org/3.5/man1/openssl-cms/
- CMS current/version history: https://docs.openssl.org/4.1/man1/openssl-cms/
- Key generation: https://docs.openssl.org/3.5/man1/openssl-genpkey/
- Key inspection/conversion: https://docs.openssl.org/3.5/man1/openssl-pkey/
- Public-key operations: https://docs.openssl.org/3.5/man1/openssl-pkeyutl/
- Digests and simple signatures: https://docs.openssl.org/3.5/man1/openssl-dgst/
- Requests/self-signed certificates: https://docs.openssl.org/3.5/man1/openssl-req/
- Certificates/micro-CA: https://docs.openssl.org/3.5/man1/openssl-x509/
- CA issuance and revocation: https://docs.openssl.org/3.5/man1/openssl-ca/
- Chain verification: https://docs.openssl.org/3.5/man1/openssl-verify/
- PKCS#12 containers: https://docs.openssl.org/3.5/man1/openssl-pkcs12/
- PKCS#8 protection: https://docs.openssl.org/4.1/man1/openssl-pkcs8/
- Standalone KDFs: https://docs.openssl.org/4.1/man1/openssl-kdf/
- Algorithm discovery/providers: https://docs.openssl.org/4.1/man1/openssl-list/
- Passphrase sources: https://docs.openssl.org/4.1/man1/openssl-passphrase-options/
- Separate `enc` format: https://docs.openssl.org/3.5/man1/openssl-enc/
