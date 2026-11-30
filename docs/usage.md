# Usage and build guide

Run commands from the repository root. See the [README](../README.md) for current platform support and the [validation report](../DIRECTIVES/PLAN/CROSS_PLATFORMS_STATUS.md) for tested behavior and remaining limits.

## Repository Layout

```text
lurker/
├── crates/
│   ├── lurker-core/    # shared domain, backend lifecycles and native OS adapters
│   ├── lurker-cli/     # `lurker` terminal binary
│   └── lurker-helper/  # internal helper used by the desktop app
├── apps/
│   └── lurker-desktop/ # Slint desktop app
└── extras/
```

## Current Products

### CLI

```text
lurker create [--type TYPE] [--cipher CIPHER] <file> <size-gb> [-F|--force]
lurker create [--type TYPE] [--cipher CIPHER] <block-device> [-F|--force]
lurker mount [--type TYPE] [-t TAG] <source> <mountpoint>
lurker unmount [--type TYPE] [-t TAG] <target>
```

Mount and unmount are single actions, with no RO/RW selector or `--readonly`
option. Mount uses writable access where the filesystem and driver support it.
Reader-only access or unavailable creation is a degraded capability, not a
completed create-and-write workflow.

File-container creation and privileged Linux device creation accept
`--filesystem NAME`. Names are `ext4`,
`btrfs`, `xfs`, `apfs`, `ufs1`, `ufs2`, `hammer2`, `ntfs`, `exfat`, and `zfs`;
availability depends on the OS, encryption route and installed formatter/mount
driver. Unsupported combinations fail explicitly. Omit the option to retain
the native default. Mounting detects the existing inner filesystem; it does
not reformat it. Native APFS encryption remains APFS-only, and directory
encryption engines do not take a filesystem selection. External macOS APFS
data partitions may explicitly select `--filesystem apfs`.

For example, on a Linux host with the required ext4 tools:

```sh
lurker create --type luks --filesystem ext4 ./vault.img 1
lurker mount ./vault.img /mnt/vault
lurker unmount /mnt/vault
```

The bounded native filesystem round uses disposable encrypted files and
PDF/text close-and-reopen checks. Per-OS dependency choices, observed results
and upstream limitations are recorded in
`DIRECTIVES/PLAN/FILESYSTEM_ROUND/`. Its results do not establish complete
filesystem feature parity or power-loss durability.

Build it:

```bash
cargo build --release -p lurker-cli
```

Run it:

```bash
./target/release/lurker help
```

Install the Rust CLI alone (native/private backend dependencies remain required):

```bash
install -m 755 ./target/release/lurker /usr/local/bin/lurker
```

Linux examples:

```bash
./target/release/lurker create ./vault.img 4
./target/release/lurker create --cipher serpent ./vault-serpent.img 4
./target/release/lurker create --cipher twofish /dev/sdb1 --force
./target/release/lurker create --type veracrypt --cipher serpent ./vault.hc 4
./target/release/lurker createvc --cipher twofish /dev/sdc1 --force
./target/release/lurker mount ./vault.img /mnt/vault
./target/release/lurker unmount /mnt/vault
```

### Encrypt and decrypt individual files

Use `encrypt` and `decrypt` as your normal login user. Specify `--type age`,
`--type gnupg`, or `--type openssl` and provide an input and an output path.
Use `--force` to replace an existing regular output file after success.

```sh
lurker encrypt --type age --passphrase report.pdf report.pdf.age
lurker decrypt --type age --passphrase report.pdf.age restored.pdf
lurker keys --type gnupg
lurker encrypt --type gnupg --public-key Alice.asc report.pdf report.pdf.gpg
lurker decrypt --type gnupg report.pdf.gpg restored.pdf
lurker encrypt --type openssl --public-key Alice.crt report.pdf report.pdf.cms
lurker decrypt --type openssl --private-key Alice.key --certificate Alice.crt report.pdf.cms restored.pdf
```

Each example assumes a fresh output path. Repeat `--public-key` for multiple
recipients. For age, use public recipient files and a matching `--private-key`
identity file, or use `--passphrase` for both operations. GnuPG accepts a local
key fingerprint or an exported public key file. It uses `--key-file` to read
the first line of a passphrase file. GnuPG and OpenSSL CMS can add multiple
credential types during encryption. Any one matching credential opens the file.
For OpenSSL CMS, `--key-file` supplies a 256-bit AES key as 32 raw bytes or 64
hex digits. `--passphrase` prompts for the shared passphrase.

Age is built into the CLI. GnuPG requires an installed `gpg`. OpenSSL CMS
requires installed OpenSSL and uses its matching `libcrypto` for shared AES
keys and passphrases. The [native implementation plan](../DIRECTIVES/PLAN/FILE_ENCRYPTION.md)
lists tool paths and package choices for the build hosts.

### Opt-in session and shutdown close on Linux and BSD

Add one `session-close` call for each managed vault to the script that ends your
application session. Stop its consumers and wait for them to exit first. Run
the hook in the same mount namespace, while the vault source, mount and native
tools are still available. Continue the logout or shutdown only after the close
returns zero. For example, a Linux administrator can stop the service that
uses a native LUKS vault, then run the close before requesting shutdown.

```sh
systemctl stop example-profile.service &&
    /usr/local/bin/lurker session-close --type luks --timeout 30 /srv/vaults/profile.img
```

Use the explicit backend and the absolute path of the encrypted directory or
container file. Native hooks require existing administrator authority and an
administrator-owned CLI installation and vault source parent hierarchy. Run
directory backends other than PEFS as the login user that opened the vault.
For Linux user-mode VeraCrypt, add `--unprivileged` and keep the opening user's
runtime directory available. Use manual `unmount` for tagged mappings or
physical devices.

The default close deadline is 30 seconds and `--timeout` accepts 1–300 seconds.
A busy filesystem returns the usual close error and remains mounted. Exit
status `124` means the normal close may still be running. The hook reports
its PID and leaves the drain running. Keep the session available and check
the mount and worker before retrying. The hook has no credential prompt.

On Linux, run the hook before `systemctl poweroff` or login-session teardown.
An `ExecStop` job that kills leftover processes in its unit cgroup can
interrupt a worker after the hook returns `124`. On BSD, call the hook from
the explicit session or service stop workflow before invoking `shutdown`.
Late shutdown scripts may run after consumers, runtime directories or mounts
have already been torn down, and a failed stop job alone does not cancel an
operating-system shutdown. Lurker installs no login or shutdown hooks.

On OpenBSD, an administrator can close a configured VeraCrypt vault from
`/etc/rc.shutdown` after its consumers have stopped. Substitute the absolute
path of the encrypted container, using an administrator-controlled parent
directory.

```sh
/usr/local/bin/lurker session-close --type veracrypt --timeout 30 \
    '/srv/vaults/profile.hc' </dev/null
```

OpenBSD runs this script after stopping the configured package services
and before terminating the remaining processes. The close must finish
while VeraCrypt can still service FFS writes. If a close failure must
prevent reboot, run the close before requesting shutdown and proceed only
after it returns zero. https://man.openbsd.org/OpenBSD-8.0/rc.shutdown.8

### Desktop App

The desktop app is intentionally simple for now:

- one main window
- create / mount / unmount tabs
- active volumes from the shared backend discovery
- backend choices and create defaults from the approved OS matrix
- file, directory and Linux physical-device targets, with backend-specific fields
- status and errors in the application
- built-in zoom controls for larger displays
- Linux Privileged / Unprivileged selector; unprivileged mode handles VeraCrypt files and directory engines without administrator prompts

It uses:

- `lurker-core` for all shared logic
- `lurker-helper` for desktop operations; native operations authorize when required, while portable directory engines run as the login user
- Slint + winit + software renderer for the GUI shell

Run the desktop app in development:

```bash
cargo build -p lurker-helper
cargo run -p lurker-desktop
```

Build the desktop app:

```bash
cargo build --release -p lurker-helper -p lurker-desktop
```

Install the desktop binaries:

```bash
install -m 755 ./target/release/lurker-desktop /usr/local/bin/lurker-desktop
install -m 755 ./target/release/lurker-helper /usr/local/bin/lurker-helper
```

For system packaging, keep `lurker-desktop` and `lurker-helper` together.
BSD form defaults and backend choices are implemented; native BSD desktop
runtime qualification remains separate from the tested CLI backends.

## Linux Without Administrator Prompts

Choose **Unprivileged** in the desktop header. It supports VeraCrypt file containers with AES, Serpent or Twofish, the same SHA-512/PIM defaults, and Btrfs with zstd compression. LUKS and physical devices remain available under **Privileged**. Both modes' volumes appear in Manage; unprivileged sessions keep their original mode when unmounted.

Build the additional helpers as your normal user:

```bash
python scripts/build-linux-userspace.py
cargo build --release --workspace --locked
./target/release/lurker-desktop
```

The script downloads fixed upstream VeraCrypt and Linux Kernel Library revisions, applies the tracked integration patches, and places a private creator and two userspace executables in `target/release/userspace/`. It never installs packages, invokes sudo, or modifies system configuration. It needs a C/C++ toolchain, Python 3.12+, make, patch, pkg-config, wxWidgets base, FUSE3 development files, flex, bison, bc and Perl. For a debug desktop, set `LURKER_USERSPACE_DIR="$PWD/target/release/userspace"` when launching it. For a system-wide installation, place the helpers under `/usr/lib/lurker/userspace`.

The CLI exposes the same route:

```bash
./target/release/lurker create --unprivileged ./vault.hc 1
./target/release/lurker mount --unprivileged ./vault.hc ~/Lurker-mount
./target/release/lurker unmount --unprivileged ~/Lurker-mount
```

Mount points must be empty. A missing final directory is created when its parent exists. New containers belong to your user. Existing containers preserve their permissions. Standard user FUSE support, including access to `/dev/fuse` and the installed `fusermount3` helper, is required; that system helper performs the restricted FUSE mount without prompting for administrator credentials.

Native userspace components require transport protocol 4. It keeps an exclusive
source-inode lock to prevent duplicate kernel/userspace attachment and forwards
filesystem writeback barriers to the encrypted backing file. Close active
sessions before upgrading the Rust helper and native components together.
For kernel operations on unreadable root-owned images, run the CLI as root;
the source-inode guard must open the image before permitting attachment.

This mode is experimental. It supports ordinary file access rather than kernel Btrfs management ioctls such as snapshots or scrub. See `docs/linux-userspace.md` for architecture, supported filesystems, recovery, and tests. macOS keeps its existing native workflows.

## Linux Runtime Requirements

Privileged mode uses these system tools; unprivileged requirements are listed above.

- `cryptsetup`
- `mkfs.btrfs`
- `mount`
- `umount`
- `lsblk`
- `pkexec` for preferred desktop privilege escalation
- `sudo` for desktop fallback when launched from a terminal
- optional `blkid`
- the private `lurker-veracrypt-create` component for VeraCrypt creation; a separately installed VeraCrypt application is not used

Complete Linux/BSD distributions are staged with `scripts/stage-unix.py`; see
`docs/unix-packaging.md` for build inputs, dependency manifests and archive layout.
A Cargo-only build supplies the Rust products, not the bundled encryption engines.
Directory data I/O runs as the login user: gocryptfs needs host FUSE support,
stable CryFS 1.0.3 uses FUSE ABI 2, and Cryptomator carries a private Java runtime.
OpenBSD CryFS also needs administrator authorization for native FUSE mounting.

## Directory and native BSD CLI backends

```bash
lurker create --type gocryptfs ./encrypted-profile
lurker mount ./encrypted-profile ./profile-mount
lurker unmount ./profile-mount
```

Directory create takes no size, `--cipher` or replacement flag. Select `cryfs`,
`cryptomator` or FreeBSD `pefs` in the same form where the approved matrix allows
it. Packaged gocryptfs, CryFS and Cryptomator on macOS require separately
installed FUSE-T with its File System Extensions entry enabled in System
Settings. Install FUSE-T 1.2.9 for the full bundle, which uses its versioned
gocryptfs helper. [macOS requirements](macos-backends.md)

FreeBSD can use privately packaged stable CryFS 1.0.3 with the host's FUSE
facilities. It runs as the login user. Filesystem-specific qualification and
prerequisites are recorded in `DIRECTIVES/PLAN/NATIVE_FRESH_20261127/`.

FreeBSD/amd64 Cryptomator uses a private Java runtime and the separately
installed native FUSE3 library and fusefs module. Run it as the login user.
Normal close preserves a busy vault; close its consumers and retry. Install
the helper and desktop from the same candidate: explicit Cryptomator and Auto
requests require the helper's managed-close capability. The current backing
and package qualification checkpoint is
`DIRECTIVES/PLAN/HOST_FINISH_20261128/results/freebsd.md`.

OpenBSD can use privately packaged stable CryFS with base FUSE. Run CLI
create/mount/unmount through administrator authorization while preserving the
invoking account; the desktop uses its trusted helper. Use a private directory
owned by that account for both the new vault's parent and the mountpoint's
parent. CryFS takes a passphrase, without a size, keyfile or alternate cipher.
Native integration does not establish every backing filesystem; see the fresh
round's `OPENBSD_RESULTS.md` for qualified cases and current limitations.

Native BSD defaults are GELI/UFS (FreeBSD), CGD/FFSv2 (NetBSD), softraid CRYPTO/FFS
(OpenBSD), and LUKS1/UFS (DragonFly). Native containers take `<file> <size-gb>` and
administrator authorization. NetBSD CGD also accepts GPT data partitions.
Keep NetBSD `.cgdparams` and PEFS `.pefs.conf`/`.pefs.db` metadata with their
encrypted data. OpenBSD CRYPTO and RAID1C refuse read-only attachment.
See `docs/backend-testing.md` for the exact tested revisions and remaining gates.

On NetBSD, identify the intended GPT wedge before using destructive creation:

```sh
sudo lurker create --type cgd --filesystem ufs2 /dev/dkN --force
sudo lurker mount --type cgd /dev/dkN /mnt/vault
sudo lurker unmount /mnt/vault
```

Physical CGD recovery parameters live in
`/var/db/lurker-cgd/<GPT-partition-UUID>.cgdparams`. Back up that mandatory file
with the encrypted partition. Wedge numbers can change after reboot; Lurker
finds the parameters from the current wedge's checked GPT UUID. Existing
parameters are never overwritten during create, even with `--force`; preserve
them before deliberately reusing a partition UUID.

For a new FreeBSD GELI image, plan for the full requested size on the backing
filesystem. Lurker reserves and syncs that space before formatting when the
filesystem supports native preallocation. On filesystems that decline
preallocation, new images use sparse files.

FreeBSD Btrfs and XFS selections require separately installed native formatters
and `/usr/local/sbin/lklfuse-host-guardian` with guardian marker5. New GELI
containers or data partitions with either explicit filesystem use 512-byte
encrypted sectors. Other GELI selections retain 4096-byte sectors and the same
AES-XTS/password profile. Existing volumes keep their geometry. Native driver,
mountpoint and shutdown prerequisites and the qualified artifact identities are
recorded in `DIRECTIVES/PLAN/HOST_FINISH_20261128/results/freebsd.md` and
`native/freebsd/lkl/README.md`.

DragonFly uses the stock `dm_target_linear` module. Unlock accepts the
DragonFly LUKS1 cipher and keyslot profiles in
`DIRECTIVES/LLM/ENCRYPTION.md` and uses a private metadata copy during each
session. Preserve the complete original container as usual.

### DragonFly BSD VeraCrypt file containers

Packages built with the DragonFly VeraCrypt candidate include `lurker-tcplay`.
Use the native administrator authorization path for these operations.

```bash
lurker create --type veracrypt --cipher aes ./vault.hc 1
mkdir ./vault-mount
lurker mount ./vault.hc ./vault-mount
lurker list
lurker unmount ./vault-mount
```

New DragonFly VeraCrypt files use HAMMER2 with the `DATA` label. The filesystem
root stores the invoking user's ownership and private permissions. Mount
detects the filesystem after authenticating the container. To reclaim space
after deleting files from a full HAMMER2 vault, run `hammer2 bulkfree` twice as
an administrator with the mounted vault as the path.

For exchange with VeraCrypt on another OS, select `--filesystem fat32` or
choose **FAT32 for exchange** in the desktop create form. Use a normal file container with
AES, Serpent, or Twofish, SHA-512, PIM 0, and FAT32 with clusters of at least
4 KiB and a 4 KiB-aligned data region. The minimum create size is 260 MiB. Use either a password of up to 64 UTF-8 bytes or `--key-file FILE`.
FAT32 allows files up to 4 GiB minus one byte. Its ownership and permissions
come from each mount and apply to the invoking user. On DragonFly 6.4.2, use
portable ASCII filenames. Native FAT32 rejects directory `fsync` and lacks the
locking SQLite needs. On DragonFly 6.4.2, abrupt power loss can lose writes
after `fsync` reports success on either filesystem. The DragonFly 6.4.2 native mapper cannot enforce a read-only mapping.

When a sparse HAMMER2 container's backing UFS runs out of space, writes can
still report success and close can stall. Free space on the filesystem that
holds the container, let any pending close finish, then retry close as needed.

Close a busy mount after stopping its users. If an operation is interrupted,
retry `lurker unmount` by source or mountpoint to let Lurker check and release
the journaled resources. After an interrupted create, close by the original
destination and inspect the staging path reported by Lurker. Keep the original
image and use the native filesystem recovery tools on a verified copy.

OpenBSD RAID1C is an explicit two-file mirror. Size is per member.

```bash
lurker create --type raid1c --member ./mirror-b.img ./mirror-a.img 1
mkdir ./mirror-mount
lurker mount --type raid1c --member ./mirror-b.img ./mirror-a.img ./mirror-mount
lurker unmount ./mirror-mount
```

Keep both members and the `.raid1c.json` descriptor. To unlock an existing
array with only one surviving member, use
`lurker mount --type raid1c --degraded ./mirror-a.img ./mirror-mount`.
RAID1C uses a password and refuses forced replacement of existing files.

## macOS Drag-and-Drop Installer

Build a native release DMG on the Mac where you want to install it:

```bash
# One-time build tooling setup (not needed by people installing the app):
uv venv build/macos-dmg-tools
uv pip install --python build/macos-dmg-tools/bin/python -r scripts/requirements-macos-dmg.txt
build/macos-dmg-tools/bin/python scripts/build-macos-dmg.py
```

Open `dist/Lurker-0.1.0-macos-arm64.dmg` on Apple Silicon (or the `x86_64` DMG when built on Intel), then drag **Lurker.app** onto **Applications** and eject the image. The app bundles its CLI, helper, selected private backends, fonts, icons and UI resources. No `.pkg`, terminal installation, or separately installed Lurker CLI is needed.

The installer opens an 800-point-wide Finder window with an illustrated Retina background, fixed app/Applications icon positions, and hidden supporting files. Its saved Finder settings are authored directly, so building does not require Finder automation or changing system preferences.

The script builds the architecture of the current Rust toolchain, derives the minimum macOS version from the binaries, verifies the bundle signature and disk-image checksum, and writes a `.sha256` checksum next to the DMG. Apple encryption uses built-in system tools. The private VeraCrypt backend is bundled; its matching FUSE runtime remains a separately installed prerequisite. Optional directory backends include their private runtimes; a system Java or Go installation is not required. See `docs/macos-backends.md` for the qualified runtime boundaries and build arguments.

Local builds are ad-hoc signed and are not Apple-notarized. Distribution signing can use `CODESIGN_IDENTITY`, but notarization is a separate release step requiring a Developer ID distribution certificate and Apple credentials. See https://developer.apple.com/developer-id/.

## macOS Containers

The macOS backend implementations are:

- **Apple Encryption** (default): an AES-256 encrypted, read/write `.dmg` virtual disk with APFS inside. Encryption protects the disk image, not individual files or the host filesystem. This uses Apple DiskImages encryption, not system FileVault.
- **APFS (Encrypted)** (`--type apfs`): a plain disk image containing a natively encrypted APFS volume, or an unmounted external data partition initialized with `--force`. Password only. APFS unlock/lock uses `diskutil`; physical disks remain unqualified.
- **VeraCrypt**: a normal file container with AES, Serpent, or Twofish, SHA-512, and an exFAT filesystem inside.

Apple encryption uses the built-in `/usr/bin/hdiutil`. VeraCrypt unmount uses `/usr/sbin/diskutil` to reject busy filesystems. The packaged private VeraCrypt backend uses separately installed macFUSE with its kernel extension approved. Directory vaults use local FUSE-T/FSKit. For a source build, stage the private backend with `scripts/build-macos-backends.py`.

Build and install the same binaries as above. Keep `lurker-helper` next to `lurker-desktop`. On macOS the helper runs in the login user session; Linux pkexec/sudo escalation is not used.

```bash
lurker create ./vault.dmg 4
lurker create --type apple ./apple-vault.dmg 4
lurker create --type veracrypt --cipher serpent ./vault.hc 4
mkdir -p "$HOME/vault-mount"
lurker mount ./vault.dmg "$HOME/vault-mount"
lurker unmount "$HOME/vault-mount"
```

macOS create supports regular files only (minimum 32 MiB). Mount points must be empty; the final directory is created by the native tool if it is missing and its parent exists. It refuses physical disks, partitions, symlink targets, and overwriting an attached container. `--force` can replace an existing unmounted regular file only after creation succeeds. Apple images accept only `--cipher aes`, which selects AES-256. Passphrases are passed through stdin, never command arguments; spaces are preserved and embedded NUL/newline characters are rejected.

The desktop offers Apple Encryption and VeraCrypt on macOS, uses the same create/mount/unmount flows with no RO/RW selector. Its active list includes the current user's encrypted Apple disk images and VeraCrypt volumes, including containers mounted outside Lurker. Unmount accepts the container file, mountpoint, or its virtual device and detaches that one container. Tags remain Linux LUKS-only.

Existing Linux LUKS containers require Linux. Existing Linux VeraCrypt containers created by Lurker contain Btrfs, which macOS cannot mount natively. New macOS VeraCrypt containers use exFAT; Linux can read them with VeraCrypt. Apple disk images require macOS.

Native tool limitations are returned as errors and never justify replacing a previous container. During native testing, macOS rejected creating an encrypted APFS image directly on a mounted exFAT disk-image host; mounting an existing encrypted image from that host succeeded. Create on a supported host filesystem and copy the closed container if this native error occurs.

Apple disk-image background: https://support.apple.com/guide/disk-utility/create-a-disk-image-dskutl11888/mac

VeraCrypt command reference: https://veracrypt.io/en/Command%20Line%20Usage%20for%20Unix.html

## Notes

- `create` defaults to `luks` on Linux and `apple` on macOS. Use `--type veracrypt` or `createvc` for VeraCrypt creation.
- `create` defaults to `--cipher aes`. The only supported single-cipher create profiles are `aes`, `serpent`, and `twofish`.
- The create profiles are intentionally hardcoded and opinionated. They are defined in the code, not in an external config file.
- AES uses the updated LUKS2 + Argon2id profile from `ENCRYPTION.md`.
- Serpent uses the heavier Argon2id profile from `ENCRYPTION.md`.
- Twofish uses the `ENCRYPTION.md` sector-size tuning and automatically applies the documented open-time perf flags when a Twofish LUKS header is detected.
- VeraCrypt create supports the same three single-cipher choices and keeps `SHA-512` fixed. Device creation uses the full device size detected by VeraCrypt, with quick format.
- On Linux, `mount` recognizes LUKS metadata first; other sources are authenticated as VeraCrypt when opening. Encrypted VeraCrypt headers cannot be identified without the unlock credential. `unmount` reads the active mapper type. Use `--type` to pin the format.
- Privileged Linux VeraCrypt mounts use `cryptsetup --type tcrypt --veracrypt`, with the same `lurker_*` mapper naming, active-volume listing, filesystem handling, and cleanup as LUKS. Unprivileged mode uses the file-only userspace helpers.
- VeraCrypt supports normal volumes with either a password or one keyfile, using the default PIM. Password and keyfile together are deliberately unsupported. Hidden-volume controls and custom PIM are not exposed.
- Supplied passwords cannot be empty or contain NUL or line breaks. Leading/trailing spaces and Unicode are preserved. VeraCrypt keyfile-only authentication uses an empty native password internally.
- `-t TAG` is supported for LUKS source-path mount/unmount.
- VeraCrypt tags are still unsupported.
- Btrfs volumes are mounted with `compress=zstd`.
- File-backed create uses same-directory temporary files, atomic publication without overwriting unless forced, and atomic replacement when forced.
- The desktop app offers passphrase or keyfile authentication for LUKS and VeraCrypt. Passphrase creation requires confirmation; the Generate button uses system randomness (128 bits). Linux Privileged mode also offers a LUKS keys screen to list, add and remove independent credentials.
- The desktop app does not call the CLI binary. It talks to `lurker-helper` over a local stdin/stdout JSON contract.
- The CLI supports interactive terminal prompting; macOS create also confirms the passphrase. Passphrases are passed to crypto tools through terminal input or stdin, never command-line arguments.
- New Linux/BSD containers and recovery metadata belong to the user who authorized creation. Newly formatted filesystem roots use that user's ownership and private permissions, so ordinary applications can write after mounting. Existing filesystem owners and permissions remain unchanged when unlocked.

### Credentials and LUKS keyslots

`create` and `mount` accept `--key-file FILE` for LUKS, VeraCrypt, FreeBSD GELI and PEFS. Select an existing, non-empty regular file; its binary contents are used without trimming or text conversion. Without this option, the CLI prompts for a password. Apple disk images retain password authentication.

```bash
lurker create --type luks --key-file ./vault.key ./vault.img 4
lurker createvc --key-file ./vault.key ./vault.hc 4
lurker mount --key-file ./vault.key ./vault.hc /mnt/vault
```

On Linux, manage independent LUKS credentials with `keyslots`, `add-key`, and `remove-key`. LUKS1 has slots 0–7; LUKS2 has up to 32 slots, numbered 0–31, subject to header space. Each enrolled password or keyfile unlocks independently.

```bash
lurker keyslots ./vault.img
lurker add-key ./vault.img --new-key-file ./backup.key  # existing password is prompted
lurker add-key ./vault.img --key-file ./backup.key     # new password is prompted and confirmed
lurker add-key ./vault.img --key-file ./backup.key --new-key-file ./second.key
lurker remove-key ./vault.img --slot 1 --key-file ./second.key
```

`add-key --slot N` selects a free slot explicitly; omitting it lets cryptsetup choose. Existing slots are never overwritten. `remove-key` requires a credential for a slot you are keeping and refuses to remove the last usable slot. Slot management uses Linux Privileged mode; accessible regular-file headers can be managed by the CLI without elevation or mounting.

VeraCrypt keyfiles are an alternative to a password, not an independent backup slot: a container created with a keyfile requires that keyfile's contents. Lurker does not combine a password with a VeraCrypt keyfile.

## Verification

Native tests use only disposable file containers. The installed FUSE-T runtime can leave VeraCrypt service processes alive after dismount during repeated runs; native fixtures clean up only services naming their unique test files. Production operations return native runtime errors without killing unrelated processes.

Current verification target:

```bash
cargo check --workspace --locked
cargo test --workspace --locked
# Linux: native keyslot tests on disposable headers, no root needed
cargo test -p lurker-core --test keyslots_native -- --ignored --test-threads=1
cargo build -p lurker-cli -p lurker-helper
python scripts/test-credentials.py target/debug
# Linux: keyfile create/mount/persistence matrix using disposable loops and files
./scripts/test-linux-core.sh keyfile_round_trips
# Linux: run as your normal user after building the userspace helpers
./scripts/test-linux-userspace.sh
# macOS: native create/mount/remount/error tests using disposable files
cargo test -p lurker-core --test macos_native -- --ignored --test-threads=1
cargo test -p lurker-helper --test macos_native -- --include-ignored --test-threads=1
cargo build -p lurker-cli
python3 tests/macos_cli.py
```

Real Linux tests create fresh `/tmp` images and dedicated loop devices. They never target an existing vault. See `docs/linux-validation.md` for the full matrix and commands.

## License

This project is licensed under the GNU General Public License v3.0 only. See [LICENSE](../LICENSE).

### Cross-platform backend development

The approved backend matrix and implementation plan are in
`DIRECTIVES/LLM/ENCRYPTION.md` and `DIRECTIVES/PLAN/CROSS_PLATFORMS.md`.
Native qualification and remaining limits are recorded in
`DIRECTIVES/PLAN/CROSS_PLATFORMS_STATUS.md`. CLI directory creation uses
`create --type gocryptfs|cryfs|cryptomator|pefs <directory>` without a size or
cipher option. These backends retain their native fixed encryption profiles.
Explicit Linux `--type luks1` uses XTS/PBKDF2-SHA-512; the `luks` default remains
LUKS2/Argon2id. Backend/OS combinations outside the approved matrix are rejected.
BSD native containers use GELI/UFS (FreeBSD), CGD/FFSv2 (NetBSD),
softraid CRYPTO/FFS (OpenBSD), and LUKS1/UFS (DragonFly). Run native container
operations through the OS administrator authorization tool. NetBSD images must
be kept together with their `.cgdparams` recovery sidecars. NetBSD writable
mounts require FFS journaling (WAPBL). The first writable mount of an older
image may allocate a journal and requires free space inside the image.

If an interrupted GELI, CGD, softraid CRYPTO, BSD VeraCrypt, or
DragonFly LUKS1 create leaves a native session open while the requested
file is still absent, run `lurker unmount --type auto <requested-path>`
with administrator authority. Lurker verifies and closes the recorded
session and reports where the unpublished image remains for inspection.
For CGD, keep any staged `.cgdparams` file with that image.

OpenBSD mounts writable FFS synchronously for softraid CRYPTO, RAID1C and
VeraCrypt. OpenBSD read-only crypto attachment is unsupported. During
ordinary shutdown the bundled VeraCrypt engine closes its FFS mount
before detaching the backing device. A busy vault can prevent a clean
close. Stop consumers first and use `unmount` or `session-close` before
requesting shutdown if you need to confirm the close succeeded. An unclean
FFS can require a manual filesystem check before a writable mount. Keep
an untouched copy before performing any repair.
Native packages carry private third-party engines; host kernel tools and FUSE
remain prerequisites, with macOS FUSE installed separately. A Cargo-only build
does not include every private native engine.

Desktop administrator elevation requires an administrator-owned installed helper
and backend, including their parent directories. A user-writable Cargo build is
suitable for login-user workflows; it is not automatically elevated through
pkexec/sudo. Install the verified package for privileged desktop operations.

### Native APFS vaults on macOS

```bash
lurker create --type apfs ./native-apfs.dmg 1
lurker mount --type apfs ./native-apfs.dmg ~/vault-mount
lurker unmount ~/vault-mount
```

Auto detection supports these vaults. The outer image attaches without credentials while the inner APFS volume remains locked. Creation on a selected external data partition requires `--force` and erases that partition. Whole disks and internal disks are refused. Physical-hardware qualification remains pending.
