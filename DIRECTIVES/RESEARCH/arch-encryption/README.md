# Encryption tools available on Arch Linux and the AUR

Independent package research for Arch Linux x86_64, captured on **25 November 2026 UTC**. This survey catalogs encryption capabilities by what they protect and how the protected data is accessed. It includes package names, versions, project evidence, and workflow limits.

## Catalog

| If you need to protect… | Category and examples |
| --- | --- |
| A disk, partition, logical volume, tape or mountable image | [Block-device and encrypted-container tools](storage.md#disk-and-encrypted-containers) such as dm-crypt/LUKS and VeraCrypt |
| A dataset or selected directories on an existing filesystem | [Native filesystem and dataset encryption](storage.md#native-filesystem-and-dataset-encryption) such as fscrypt and OpenZFS |
| A live directory that can be mounted as a vault | [Mountable encrypted directories](storage.md#mountable-encrypted-directories-and-vaults) such as gocryptfs, CryFS, Cryptomator and securefs |
| A file, stream, message, document, archive or selected media tracks | [File, archive and raw encryption](files.md) such as age, rage, GnuPG, Sequoia, OpenSSL CMS, OpenSSL enc and 7-Zip |
| A backup, sync target, secret, credential, database or communication channel | [Workflow-specific encryption](workflows.md) such as restic, Borg, SOPS, Vault Transit and SQLCipher |
| A workflow driven by another encryption engine | [Encryption frontends and wrappers](storage.md#encryption-frontends-and-orchestration) such as Tomb, ZuluCrypt and SiriKali |
| Data created by an older tool or format | [Obsolete, deprecated, abandoned and migration-only tools](legacy.md), with availability and the reason for each designation |

The [candidate ledger](candidates.md) records packaged tools and relevant upstream projects held out of the main inventory, including beta tools, narrowly scoped readers, lagging recipes and candidates with limited production evidence.

## How to read the results

- **Encryption frontends and wrappers** is the general English label. A GUI frontend provides controls for an engine. An automation wrapper adds workflow logic. An unlock orchestrator manages key release and the steps that open an existing device or vault.
- **Raw cipher or cryptographic toolkit** describes a command that takes keys, ciphers and sometimes nonces or IVs. **File or envelope encryption** describes a reusable ciphertext format with a defined key or recipient workflow. OpenSSL CMS and `openssl enc` are distinct entries because they provide different formats and integrity properties.
- **Directory encryption** can mean a native filesystem directory policy, a mountable overlay, or a one-time encrypted archive of a directory. **Encrypted volume or container** means a mountable address space. Some vendors also use *container* for their document archive format.
- The catalog admits mature tools with a documented stable workflow and convincing evidence of continued usability, or production-oriented tools with current upstream support and a usable packaged release. Evidence includes upstream specifications, maintenance and release history, security documentation, published assessments, and supported compatibility paths. Low release frequency alone is compatible with maturity.
- The status applies to the named version, mode and purpose. For instance, the maintained Cryptomator desktop and its packaged CLI have different release histories. An archive format can offer confidentiality while leaving visible filenames or lacking cryptographic data authentication. A current package build can contain old upstream code.
- `core/` and `extra/` identify official packages. `AUR/` identifies a user-submitted build recipe. AUR dates are recipe update times in UTC. **Orphaned** means there was no registered recipe maintainer. **Flagged outdated** means the recipe carried that flag. These are separate from upstream maintenance and build viability.
- Closely related stable variants appear together where packaging changes how a tool is obtained or used. Shared libraries, bindings, localization, debug packages, ordinary TLS-enabled applications, signing-only tools, password crackers, and cosmetic or duplicate builds are outside the catalog. Database and network entries cover explicit encryption workflows. Historical names checked and absent are labeled as such.
- Package metadata establishes discoverability. Package file lists confirm commands where available. This is a source and package survey. It includes no installation, recovery drill, independent security audit or hands-on reliability test.

## Search coverage and provenance

The initial pass read every record in the current official stable repository file databases and the complete AUR extended metadata dump. Official `any` packages appear in those x86_64 databases. Testing/staging repositories, Arch Linux ARM, derivative repositories and third-party binary repos are outside this capture. AUR includes its listed recipes regardless of the architectures they advertise.

| Dataset | Records | Upstream last-modified UTC | Exact snapshot SHA-256 |
| --- | ---: | --- | --- |
| core | 300 | 2026-11-25 15:19:27 | `32ddc3b161686df1fc40cc250e609d3dbbc4f0ddcd9a26a17f84405b9d9be21d` |
| extra | 15,295 | 2026-11-25 16:34:25 | `bfab5ac1ed186adf13857125f2aa399629ce4a611dfc4dd2e48899119570bf29` |
| multilib | 184 | 2026-11-23 05:38:44 | `23eedd1c418f126d0f3455d4650016f3b004aa026a7b5960184802ee5bae8771` |
| AUR | 126,666 | 2026-11-25 16:34:42 | `36a5df61710731d78cd7acbbf7d5f32673e2a97e4880f9011a274aa9ab8c63fc` |

Live source endpoints used for the capture:

- https://geo.mirror.pkgbuild.com/core/os/x86_64/core.files
- https://geo.mirror.pkgbuild.com/extra/os/x86_64/extra.files
- https://geo.mirror.pkgbuild.com/multilib/os/x86_64/multilib.files
- https://aur.archlinux.org/packages-meta-ext-v1.json.gz

To repeat discovery, read `desc` and `files` entries from each tar archive. Search `%NAME%`, `%DESC%` and the basenames of top-level `usr/bin` and `usr/sbin` entries. Search `Name`, `Description` and `Keywords` in the AUR JSON entries. Compare `Version`, `Maintainer`, `OutOfDate` and `LastModified` before attaching a recipe to an upstream finding. Check `PackageBase` and `URL` to distinguish split packages, forks and stale recipes.

The broad encryption pass matched 220 official and 1,619 AUR records. An adjacent-topic pass matched 153 more official and 2,518 more AUR records. These are discovery hits and include unrelated names and descriptions. The search used case-insensitive expressions covering the following terms:

- Encryption signals such as `encrypt`, `decrypt`, `cryptograph`, `cryptsetup`, `cryptfs`, `luks`, `veracrypt`, `truecrypt`, `bitlocker`, `filevault`, `openpgp`, `pgp`, `gpg`, `s/mime`, `vault`, `keyring`, `keystore`, and password, secret and storage-protection terms.
- Executable names containing `crypt`, `gpg`, `pgp`, `bitlocker`, `fscrypt`, `keyring`, `vault`, `lockbox`, `tcplay` or `fve`. This helps find commands such as `gpgsm` or `ntfsdecrypt` that are named differently from their packages.
- Adjacent terms such as `backup`, `archiver`, `storage`, `chat`, `vpn`, `tunnel`, `wireguard`, `encrypted DNS`, `immutable` and `object store`. Supplemental lookups covered tools whose descriptions name a service, file format, storage system or interface without mentioning encryption.

The ArchWiki storage, security application and backup indexes provided independent discovery leads. Each listed package was checked against the captured metadata. Product capabilities and status use the project's documentation, repository, release history or vendor material where available. Repository indexes have no authoritative encryption-capability field. A workflow behind a generic package description or a name that omits the relevant terms can evade metadata discovery. The census describes the sources searched and the dated results.

- https://wiki.archlinux.org/title/Data-at-rest_encryption
- https://wiki.archlinux.org/title/List_of_applications/Security
- https://wiki.archlinux.org/title/Synchronization_and_backup_programs
- https://wiki.archlinux.org/title/Aurweb_RPC_interface
- https://archlinux.org/packages/
- https://aur.archlinux.org/packages
