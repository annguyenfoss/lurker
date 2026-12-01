# Encryption CLI research

One reference per upstream tool used by Lurker's implemented encryption methods.
Researched on 2026-12-01. Each reference contains a command cheatsheet, action
and parameter details, cryptographic choices, credential and recovery operations,
source references, and the boundary between upstream functionality and Lurker.

Open the [HTML parameter comparison](report.html) for three searchable tables:
disk/partition/container, directory, and file encryption. The first two columns
name each functional parameter group and briefly explain it. The third maps
Lurker's current CLI actions and parameters, with brief notes on gaps or naming
quirks; the remaining columns compare the encryption methods. The report is
self-contained and works offline. The references below provide the detailed
evidence and version limits.

This is capability research, not a proposal to expose every option in Lurker.
Existing product policies and fixed profiles in `DIRECTIVES/LLM/ENCRYPTION.md`
remain authoritative. Examples describe upstream tools, not `lurker` commands.

## References

| Lurker method | Tool reference | Coverage |
| --- | --- | --- |
| LUKS1 and LUKS2 | [cryptsetup](cryptsetup.md) | Format, open/close, inspect, credentials, tokens, headers, conversion and reencryption; format/version differences |
| VeraCrypt | [VeraCrypt](veracrypt.md) | Unix and Windows CLI, ciphers, PRFs/KDFs, PIM, keyfiles, hidden volumes and header recovery |
| VeraCrypt on DragonFly | [tcplay](tcplay.md) | Native tcplay, upstream/fork differences, and Lurker's restricted wrapper |
| Apple Encrypted Disk Image | [hdiutil](hdiutil.md) | Encrypted image creation, attachment, conversion, password changes and maintenance |
| APFS Encrypted | [diskutil APFS](diskutil-apfs.md) | Encrypted data volumes, crypto users, passwords, unlock/lock and recovery |
| GELI | [geli](geli.md) | Provider lifecycle, cipher/authentication profiles, key slots and metadata recovery |
| softraid CRYPTO and RAID1C | [bioctl / softraid](softraid.md) | Encrypted volumes and mirrors, passwords, keydisks and lifecycle |
| CGD | [cgdconfig](cgd.md) | Device lifecycle, parameter files, algorithms, KDFs and verification |
| PEFS | [pefs](pefs.md) | Mounts, resident keys, keychains, derivation and filename operations |
| gocryptfs | [gocryptfs](gocryptfs.md) | Initialization, mounting, reverse mode, credentials, inspection and crypto options |
| CryFS | [CryFS](cryfs.md) | Stable 1.x lifecycle, configuration, ciphers, integrity state and maintenance |
| Cryptomator | [Cryptomator](cryptomator.md) | Released CLI versus development CLI, vault format and Lurker's Java adapter |
| age | [age](age.md) | Encryption, identities, recipients, key generation and plugins; no native signing |
| GnuPG / OpenPGP | [GnuPG](gnupg.md) | Encryption, message signatures, key certification, subkeys, revocation and trust |
| OpenSSL CMS | [OpenSSL](openssl.md) | CMS encryption/signatures, key generation, CSRs, certificate issuance and verification |

LUKS1/LUKS2 share a tool reference, as do softraid CRYPTO/RAID1C. Differences
are documented within those files. tcplay has its own reference because its CLI
and compatibility differ from VeraCrypt. Planned-only securefs, BitLocker and
EFS are excluded. Filesystem formatters and mount utilities are mentioned where
needed but are not separate encryption methods.

## Reading the parameters

- **Cipher and mode** select encryption primitives and their construction.
- **Key size** is measured in bits. XTS commonly combines two component keys;
  a reported 512-bit XTS key commonly means two 256-bit keys.
- **Hash/PRF selection** is distinct from encryption key size. A named hash
  usually has a fixed output size; a tool does not necessarily offer a separate
  "hash size" parameter.
- **KDF cost** can involve iterations, memory and parallelism. Available controls
  differ by format and version; cryptsetup's flags are not universal.
- **Signing** a message, certifying an OpenPGP key, and issuing an X.509
  certificate are different operations. The age reference records the absence
  of a native signing or certification interface.

Each file identifies its source/version scope. Newer upstream options are not
evidence that Lurker's pinned engine or an older OS tool accepts them. Research
uses manuals, source and read-only help; command examples have not been qualified
by creating volumes or changing real keys. State-changing examples require
disposable inputs and appropriate backups when used.
