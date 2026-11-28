# Btrfs and XFS on physical VeraCrypt partitions

Status: deferred integration and qualification. Current macOS Btrfs/XFS support
in the native guardian route covers writable VeraCrypt file containers. Its
results do not qualify physical partitions or whole disks.

## Proposed product outcome

Create, open, use, normally close and reopen an identified external GPT data
partition containing VeraCrypt encryption and either Btrfs or XFS. The same
partition should then work on Linux and return to macOS with data intact under
the qualified ownership and filesystem-feature boundaries.

Start with the existing guarded external-partition model. Do not broaden this
work into whole-disk partitioning, arbitrary raw devices, multiple-device Btrfs,
another encryption backend or automatic filesystem repair.

## Encrypted source and decrypted provider

The encrypted source is where ciphertext lives. The decrypted provider is what
the filesystem driver receives after VeraCrypt unlocks that source. They need
not have the same file type:

```text
encrypted container file ----\
                             -> VeraCrypt -> private volume.dmg -> Btrfs/XFS
encrypted GPT data partition-/
```

The guardian currently accepts a private regular-file decrypted provider.
VeraCrypt's pinned source handles device-backed volumes and exposes their
contents through the same macOS FUSE image service. This makes reuse of that
interface a credible first investigation. It does not establish that its access,
geometry, synchronization and custody checks pass for a physical source.

The proposed route does not initially require teaching the guardian to consume
a character/block device. Keep its regular-provider contract if the existing
VeraCrypt interface is sufficient. A new mapped-provider protocol is not the
default solution to a source-type integration restriction.

## Existing pieces and actual restrictions

| Component | Existing behavior | Required assessment or integration |
| --- | --- | --- |
| `macos/veracrypt_device.rs::identity` | Checks external GPT partition, UUID, geometry, parent and hardware serial; handles owned virtual partition identity separately | Persist and revalidate the selected identity across the filesystem session and recovery |
| `veracrypt_device.rs::backend` | Requires an administrator-controlled encryption executable before native authorization | Preserve this trust boundary; do not elevate the filesystem worker |
| `veracrypt_device.rs::create` | Restricts physical creation to exFAT | Admit Btrfs/XFS only after the complete formatter/provider workflow is qualified |
| `veracrypt_device.rs::validate_mount` | Requires a native writable exFAT mount | Use the native guardian identity for its own filesystem route rather than relaxing all device validation |
| `macos.rs::mount` | External-filesystem fallback excludes device sources | Add a separately validated partition path without bypassing identity checks |
| `filesystems.rs::identified_image` | Correlates VeraCrypt inventory, native image attachment and private login-user `volume.dmg` | Prove the same correlation and attributes with an encrypted partition |
| `filesystems/guardian.rs` | Owns real native startup, worker completion, crypto close and retirement | Extend encrypted-source ownership records while retaining the existing regular decrypted provider where possible |

Paths above are beneath `crates/lurker-core/src/`. See also
`native/macos/veracrypt-partitions.md`, `guardian-service.md`,
`lkl-guardian-launch.h` and `lkl-guardian.h`.

## Integration work if the provider pilot succeeds

### Physical identity and session ownership

Reuse the existing selected-media identity. Persist the partition UUID,
offset/size, parent identity and hardware serial needed to distinguish the
original source from a reused `/dev/diskN` name. Dev/inode checks alone are not
a durable physical-media identity. Revalidate at each destructive or detach
boundary and after interrupted-operation recovery.

Represent file versus physical encrypted sources explicitly in session data.
Keep the guardian's binding to the actual decrypted-file inode, size, auxiliary
mount, component, process and boot. Do not substitute one identity for the other.
Unknown new session kinds or capabilities must be refused by old helpers.

Keep status discovery distinct from permission to release storage. A successful
close requires the existing authenticated live completion and owned-worker wait;
persisted frames, a released lock or a vanished process are not sufficient.

### Authorization and access

Let the existing trusted VeraCrypt service obtain physical access. The CLI and
filesystem processes remain the login user. Confirm the decrypted-file owner,
mode, single-link requirement and exclusive custody using the real service;
do not manufacture a pass by chmod/chown of the published provider.

Reject internal, system, mounted, reserved, unidentified or changed media. Keep
the existing whole-disk refusal. Do not grant broad raw-device access to a
filesystem driver or run a user-writable private binary as root.

### Create and formatter staging

The existing file-container formatter creates a blank filesystem and temporary
mountpoint beside the source. That staging assumption is invalid for a source
under `/dev`. Use an owned private staging location independent of the device
pathname, while preserving the physical identity checks around every write.

The current formatter copies an entire blank image into the decrypted view.
Assess time, space and I/O for realistic partition sizes before reusing it.
Prefer a documented existing formatter operation on the identified provider if
it is supported and proven not to resize, truncate or detach the wrong object.
Do not invent an algorithm that copies selected filesystem metadata extents.

Keep the fixed native XFS and Btrfs create profiles. The existing Btrfs path uses
the qualified native converter and preserves its generated metadata shape.
Changing formatters or feature defaults is a separate reviewed change, not an
incidental consequence of accepting a device source.

Physical create is in-place and destructive; it cannot use file publication's
atomic rename as rollback. Keep explicit force, target refusal and partial-create
recovery semantics. Preserve a failed operation's exact media identity and state.

### Teardown and durability

First resolve [VeraCrypt flush forwarding](VERACRYPT_MACOS_FLUSH.md). Then prove
the ordered chain from filesystem drain to backing synchronization, actual
worker exit, crypto close and final service retirement. A provider must remain
available after a busy or failed filesystem close.

Verify device authorization/ownership restoration where the native service
temporarily changes it. Normal unmount must not use force, global cleanup or
unrelated service termination to appear successful.

## Proposed phases and acceptance

| Phase | Check | Required result before proceeding |
| --- | --- | --- |
| Provider control | Open an encrypted disposable GPT partition with the existing native macFUSE engine and no inner mount | Correct selected source, exact decrypted geometry, caller access, source custody, ordinary crypto close |
| Native filesystem pilot | Feed that unchanged regular decrypted provider to each existing filesystem driver | Real XFS/Btrfs mount identities, caller RW, ordinary drain/exit and reopen persistence separately |
| Core integration | Exercise the actual CLI/session/registry and physical identity lifecycle | Create plus RW, no-overwrite/target refusal, duplicate/alias refusal, busy/failed close and recovery |
| Installed package | Run an identified protected package with its external prerequisites | Matching source/artifact hashes, capability fencing, data hashes, deleted-name absence and final resource inventory |
| Physical sample | Repeat on an explicitly assigned spare external GPT partition | Verified hardware serial and geometry, preserved unrelated partitions, restored device policy and normal reopens |
| Two-OS round trip | Use the same encrypted partition on Linux and macOS in both creation directions | Data, namespace, ownership and supported feature compatibility under recorded boundaries |

Virtual partition controls precede physical writes. A virtual pass is not a
physical pass. An open-only pilot is diagnostic progress; the completed product
claim requires Create plus Read/Write. Test Btrfs and XFS separately.

Use the existing pinned five-payload write/append/verify procedure and namespace
harness. Record ordinary worker exits, driver/library/tool hashes, identity
checks and final cleanup. No Buran reboot, power cut or broad stress campaign is
part of this proposal. Desktop interaction remains excluded.

## Stop conditions

If the decrypted-file contract cannot be satisfied, record the exact failed
requirement. Do not weaken it merely because another source kind can mount.
Assess a documented established provider alternative only with an explicit scope
decision. Stop a branch requiring new kernel functionality, invented device
emulation, a new FUSE framework or a large custom lifecycle subsystem.

A supported file-container route remains useful even if a particular physical
route proves unavailable. Keep that existing capability and the new source-kind
limit separate rather than changing finalized support scores.

## Primary sources

Pinned upstream volume opening and macOS auxiliary-image attachment:

https://raw.githubusercontent.com/veracrypt/VeraCrypt/7afc449f2bc69366e8b67b82ad66201325d318c3/src/Core/Unix/CoreUnix.cpp

https://raw.githubusercontent.com/veracrypt/VeraCrypt/7afc449f2bc69366e8b67b82ad66201325d318c3/src/Core/Unix/MacOSX/CoreMacOSX.cpp

Decrypted image attributes and data interface:

https://raw.githubusercontent.com/veracrypt/VeraCrypt/7afc449f2bc69366e8b67b82ad66201325d318c3/src/Driver/Fuse/FuseService.cpp

Upstream command semantics, including device creation and no-filesystem mounting:

https://veracrypt.io/en/Command%20Line%20Usage%20for%20Unix.html

The existing native physical exFAT and file-container guardian results remain
under their original artifact identities in
`DIRECTIVES/PLAN/NATIVE_FRESH_20261127/MACOS_RESULTS.md` and
`DIRECTIVES/PLAN/HOST_FINISH_20261128/results/macos.md`.
