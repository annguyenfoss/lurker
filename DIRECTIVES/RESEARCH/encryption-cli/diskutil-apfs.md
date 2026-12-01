# APFS encrypted volumes — diskutil

Research reference, checked **2026-12-01**. Scope is Apple's native `diskutil apfs` interface for encrypted APFS data volumes. This catalogs upstream capabilities; it does not change Lurker's profiles or advertise additional Lurker commands.

## Evidence and version scope

Primary CLI evidence was read directly from Apple's installed tool on Buran, **macOS 27.2.1, build 26B131**: `man diskutil`, `diskutil apfs`, and the no-argument help for the verbs below. The installed manual carries the date 11 June 2024; the OS version identifies the inspected installation, not a claim that every option was introduced in that release. No storage operation was executed. The relevant help and manual agree on the documented encryption verbs; `syncPatchUsers` appears in command help but has no entry in the inspected manual.

To check another macOS release, read `man diskutil`, `diskutil apfs`, and `diskutil apfs VERB` without a target. Undocumented verbs and private framework functions are not part of this inventory.

## Cheatsheet

Replace `CONTAINER`, `VOLUME`, and `USER_UUID` with independently identified devices/UUIDs. Creation, erasure, encryption, and deletion rows describe mutations; they are not discovery commands. Examples use interactive passwords or stdin selectors rather than passwords in command arguments.

```sh
# Inspect devices and encryption state
 diskutil list -plist
 diskutil info -plist VOLUME
 diskutil apfs list -plist
 diskutil apfs listCryptoUsers -plist VOLUME

# Create an encrypted volume in an existing container
 diskutil apfs addVolume CONTAINER APFS Vault -passprompt -nomount

# Unlock without mounting; mount separately
 diskutil apfs unlockVolume VOLUME -user disk -stdinpassphrase -nomount
 diskutil mount VOLUME

# Test a credential without changing lock state
 diskutil apfs unlockVolume VOLUME -user USER_UUID -verify

# Unmount and lock
 diskutil apfs lockVolume VOLUME

# Change the selected user's password; prompts for old and new
 diskutil apfs changePassphrase VOLUME -user disk

# Set or clear a publicly visible password hint
 diskutil apfs setPassphraseHint VOLUME -user disk -hint 'A reminder'
 diskutil apfs setPassphraseHint VOLUME -user disk -clear

# Apply/remove password protection on an existing volume
 diskutil apfs encryptVolume VOLUME -user disk
 diskutil apfs decryptVolume VOLUME -user disk
```

`-stdinpassphrase` selects stdin as the credential transport; it does not itself supply a credential. Ownership/authorization for the affected disks is required in addition to correct credentials. A custom mount point can require root and must already exist.

## Actions and parameters

All APFS actions below start with `diskutil apfs`. Options are action-specific, not global.

| Action | Parameters | Behavior and important constraints |
| --- | --- | --- |
| `list` | `[-plist] [CONTAINER]` | Show APFS containers, volumes, backing stores, encryption and lock/progress state. The container argument restricts output. |
| `listCryptoUsers` | `[-plist] VOLUME` | List crypto-user UUIDs and types. Aliases: `listUsers`, `listCryptoKeys`, `listKeys`. Does not export secret volume keys. |
| `addVolume` | `CONTAINER FILESYSTEM NAME [-passprompt \| -passphrase PASSWORD \| -stdinpassphrase] [-passphraseHint TEXT] [-reserve SIZE] [-quota SIZE] [-role ROLES] [-groupWith OTHER_VOLUME \| -sibling OTHER_VOLUME] [-nomount \| -mountpoint PATH]` | Add a volume; a password option enables encryption at creation. Without it the volume is unencrypted. Adds a Disk crypto user. `APFS` and `APFSX` select ordinary/case-sensitive personalities. Reserve is guaranteed space, quota is a maximum; reserve cannot exceed quota. `-group` abbreviates `-groupWith`. |
| `unlockVolume` | `VOLUME [-user disk \| -user USER_UUID \| -recoverykeychain FILE] [-passphrase PASSWORD \| -stdinpassphrase] [-nomount \| -mountpoint PATH \| -verify] [-systemreadwrite] [-plist]` | Unlocks and normally mounts. Without `-user`, tries all users. `-verify` checks a password without changing locked/unlocked state. `-nomount` separates unlock from mount. `-systemreadwrite` concerns System-role volumes and is not needed for ordinary data vaults. Alias: `unlock`. |
| `lockVolume` | `VOLUME` | Unmounts and locks. Essentially the encrypted-volume form of ordinary unmount; it is not an alternative password revocation mechanism. Alias: `lock`. |
| `changePassphrase` | `VOLUME -user disk\|USER_UUID [-oldPassphrase PASSWORD \| -oldStdinpassphrase] [-newPassphrase PASSWORD \| -newStdinpassphrase]` | Changes that crypto user's password. Missing old/new inputs prompt interactively. Aliases: `changeCryptoUserPassphrase`, `passwd`. The old/new selectors are distinct; do not substitute the generic `-stdinpassphrase` flag. |
| `setPassphraseHint` | `VOLUME -user disk\|USER_UUID (-hint TEXT \| -clear)` | Set or remove the selected user's password hint. Hints can be shown while locked. Aliases: `setCryptoUserPassphraseHint`, `hint`. |
| `encryptVolume` | `VOLUME -user disk\|EXISTING_USER_UUID [-passphrase PASSWORD \| -stdinpassphrase]` | Enable protection on an unencrypted volume, immediately or in the background depending on hardware. An existing user requires its password. If no users exist, `-user disk` can create the initial Disk user with a new password. Aliases: `encrypt`, `enableFileVault`. |
| `decryptVolume` | `VOLUME [-user disk\|EXISTING_USER_UUID \| -recoverykeychain FILE] [-passphrase PASSWORD \| -stdinpassphrase]` | Remove protection, immediately or in the background depending on hardware. Volume must already be unlocked, and this action authenticates again. Defaults to the Disk user if one exists and no user is supplied. Aliases: `decrypt`, `disableFileVault`. |
| `eraseVolume` | `VOLUME -name NAME [password selectors as for addVolume] [-passphraseHint TEXT] [-role ROLES] [-groupWith OTHER_VOLUME \| -sibling OTHER_VOLUME]` | Destroy all contents while retaining a volume in its container. Does **not** preserve encryption state: supply a password selector to encrypt the replacement. Does not inherit quota, reserve, name or role. |
| `deleteVolume` | `VOLUME` | Destroy the volume and its contents. This removes the whole volume, not one credential. |
| `deleteVolumeGroup` | `GROUP_UUID` | Destroy every volume in the group after successful unmounts. Not a credential operation. |
| `syncPatchUsers` | `SYSTEM_ROLE_VOLUME` | Help-only recovery/maintenance interface: copy crypto-user unlock records from a System-role volume to its paired Data-role sibling. Not a general add-user command and not relevant to ordinary standalone data vaults. |

The no-target verb help treats `-verify` as an alternative to mounting selectors. Avoid combining `-verify` with `-nomount` or `-mountpoint` even though the manual formats them in separate groups.

### Related storage operations

These support the volume lifecycle but are not independent encryption algorithms:

| Command | Relevant parameters and distinction |
| --- | --- |
| `diskutil info` | `[-plist] DEVICE` reports individual volume/device state. |
| `diskutil mount` | `[readOnly] [nobrowse] [-mountOptions OPTIONS] [-mountPoint PATH] DEVICE` mounts an unlocked filesystem. Upstream access flags exist independently of Lurker's single mount policy. |
| `diskutil unmount` | `[force] DEVICE` unmounts; normal unmount can reject busy volumes. Lurker's normal close does not use forced unmount. |
| `diskutil apfs createContainer` | `DEVICE` initializes an empty APFS container; then use encrypted `addVolume`. |
| `diskutil apfs create` | `DEVICE NAME` creates a container plus a volume with default **unencrypted** attributes. Not a substitute for encrypted `addVolume`. |
| `diskutil apfs resizeContainer` | `CONTAINER SIZE [new-partition triplets]`; `limits` reports bounds and `0` requests available trailing space. Shrinking/growing is a container/storage operation, not a cipher or key change; all its volumes must be unlocked. |
| `diskutil apfs convert` | `DEVICE [-dryrun] [-prebootSource DIRECTORY] [-noPrebootAdditions]` converts HFS/CoreStorage layouts to APFS. It is not generic encryption conversion. |
| `diskutil apfs deleteContainer` | `[-force] CONTAINER_OR_PHYSICAL_STORE [replacement format/name/size arguments]` destroys the container and all its volumes. |
| `diskutil verifyVolume` / `repairVolume` | `DEVICE`; filesystem checking/repair, not password recovery or key reconstruction. |

Disk-image transport is covered separately in `hdiutil.md`, including the newer `diskutil image` commands. An APFS-encrypted volume inside an unencrypted image is different from an encrypted image containing an ordinary APFS filesystem.

## Cryptographic choices and credential model

| Setting | Exposed by this CLI? | Detail |
| --- | --- | --- |
| Enable encryption | Yes | Supply a password selector to `addVolume`/`eraseVolume`, or run `encryptVolume` on an existing volume. |
| Cipher or cipher mode | No documented selector | Native APFS/macOS chooses the encryption implementation. Do not transfer `hdiutil -encryption AES-256` to APFS commands. |
| Cipher-key size | No documented selector | No `--key-size` equivalent. An APFS filesystem personality is not a key-size option. |
| Password KDF/hash/iterations/memory/parallelism/salt | No documented selectors | Native key wrapping determines these. There is no LUKS-style PBKDF customization interface here. |
| Hash output size | No documented selector | Not a separate APFS CLI setting. |
| Password per crypto user | Yes | `changePassphrase` selects the user whose credential changes. Crypto users are alternative unlock identities, not configurable LUKS slots. |
| Credential verification | Yes | `unlockVolume -verify`. |
| Recovery material | Conditional | `-recoverykeychain` uses an already configured Institutional Recovery Key in an unlocked keychain. It does not create or enroll that key. |
| Detached headers/raw volume keys/key export | No documented interface here | `listCryptoKeys` is only an alias for user/key **listing**. |
| Signing keys/files/certificates | No | APFS volume encryption provides no user-facing file-signing or key-certification action. |

The Disk crypto user has the volume UUID. Open Directory user UUIDs correspond to account GUIDs; special recovery identities also appear in listings. An unencrypted volume can already contain crypto users. Disk ownership and crypto-user authentication are separate requirements.

No `addCryptoUser`, `deleteCryptoUser`, or generic credential import/export verb is documented or listed by the inspected `diskutil apfs` help. Do not invent an `add-key`/`remove-key` equivalent by analogy with LUKS. Account enrollment, Secure Token, recovery-key creation/rotation, and startup FileVault administration belong to other supported macOS facilities such as `fdesetup`, account-management tooling, and device management. They require their own workflow and authorization assessment.

## FileVault boundary

Apple's native verbs use aliases such as `enableFileVault`, but Lurker's APFS backend protects **data volumes**, not the startup-disk FileVault administration flow. Bootable volume groups have additional crypto-user, recovery-user, EFI/Preboot and Secure Token requirements. The hardware-backed protection of internal storage also differs from removable-media software encryption; a numerical cipher/key-size claim for one should not be generalized to every APFS volume.

Apple documents limitations of Institutional Recovery Keys on Apple silicon and recommends personal recovery keys for institutional FileVault management. That guidance does not turn `diskutil -recoverykeychain` into a portable data-vault recovery-key enrollment API.

## Current Lurker exposure

Source checked in `crates/lurker-core/src/macos/apfs.rs` and `DIRECTIVES/LLM/ENCRYPTION.md`:

- `create --type apfs`: password-only fixed native profile. File vaults are plain GUID disk images containing an encrypted APFS volume; creation uses `addVolume ... -stdinpassphrase -nomount`.
- Guarded external APFS data-partition creation requires `--force`. Lurker refuses whole disks, internal disks and existing APFS containers.
- `mount --type apfs`: unlock via `-stdinpassphrase -nomount`, then mount the identified volume separately.
- `unmount --type apfs`: lock the volume before detaching its containing image.
- No exposed cipher/hash/KDF/key-size controls, APFS password-change action, crypto-user editing, in-place encryption/decryption, recovery-key administration, or startup FileVault management.
- Upstream read-only, destructive erase/delete, and maintenance capabilities in this reference are research findings, not requests to add Lurker switches or relax its storage guards.

## Sources and reproducibility

Primary command reference: Apple-supplied manual via `man diskutil` on the above Buran installation; command synopsis via `/usr/sbin/diskutil apfs` and no-target subcommand help. Reproduce with those read-only queries on the target macOS release. Raw local research captures were saved outside the repository under `/tmp/lurker-diskutil-research/`; they are scratch evidence, not a release artifact.

Apple APFS specification and conceptual reference:

https://developer.apple.com/support/downloads/Apple-File-System-Reference.pdf

Apple data-volume UI and filesystem-format context:

https://support.apple.com/guide/disk-utility/add-delete-or-erase-apfs-volumes-dskua9e6a110/mac

Apple FileVault management and recovery-key guidance:

https://support.apple.com/guide/security/managing-filevault-sec8447f5049/web

These sources establish the native interface and scope; the research did not perform encryption, unlock, password-change, recovery, or filesystem tests.
