# Apple encrypted disk images — hdiutil

Research checked **2026-12-01** against Apple's installed `hdiutil(1)` and command help on **macOS 27.2.1, build 26B131**, accessed read-only on the inventory's Buran host. This is upstream capability research, not a proposal to expose these switches in Lurker. Examples below are reference commands, not executed tests.

## Cheatsheet

```text
hdiutil
├── create -size 4g -type UDIF -fs APFS -volname Vault
│          -encryption AES-256 vault.dmg       Create; prompt for password
├── create -srcfolder ./files -format UDZO
│          -encryption AES-256 vault.dmg       Package files in encrypted image
├── attach vault.dmg -mountpoint /path        Authenticate, attach and mount
├── attach vault.dmg -nomount                 Authenticate and attach device only
├── detach /dev/diskN                         Unmount volumes and detach image
├── unmount /path                            Unmount filesystem; image stays attached
├── mountvol /dev/diskNsN                     Remount an attached volume
├── info -plist                              List attached images
├── imageinfo vault.dmg -plist                Inspect image metadata
├── isencrypted vault.dmg -plist              Test image-layer encryption
├── chpass vault.dmg                         Change image password
├── convert vault.dmg -format UDRW -o new.dmg
│          -encryption AES-256                Convert to an encrypted output
├── compact vault.sparsebundle               Reclaim unused sparse-image storage
├── resize -limits vault.dmg                  Query resize limits
├── resize -size 8g vault.dmg                 Resize subject to format/filesystem limits
├── verify distribution.dmg                  Verify embedded read-only-image checksum
├── checksum -type SHA256 vault.dmg           Calculate checksum; not a signature
└── erasekeys vault.dmg                      DESTRUCTIVE: remove image access keys
```

`mount` aliases **attach**, not `mountvol`. `eject` aliases `detach`. A still-attached image can retain decrypted device access after a filesystem-only unmount.

## macOS 27 transition

The installed Apple manual deprecates `hdiutil` starting with macOS 27.0. Its help still documents legacy operations, but directs callers to `diskutil image`; **ASIF is supported only by `diskutil image`**. This is a documented interface transition, not proof that legacy commands have stopped working. No native image operation was exercised for this research.

| Legacy interface | macOS 27 replacement |
| --- | --- |
| `hdiutil create` | `diskutil image create blank` |
| `create -srcfolder`, `create -srcdevice`, `convert` | `diskutil image create from` |
| `attach` | `diskutil image attach` |
| `imageinfo`, `pmap` | `diskutil image info` |
| `resize` | `diskutil image resize` |
| `chpass` | `diskutil image chpass` |
| `detach` | `diskutil eject` |
| `unmount`, `mountvol` | `diskutil unmount`, `diskutil mount` |

Current replacement syntax, checked from installed help:

```text
diskutil image create blank --encrypt --size 4g --format RAW --fs APFS vault.dmg
diskutil image create from --encrypt --format ULFO ./files vault.dmg
diskutil image attach --mountPoint /path vault.dmg
diskutil image info --plist --extra vault.dmg
diskutil image chpass vault.dmg
diskutil image resize vault.dmg                         Query limits
diskutil image resize --size 8g vault.dmg                Change size
```

| Replacement command | Parameters and differences |
| --- | --- |
| Shared | `--verbose`/`-v`, `--plist`, `--stdinpassphrase`/`--stdinpass`, `--help`/`-h` |
| `create blank` | Required `--size`/`-s`; `--format`/`-f RAW\|ASIF\|UDSB`; `--volumeName`/`--volname`; `--fs APFS\|ExFAT\|MS-DOS\|None`; `--encrypt`/`-e` explicitly selects **AES-256** |
| `create from` | Source device, image or folder and destination; formats `ASIF`, `RAW`, `UDRO`, `UDSB`, `UDZO`, `ULFO`, `ULMO`; `--encrypt`; `--volumeName` for folder sources; repeatable `--shadow` for image sources. Source and destination may match for in-place conversion |
| `attach` | `--readOnly`/`-r`, `--nobrowse`/`-b`, `--mountPoint`, comma-separated `--mountOptions`, `--mountPolicy`/`--mp noMount\|forceMount\|autoMount`, `--noMount`/`-n`, `--shadow` |
| `resize` | `--size`/`-s SIZE\|min`; `--image-only`; image must be detached. Without size, report limits. GPT/inner-filesystem capability governs combined resizing |
| `info`, `chpass` | `info --extra` adds available details; `chpass` replaces password. Help does not document hdiutil's two separate old/new stdin flags |

These names and flags are **not interchangeable** with `diskutil apfs` parameters. See [diskutil-apfs.md](diskutil-apfs.md) for native APFS volume encryption.

## Actions and parameter details

| Action | Important parameters | Meaning or limit |
| --- | --- | --- |
| `create` blank | `-size SIZE`, `-sectors N`, `-megabytes N`; `-type UDIF\|SPARSE\|SPARSEBUNDLE`; `-fs`, `-volname`, `-layout`, `-partitionType`, `-align`, `-attach`, `-ov` | Select capacity, image representation and inner filesystem. `-ov` permits replacing existing output. `-fsargs` passes formatter arguments; `-stretch` concerns HFS+ |
| `create` from files | `-srcfolder PATH`/`-srcdir PATH`, `-format`, `-fs`, `-size`, `-srcowners on\|off\|any\|auto`, `-[no]anyowners`, `-[no]skipunreadable`, `-[no]atomic`, `-[no]crossdev`, `-[no]scrub`, `-copyuid USER`, `-[no]spotlight` | Copies files; ownership, unreadable files, mount boundaries and temporary-file handling affect output. Native help and manual differ slightly in which legacy options they enumerate |
| `create` from device | `-srcdevice DEVICE`, `-format`, deprecated `-segmentSize` | Copies device blocks. Filesystem-selection options are ignored. Individual APFS-volume devices are not valid sources; a container-level image is a distinct operation |
| `attach` | `-stdinpass`, `-recover KEYCHAIN`, `-nomount` or `-mount required\|optional\|suppressed`, `-mountpoint`, `-mountroot`, `-mountrandom`, `-nobrowse`, `-owners on\|off` | Authentication is for image encryption; mounting is a subsequent filesystem operation |
| `attach` advanced | `-readonly`, `-readwrite`, `-shadow [FILE]`, `-section SUBSPEC`, `-kernel`, `-nokernel`, `-notremovable`, `-drivekey`; `-[no]verify`, `-[no]ignorebadchecksums`, `-[no]autoopen`, `-[no]autoopenro`, `-[no]autoopenrw`, `-[no]autofsck` | Upstream access, transport and validation controls. `-notremovable` needs root. Shadow directs writes away from the original; do not assume shadow data has the base image's encryption protection |
| `detach`, `unmount` | `-force` | Force bypasses busy-file protections. `detach` closes the image device; `unmount` does not |
| `convert` | `-format FORMAT`, `-o OUTPUT`, `-encryption`, `-stdinpass`, `-certificate`, `-srcimagekey`, `-tgtimagekey`, `-shadow`, `-ov`, `-align`, `-tasks`, deprecated `-segmentSize` | Writes a new representation. Explicitly specify and inspect output encryption; source encryption is not a general promise about transformation outputs |
| `chpass` | `-oldstdinpass`, `-newstdinpass`, `-recover KEYCHAIN`, `-srcimagekey` | Interactive by default. Input flags consume NUL-terminated old/new passwords in the order supplied. Password change is not full payload re-encryption |
| `erasekeys` | `-plist`, `-quiet` | Removes access keys from this image. Copies, snapshots, backups and storage behavior can preserve recoverable keys; not a guaranteed physical-media erase |
| `compact` | `-stdinpass`, `-batteryallowed`, `-sleepallowed`, common image options | Reclaims unused sparse/sparsebundle storage with APFS/HFS+ awareness; does not change logical capacity or necessarily shrink every image |
| `resize` | `-size`, `-sectors N\|min`, `-limits`, `-imageonly`, `-partitiononly`, `-partitionID N`, `-nofinalgap`, common image options | Legacy manual only promises integrated filesystem resizing for HFS+ variants. Do not infer APFS resizing from image-container resizing |
| `imageinfo` | `-plist`, `-format`, `-checksum`, authentication/common image options | Metadata inspection, optionally reduced to format or stored checksum |
| `isencrypted` | `-plist` | Tests disk-image envelope, not encryption inside an APFS volume |
| `info`, `plugins` | `-plist` | Attached-image/runtime inventory and plugin inventory |
| `verify` | `-stdinpass`, `-plist`, `-puppetstrings`, common image options | Verifies stored checksums in read-only/compressed images; writable images lack these checksums. Does not verify inner filesystem consistency or digital signatures |
| `checksum` | `-type UDIF-CRC32\|UDIF-MD5\|CRC32\|MD5\|SHA\|SHA1\|SHA256\|SHA384\|SHA512` | Digest selection is for checksumming, not password KDF or payload encryption |
| `pmap`, documented `fsid` | `pmap -simple\|-standard\|-complete\|-diagnostic`, common image options | Partition/filesystem information. `fsid` appears in the installed manual but not top-level help; treat as a documented legacy interface rather than verified runnable support |

Other documented action families are optical `burn`, hybrid optical-image `makehybrid`, deprecated `segment`, and deprecated resource editing `udifrez`/`udifderez`. These are image-authoring utilities rather than additional encryption/key-management methods. Their per-verb help is authoritative for media/layout-specific flags. `flatten`, `unflatten`, and `internet-enable` were removed; do not copy them from old online manuals.

## Cryptographic choices and credentials

| Control | Upstream interface |
| --- | --- |
| Cipher/key size | `-encryption AES-128` or `AES-256`. Legacy manual describes the historical default as AES-128-CBC over 512-byte blocks; select AES-256 explicitly instead of assuming a default. No documented arbitrary cipher/mode selector |
| Password KDF/hash/digest size | No dedicated documented general-purpose flags for hash algorithm, digest length, PBKDF iterations, Argon2 memory, salt length or raw volume-key import/export. `-imagekey key=value` is a DiskImages parameter mechanism, not evidence that arbitrary cryptographic knobs exist |
| Password | Interactive prompt or `-stdinpass`; pipe input is NUL-terminated. Deprecated `-passphrase` exposes the secret through process arguments |
| Old/new password | `chpass -oldstdinpass -newstdinpass`; preserve documented flag/input order |
| Public certificate | `-certificate FILE` adds a secondary access certificate; certificate data is **DER**, not an arbitrary password/key file |
| Keychain public keys | `-pubkey HASH[,HASH...]` identifies public keys by their hexadecimal hashes. `-agentpass` can request passphrase protection as well as public-key protection |
| Certificate recovery | `-recover KEYCHAIN_FILE` supplies the keychain containing the secret corresponding to the access certificate |
| Generic keyfiles/keyslots | No VeraCrypt-style raw keyfile or LUKS numbered-keyslot interface is documented |
| Signing | No image-signing or certificate-signing action in `hdiutil`. Access certificates protect image keys; they are not signatures. macOS code-signing/trust tooling is separate |

Common scripting controls are `-plist` for structured results, `-puppetstrings` for progress, `-verbose`, `-debug`, and `-quiet`. `-srcimagekey` and `-tgtimagekey` distinguish input/output format settings. Image inputs may also accept `-cacert` and `-insecurehttp` for HTTPS transport; those are unrelated to image encryption certificates.

## Formats and scope

- Blank writable types are `UDIF` (UDRW), `SPARSE` (UDSP), and `SPARSEBUNDLE` (UDSB). Read-only/conversion formats include `UDRO`, `UDCO`, `UDZO`, `ULFO`, `ULMO`, `UDTO`, `UFBI`, and deprecated `UDBZ`; compression choice is separate from encryption.
- `-size` accepts sector/IEC-style units; notably legacy `b` means **512-byte sectors**, whereas new `diskutil image --size` defaults to **bytes**. Do not transfer numeric values without unit conversion.
- An encrypted image containing plain APFS is different from a plain image containing encrypted APFS. `hdiutil isencrypted` addresses the former; `diskutil apfs` manages the latter.
- Lurker's `apple` backend currently fixes **AES-256**, password authentication and APFS by default; qualified alternate inner filesystems use native host facilities. Lurker does not expose upstream certificate access, arbitrary crypto tuning, forced detach, image resizing/compaction, key erasure or access-mode controls. Lurker `apfs` is a separate volume-encryption backend.

## Sources and verification boundary

Primary CLI source was Apple's **installed** manual/help, not the older third-party web mirrors. Reproduce read-only on the same macOS release with `sw_vers`, `man hdiutil`, `hdiutil help`, `hdiutil VERB -help`, and `diskutil image SUBCOMMAND` without object arguments. The local raw manual capture is `/srv/build/lurker-encryption-cli/hdiutil-macos-27.2.1.txt`, SHA-256 `46e69c87fc0c7fe72f4469ab88ff76875f003f7207705feb567c730e22c215fb`. Its footer retains a 2020 date despite explicit macOS 27 additions; host release and actual content define this research's scope.

Apple's current user guide corroborates image/filesystem separation, encrypted-image workflows and current ASIF terminology, and directs technical users to the installed hdiutil manual:

https://support.apple.com/guide/disk-utility/create-a-disk-image-dskutl11888/mac

Lurker comparison used `crates/lurker-core/src/workflow.rs`, `crates/lurker-core/src/macos.rs`, and `DIRECTIVES/LLM/ENCRYPTION.md`. No password change, image creation, attach, detach, resize, key erasure or filesystem operation was run.
