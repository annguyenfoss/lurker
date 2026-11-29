# Current support evidence — 2026-11-29

This audit underlies the README encryption and filesystem tables. It reviewed
the last 1,000 commits, inclusive of `c95fdbc318bffa49a000608571bc7b6d5c0f23ca`
and `c6dfbcafbe06d1cf6326f28687e3d0b28f12c41c`, relevant implementation diffs,
current dispatch/admission code, qualification directives, platform notes and
retained local receipts. Six platform reviews and a cross-cutting history review
were reconciled. This was a documentation audit: no new storage tests, builds,
host changes or runtime requalification were performed for that audit. The later
FreeBSD vanilla-CryFS change and its new checks are recorded separately below.
The subsequent focused automatic-reader checks are also identified separately;
they do not rerun the earlier writable/package matrix.

Windows, BitLocker, EFS and securefs were excluded from native qualification.
Their encryption roadmap remains. Every Windows filesystem cell uses the planned
circle; host-capability research does not qualify Lurker support. No Windows
product support or testing is claimed. Uncommitted NetBSD/OpenBSD
LKL work and unrelated Arch report edits were not treated as qualified support.

## Reading the README

Encryption icons describe system-tool integration versus an included engine,
with recorded native lifecycle coverage. They do not assert every filesystem,
source kind, frontend or fault scenario. The DragonFly VeraCrypt wrapper keeps
its existing classification; its private tcplay integration uses native device
mapper facilities. Planned cells may have completed feasibility assessments and
known porting barriers; they do not imply an active implementation job.

For Linux, macOS and the BSDs, the filesystem table benchmarks VeraCrypt or
native OS disk/container encryption. Both ticks require an actual Lurker
Create + Read/Write workflow, normal close/reopen and persistence evidence.
The limited tick identifies material filesystem-feature or disk-backend
restrictions. Directory-engine backing limits are assessed separately and do
not lower these cells. Routine host packages, drivers, configuration and matching
kernel modules are prerequisites for either tick, not limitations by themselves.
Neither tick means exhaustive filesystem certification or a complete encryption
× filesystem × source-kind × frontend matrix.

This benchmark gives FreeBSD, OpenBSD and NetBSD exFAT and NetBSD UFS1/UFS2
the full tick for their qualified disk/container workflows. CryFS/PEFS backing
restrictions and CryFS writable-mapping limitations remain in the separate
directory-engine evidence below; they do not downgrade those disk filesystems.
This changes neither the historical receipts nor the frozen numeric scores.

The mount policy has no user-selectable access mode. Ordinary mount chooses
read/write when an eligible driver supports it, otherwise the available reader
automatically, without an additional warning, prompt or special notice. Creation
still requires writable support. This policy does not by itself establish that
a previously inaccessible reader has been restored or natively verified. The
four restored reader cells have the focused native evidence below.

An unavailable cell can have a completed assessment. Diagnostic readers,
formatters, build successes and withdrawn prototypes do not establish a usable
public Lurker workflow. FreeBSD APFS and OpenBSD ext4/XFS/APFS now have verified
ordinary read-only mounts of existing VeraCrypt file containers. They remain
reader-only, not Create + Read/Write support. DragonFly XFS/APFS remain
unqualified; their research/internal adapters do not establish public support.
`credentials.rs::validate_request` still rejects user-selected read-only mode;
automatic filesystem-capability routing uses the single ordinary mount action.

`DIRECTIVES/PLAN/FILESYSTEM_ROUND/AUTOMATIC_READERS_20261129.md` records the
four focused native checks for product change `78fca34`: ordinary CLI mount,
known PDF/text hashes, kernel-observed read-only access and normal unmount.
FreeBSD APFS uses the verified VeraCrypt regular-file view. OpenBSD ext4 uses
its compatible native feature profile; XFS/APFS use the auxiliary regular-file
view with the selected terminal extent and derived offset. This does not claim
creation, writes, physical providers, GUI flows, reboot or package replacement.

The frozen numeric filesystem-support scores in
`DIRECTIVES/PLAN/LAST_STATUS_BEFORE_GOL_CRASH.md` remain unchanged, as required
by `DIRECTIVES/LLM/FILESYSTEM_QUALIFICATION.md`. README ticks report practical
workflow qualification and restrictions; they are not a recalculation of those
scores or a mapping from completion ranks. Finished work can retain limitations.

## Linux — all six distributions

LUKS1/LUKS2 remain system integrations; VeraCrypt, gocryptfs, stable CryFS and
Cryptomator remain included engines. All ten filesystem rows have native
Create + Read/Write evidence on qualified Arch, Debian, Ubuntu, Fedora,
openSUSE and Gentoo configurations. Kernel cohorts and driver prerequisites
differ; this does not establish every filesystem on one stock booted kernel.

- `DIRECTIVES/PLAN/NATIVE_FRESH_20261127/GENTOO_RESULTS.md`, ten-filesystem
  table and prerequisites: disk methods and directory backings, container and
  scratch-device dimensions, caller I/O, persistence and feature limitations.
- `DIRECTIVES/PLAN/NATIVE_FRESH_20261127/DEBIAN_RESULTS.md`, filesystem
  table: all ten rows and six applicable encryption methods, with separate
  kernel cohorts for HAMMER2/OpenZFS.
- `ARCHLINUX_UFS1.md`, `UBUNTU_UFS1_CONFIG.md` and `GENTOO_UFS1_CURRENT.md`
  in the native-fresh directory: established matching write-enabled UFS1
  module configuration and subsequent product/device qualification.
- `DIRECTIVES/PLAN/HOST_FINISH_20261128/results/{archlinux,debian,ubuntu,
  fedora,opensuse,gentoo}.md`: later NTFS fresh-root privacy qualification and
  scoped namespace closeout. The UFS2 unlink/daemon defect on Debian, Ubuntu
  and Fedora was repaired and requalified; openSUSE completed its applicability
  and all-ten-filesystem supplement. Earlier failures remain historical.

Source: `crates/lurker-core/src/linux_workflow.rs` formatting, private-root
initialization and native mount dispatch; `system.rs` formatter discovery;
`userspace.rs` login-user filesystem admission. APFS uses an experimental
external driver. UFS1 lacks ACL/xattr parity and needs `CONFIG_UFS_FS_WRITE`;
UFS2 uses the corrected experimental userspace writer. HAMMER2 and OpenZFS
need matching modules/kernels. Login-user VeraCrypt excludes APFS, UFS2,
HAMMER2 and ZFS; the ten-row evidence includes privileged native routes.

Relevant changes: `4cdd3e6` protects newly formatted NTFS roots while preserving
existing metadata; `215c31b`, `b8e449b` and `ca4b0f6` repair/reproduce userspace
UFS2 fragment handling; `87a33b7`, `121172a` and `d0cee9c` close configured
UFS1 work. These passes do not certify experimental-driver production reliability.

## macOS

Apple encrypted images, encrypted APFS data volumes, private VeraCrypt and the
three directory engines have native lifecycle coverage. Eight filesystem rows
have actual Create + Read/Write routes; UFS1 and HAMMER2 remain unavailable.

- `DIRECTIVES/PLAN/NATIVE_FRESH_20261127/MACOS_RESULTS.md`: native APFS,
  exFAT, ext4, NTFS, UFS2 and ZFS file workflows and directory backings;
  guarded APFS/VeraCrypt virtual partitions. Toshiba APFS, Cryptomator and
  VeraCrypt hardware samples used separately identified staged binaries; they
  were not rerun against the final package. VeraCrypt physical qualification is
  exFAT, not all file-supported filesystems.
- `DIRECTIVES/PLAN/HOST_FINISH_20261128/results/macos.md`: installed native
  Btrfs/XFS Create + Read/Write, namespace, payload reopens, privacy, busy close
  and failed-close retention. Native-policy package `52e6249` separately passed
  80 CLI checks and the final ext4/exFAT boundary checks.
- `results/macos-integration-20261129.md` in that directory: merged-source
  checks retain the original installed-candidate identities; no new installer
  or runtime matrix is implied.
- `DIRECTIVES/PLAN/PAIR_PROGRESS_20261128/macos/{ufs2,ntfs,zfs}.md`: feature
  limits and the distinct backend/provider scopes.

Source: `crates/lurker-core/src/macos/filesystems.rs::requested` selects the
native guardian for Btrfs/XFS; `macos/apfs.rs` implements APFS encryption;
`macos.rs` dispatches the native workflows. `native/macos/guardian-service.md`
documents prerequisite installation and provider admission. Btrfs requires at
least 2049 MiB and XFS 513 MiB; only writable regular-file VeraCrypt views are
admitted. Apple images, mapped/physical providers and legacy VM/network
transport are excluded from this route.

VeraCrypt requires separately installed macFUSE/kext. Directory engines require
local FUSE-T FSKit; the qualified full bundle uses FUSE-T 1.2.9 for gocryptfs.
For other filesystem setup, consult the exact native-fresh/host-finish report
and `native/macos/apple-filesystems.md` or `native/macos/fuse-ufs.md`, retaining
the later scope corrections above. ext4 needs the qualified native driver and
the gocryptfs AppleDouble boundary configuration. NTFS retains mode/ACL limits.
UFS2 is experimental, refuses cross-parent directory moves and does not admit
Apple mapped providers. ZFS uses qualified native single-vdev pool workflows.

No macOS reboot was performed. The latest closing scope excludes actual release
GUI storage interaction; earlier helper/callback tests remain scoped evidence.
Physical Btrfs/XFS, full Linux/macOS round trips and VeraCrypt flush-forwarding
investigation remain deferred in
`DIRECTIVES/FUTURE_WORK/MACOS_LINUX_INTEROPERABILITY/`.

Relevant changes: `671fa06` APFS encryption, `7984df0` Apple ext4/NTFS/ZFS,
`479dee5` guarded VeraCrypt partitions, `179bd25` guardian integration,
`a9c79dd` native VeraCrypt package policy and `d62a5b1` local FSKit admission.

## FreeBSD

GELI/PEFS remain native integrations; VeraCrypt, gocryptfs, CryFS and
Cryptomator are included. CryFS and Cryptomator are no longer WIP. Nine
filesystem rows have actual Create + Read/Write workflows; APFS has restored
read-only import support for VeraCrypt file containers. Earlier read-only CLI
imports passed at `c2e1313`; `d8f4a82` removed public read-only requests without
replacing that selection with
automatic driver-capability routing. This made the reader inaccessible as a
consequence of the selector removal. The recorded policy did not require
abandoning reader-only drivers. Product change `78fca34` restores automatic
selection of that reader. The focused native check passed ordinary mount,
PDF/text hash verification, observed read-only access and normal close; its
receipt is `/srv/lurker-fresh-20261127/fixtures/automatic-reader-20261129/import-veracrypt-apfs-wcyiqhl0/result.json`.

- `DIRECTIVES/PLAN/HOST_FINISH_20261128/results/freebsd.md`, installed
  acceptance and configured shutdown sections: exact product `7c919a7`, native
  package install/remove/reinstall, actual desktop callbacks, file/device
  workflows, all four GELI/VeraCrypt Btrfs/XFS file rows and corresponding
  guarded data-partition rows. The later 43-mount and 18-mount reboot cohorts
  are configured ordinary shutdown, not stock shutdown or power-loss proof.
- `results/freebsd-retirement.md`: native merged-source checks and a fresh
  GELI/XFS desktop lifecycle; prior qualification keeps its artifact identity.
- `native/freebsd/lkl/README.md`, current product-admission section: external
  guardian marker5, formatters, FUSE, protected executable ancestry and empty
  caller-owned private mountpoint below protected traversable ancestors.
- `native/freebsd/README.md`: opt-in shutdown configuration and measured
  watchdog sizing. The package ships dormant service files; it does not enable
  them. Stock shutdown previously stalled and is not qualified.

Source: `crates/lurker-core/src/bsd.rs` routes writable Btrfs/XFS through the
persisted live guardian; reading only the older generic filesystem mount
function misses this route. `bsd/freebsd/filesystems.rs` validates formatting
and 512-byte geometry. Guarded VeraCrypt partitions additionally require the
private native device-flush protocol1 runtime.

ext4 uses the native ext2fs subset. PEFS cannot use NTFS/exFAT backing. The older
bundled CryFS's durable hardlink publisher failed there even though matched
upstream CryFS succeeded. Source change `5646cc6` removes all CryFS source
patches from FreeBSD and requires an empty patch inventory when packaging;
other platforms retain their existing patch sets. FreeBSD's native CMake
configuration, host FUSE2 dependency, runtime checks and license inventory remain.
The older patched package's shutdown/crash results do not qualify vanilla CryFS.
PEFS HAMMER2 ciphertext cannot use a ZFS plaintext
mountpoint. ZFS accepts only private single-device disk-leaf pools with the
documented topology limits. HAMMER2 uses the external port.

Focused verification of `5646cc6df73d4064a8c64765b71370f63426c791` on
FreeBSD 15.1-RELEASE-p7 passed in run `20261129T160843Z-6782879c`:
23 folder-builder, 62 Unix-stager and 18 macOS-manifest tests, followed by a
clean native CryFS 1.0.3 build and version check. The manifest records upstream
revision `5d0cc36785d93e12250696a3ffc928042f2e8d61`, `patches: {}` and engine
SHA-256 `c13da894d14fc7fc6902007b82f9e085e6885148841c4726d48358a89e770013`.
The upstream NTFS/exFAT payload controls remain the previously recorded native
evidence in `DIRECTIVES/PLAN/NATIVE_FRESH_20261127/FREEBSD_RESULTS.md`.
No new storage/reboot matrix or installed-package replacement was performed.

Relevant changes: `be2d05e` managed Cryptomator close, `c6dafda` GELI Btrfs/XFS
files, `d497e15` private VeraCrypt files and `7c919a7` guarded data partitions.

## NetBSD

CGD remains the native integration. CryFS is included and has installed
CLI/helper/Slint qualification. VeraCrypt, LUKS1/LUKS2, gocryptfs and
Cryptomator remain planned with documented native port/driver barriers.
Seven filesystems have actual Create + Read/Write workflows. CGD's UFS1/UFS2
and exFAT receive full ticks in the disk/container benchmark; directory-engine
limits do not lower them. Btrfs, XFS and APFS remain unavailable.

- `DIRECTIVES/PLAN/NATIVE_FRESH_20261127/NETBSD_RESULTS.md`: 14 CGD
  container/GPT cycles, 12 of 14 CryFS backing cycles, installed/frontends,
  representative reboot and application limits. exFAT excludes CryFS.
- `DIRECTIVES/PLAN/HOST_FINISH_20261128/results/netbsd.md`: namespace/deletion
  closeout and the original encrypted CGD/ZFS fixture's configured graceful
  shutdown/reboot. Earlier recovery using force is separately labeled and is
  not a normal-import pass.
- `results/netbsd-close-investigation.md`: NTFS first-close EBUSY after the
  CryFS backing workload is unfixed, reproduced with pristine and corrected
  host libraries. CGD-only controls close normally. Explicit ordinary retries
  succeeded; no automatic retry or kernel repair was added. A narrow
  CryFS exiting-state interpretation correction was validated separately; its
  development candidate is not new optimized-release qualification.
- `native/netbsd/README.md`: corrected puffs/ReFUSE/perfuse prerequisites,
  native user-mount/device access and writable-mapping limitations.

Source: `crates/lurker-core/src/bsd/netbsd/filesystems.rs` admits CGD's seven
matrix filesystems (and FAT32), uses the restricted ext4 feature profile and
requires WAPBL for FFS. The qualified host configuration uses the external
HAMMER2 driver's established `HAMMER2_WRITE=1` build setting. `folder.rs` admits
CryFS but excludes NetBSD gocryptfs/Cryptomator. Base ReFUSE lacks shared
writable mappings, so CryFS SQLite WAL fails. NTFS additionally requires the
documented native access-library gates and socket-buffer setting.
The disk-filesystem tick remains limited by fixed caller UID/GID and modes and
unsupported named ACL changes. The CryFS backing-close condition above is
separate from this disk/container benchmark.

ZFS reboot evidence depends on documented `/etc/rc.shutdown.final` normal pool
export. Stock import/host-ID limitations, direct reboot/crash and abrupt-loss
durability remain outside that pass. Back up mandatory CGD parameter sidecars;
physical recovery parameters are keyed by checked GPT UUID under
`/var/db/lurker-cgd/`.

Relevant changes: `8e09ac8` native permission gates, `fcf09fb` installed matrix,
`7cc2077` original-fixture closeout, `438b88e` narrow close-wait interpretation,
`07c2f0c` bounded unfixed-NTFS outcome and `700bdde` merge.

## OpenBSD

softraid CRYPTO/RAID1C and private VeraCrypt qualify UFS1, UFS2, NTFS and
exFAT through block encryption. Ordinary VeraCrypt file-container mounts also
qualify read-only access to compatible ext4, XFS and APFS imports. The focused
checks verify known PDF/text hashes, kernel-observed read-only access and normal
close. Receipts are under `/tmp/lurker-auto-ro-20261129/` in
`import-ext4-g2rkdv7l`, `import-xfs-e40oykcp` and `import-apfs-5nb29_ls`;
the automatic-reader report records the exact inputs and scope.
Included CryFS qualifies UFS1/UFS2/NTFS
backings; exFAT cannot provide its required safe hardlink publication.
LUKS1/LUKS2, gocryptfs and Cryptomator remain planned. HAMMER2 has no eligible
qualified route on the assessed current OS; an older writable-port proposal
does not establish support.

Evidence: `DIRECTIVES/PLAN/NATIVE_FRESH_20261127/OPENBSD_RESULTS.md` and the
retained `final-ordinary-route-index.json` record 12 block-container and 12
physical block passes, three CryFS passes in each backing batch, the two exFAT
failures, installed GUI callbacks, conformance and four representative ordinary
reboot passes. Source/package identities include `123d177` and `8c6f2b6`;
`c47350f` records final installed/reboot evidence.

Source: `crates/lurker-core/src/bsd/openbsd/filesystems.rs` accepts only the
four qualified create selections. Its reader branches now select ordinary
read-only access automatically; they do not supply writable mounts. `folder.rs`
admits native confined CryFS and excludes the two other planned directory
engines. `native/folder/cryfs/README.md` and the OpenBSD result report document native
prerequisites. CRYPTO/RAID1C use checked whole disks; VeraCrypt uses checked
data partitions. The follow-up host-finish round assigned no OpenBSD work.

## DragonFly BSD

LUKS1 and the private VeraCrypt wrapper qualify ext4, UFS1, HAMMER2, NTFS and
exFAT for containers and checked data partitions. Btrfs, XFS, APFS, UFS2 and
ZFS have no qualified current workflow. LUKS2 has no implemented native adapter;
its former WIP cell now indicates planned support.

- `DIRECTIVES/PLAN/NATIVE_FRESH_20261127/DRAGONFLYBSD_RESULTS.md`: product
  `8ca1a4e`, 36 final native lifecycles, caller/foreign-user checks, installed
  package/frontends and six representative ordinary reboot checks. Native
  fuse-ext2, NTFS-3G and libfuse prerequisites/repairs remain external.
- `DIRECTIVES/PLAN/HOST_FINISH_20261128/DRAGONFLY_REMAINING_20261129.md`:
  final installed directory product `932ef51`, 120 CLI checks, nine helper
  cycles, 69 recovery assertions, five-backing coverage and ordinary reboot
  hashes. gocryptfs/Cryptomator I/O runs as the login user with authorized
  native mount/close; CryFS runs its trusted engine as root with the upstream
  allocator. Cryptomator includes a private Java runtime. GUI storage
  interaction, OS repair and further full-storage work were excluded.
- `results/dragonflybsd.md`: merged-source native checks preserve original
  installed qualification identities. The merge is `4f96a71`; `c95fdbc`
  records validation and evidence preservation.

Source: `crates/lurker-core/src/bsd/dragonfly/filesystems.rs` admits exactly
the five matrix filesystems (plus VeraCrypt FAT32 outside this matrix).
Commits `cf6841a` and `1f627f9` introduced writable NTFS/exFAT and ext4;
`6a4b88c` added checked partitions. `8bacdbe`, `3ab25eb`, `4739d16`,
`8244bf4`, `c18271d` and `932ef51` complete the eligible directory integration.

Ordinary passes do not resolve historical HAMMER2 fsync/power-loss data loss,
the full-storage stall or the later HAMMER2 panic. The interrupted exFAT vault
resumed with all five hashes intact. Old cryptsetup security/maintenance limits
also remain. See `DIRECTIVES/PLAN/CROSS_PLATFORMS_STATUS.md` and
`DIRECTIVES/INCIDENTS/20261129-dragonflybsd-full-storage/README.md`.

## File encryption and superseded records

`DIRECTIVES/PLAN/FILE_ENCRYPTION.md`, native CLI results, supports the existing
age/GnuPG/OpenSSL cells: eleven native hosts at `2fde23b`, 220 byte-identical
restores and 33 expected wrong-passphrase rejections. This is CLI-only.
age is included; GnuPG and OpenSSL CMS use optional installed dependencies.

The following records remain useful history, but their old pending/unsupported
wording must not override later qualified routes:

- `docs/filesystem-support-matrix.md` and `docs/filesystem-integration-matrix.md`
  are research/proposals, not current installed-product tables.
- `docs/macos-filesystems.md` includes old VM/network and unavailable Apple
  filesystem statements. The final XFS refusal in `docs/macos-backends.md`
  describes a superseded driver, not the current guardian route.
- Early native-fresh and pair-progress FreeBSD guardian/Cryptomator,
  NetBSD ZFS and DragonFly directory checkpoints precede final host-finish
  acceptance. Preserve their failures and original artifact identities.
- `ALL_HOST_PLAN_TEST_AUDIT_20261129.md` froze an earlier DragonFly snapshot;
  final directory-engine acceptance supersedes its unfinished-work statements.
- `DIRECTIVES/PLAN/KERNEL_SCOPE_RECONCILIATION_20261128.md` cuts experimental
  NetBSD/OpenBSD/DragonFly LKL routes and novel kernel changes. Their preserved
  sources, controls and prototype successes do not qualify product support.
- Withdrawn DragonFly allocator/bootstrap inventions remain archived under
  `DIRECTIVES/INVENTIONS/`; their historical passes were not reused to qualify
  the final ordinary route.

The README and approved-backend matrix were reconciled with these latest
records. No historical report, finalized numeric score or retained failure was
rewritten into a pass.

## Documentation validation

GitHub's Markdown API rendered the edited README; its sanitized output was
previewed inside the actual repository page using GitHub's own stylesheet.
The original three encryption tables, headings and styling are preserved.
At 1280, 1440 and 1920 pixel desktop viewports, each encryption table filled
the 838 pixel article without horizontal overflow. Every OS header occupied
one line; softraid occupied exactly two lines. The rendered encryption and
filesystem tables were visually inspected. Narrow layouts can still use
GitHub's native table scroller; the unbroken seven-OS header retains its
existing intrinsic width constraint.

Structural checks cover all 18 encryption methods, seven OS columns, ten
filesystem rows, preserved encryption-cell content during layout restoration,
and planned circles throughout the Windows filesystem column. Whitespace
checks are scoped to the edited files. Preview HTML, screenshots and layout
measures are retained locally under
`target/goal-validation/readme-support-20261129/`.
No Rust or storage tests were rerun for these documentation-only changes.
