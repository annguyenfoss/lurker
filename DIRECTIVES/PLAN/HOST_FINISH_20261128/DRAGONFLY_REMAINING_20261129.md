# DragonFly remaining work: assessment and execution plan

## Completion audit — 2026-11-29

**Assigned Lurker work: FINISHED. Remaining in the agreed scope: none.**
This is native CLI/helper qualification of the committed host branch. GUI
acceptance, new double-encryption tests, storage-exhaustion/OS repair and global
merge/public release are outside this handoff. The older checkpoints below are
historical assessments; their pending/blocked wording is superseded here.

| Item | Final assessment and decisive evidence |
| --- | --- |
| gocryptfs integration and retained close | Corrected integration/package installed. Final explicit/Auto CLI 20+20 and three helper cycles passed. The existing 32-assertion target/source/recovery pass at `2e7b2a4` is retained: its Go engine `9863975e...` and native helper `c636da96...` match the final artifacts, and native close source is unchanged. Fresh failure checks passed 23 assertions. No live retained failed mount/worker remains. |
| CryFS | Trusted root execution uses the upstream allocator, publication fix 1 and startup allowance 2. The custom allocator/bootstrap remains excluded. Final engine `6078d3e5...` passed 40 installed CLI checks, all five plain backing helper flows, private publication, caller/foreign-user permissions, busy close, worker/monitor loss, persistence and reboot. Static Boost linkage uses normal documented build options; cipher/KDF/key handling is unchanged. |
| Cryptomator | Recovered native provider/layout, upstream-jextract bindings, directory sync, ordinary natural-close handling and shared core/helper admission are integrated. Private runtime/notices/source provenance validate. Final installed 40 CLI checks, three helper cycles, 23 recovery assertions and reboot passed. Pinned CryptoFS/cryptolib/SIV JARs are unchanged. |
| Five backing filesystems | ext4/UFS1/HAMMER2/NTFS/exFAT normal lifecycle coverage is complete. Go reuses five successful 24-check cases at `3c36422` under their original encrypted-outer identities; no new two-layer test was run or required. CryFS has final installed plain-backing results. Cryptomator reuses the qualified UTF-8 component's four plain-image/outer-reopen passes plus HAMMER2 evidence; final installed package acceptance is separately identified. Withdrawn custom-allocator-dependent passes do not count. |
| Device and reboot | All three engines passed ordinary helper cycles on the same plain 16 GiB HAMMER2 scratch device. Shared ordinary guest reboot changed boot seconds from `1795952254` to `1795952966`; every engine reopened with all five pre-reboot hashes equal and then closed normally. No shutdown hook or repair was used. |
| Delivery | Product source `932ef5111396a51d5471ea8d01df163eec006c5d`; native wrapper `420450c88e08587c4c245c34722078e451910d89`. Both products and internal helper built in release mode; the 1,209-entry native package installed successfully with source/runtime/notices, payload/link and dependency checks. CLI/helper acceptance totals 120 passed, zero failed/skipped, plus nine normal helper cycles. Desktop binary is included; GUI acceptance was excluded by the user. |
| Failure and resource accounting | Fresh installed campaign passed 23 assertions per engine (69 total), including public-source refusal, actual foreign UID/EUID/GID with traversable external ancestors, busy close, verified owned-worker SIGKILL and supervisor loss. Unconfirmed closes stayed failed, followed by verified reopen. Final accounting found zero FUSE mounts, workers, vnode leases or crypto mappings and an available operation lock. The plain scratch mount was then normally unmounted with exit 0. |

Package SHA-256:
`f0ba826af3601faf99ad50feeabc642fa5e1cfb3c87c3a8e30a695a4dfa2b6d3`.
Artifact: `/srv/build/lurker-host-finish-20261128/dragonflybsd/final-package-932ef51/lurker-0.1.0.pkg`.
Final CLI/helper and recovery reports use the actual `/usr/local` installation,
not a staging prefix. Older Go/backing and Cryptomator-component evidence stays
attached to its own source/artifact identity; it is not relabeled as a new run.
Native LUKS1/VeraCrypt qualification at `8ca1a4e` remains closed and reused.

### OS failure, successful resume and retained resources

A HAMMER2 I/O error/assertion interrupted the final exFAT CryFS verification mount
after completed write/append and two normal closes. This ordinary case had free
space; the kernel panic is an unresolved OS risk, not a fixed defect or evidence
that an encryption method is unavailable. Four-disk external snapshots and the
console were preserved before resetting the panicked VM. The retained vault
subsequently matched all five hashes, closed normally, and passed another outer
detach/reattach/reopen verification. Original interruption and first resume-harness
refusal remain separate from the successful `resume-result-002.json`. That reset
is not counted as the later successful ordinary reboot qualification.

Stock `/etc/rc.d/cleanvar` recursively removes non-directory files under
`/var/run` at boot. Thus 26 private runtime directory shells remain, with no
session records or live owners. Test reports preserve the recorded failures and
responses; the panic disk snapshot retains pre-recovery state. No clean-close
receipt is inferred from boot cleanup. All vault/backing/secret fixtures, the
attached unmounted scratch disk, root-owned package/development prefixes and
off-host source/output archives remain intentionally retained. The failed
incremental-cache scratch copy was never activated. Root has about 3.6 GiB free.
No kernel/driver repair, cipher/KDF/key-management change, custom allocator or
replacement broker framework was introduced.

### Final evidence index

Evidence root: `/srv/build/lurker-host-finish-20261128/dragonflybsd/`.

- `final-package-932ef51/`: native package, wrapper receipt and installation checks.
- `final-source-932ef51/`: frozen source manifest, native build/component audit and controllers.
- `final-acceptance-932ef51/checkpoint.json`: all six installed CLI runs and three helper receipts.
- `cryfs-static-boost-20261129/five-final-backings-checkpoint.json`: final CryFS backing cases and separate exFAT resume.
- `cryptomator-package-20261129/utf8-cli-four-backings-checkpoint.json`: preserved qualified component/four backing cases.
- `final-recovery-932ef51/result.json`: 69 assertions, actual identities/signals, retained-close errors and readbacks.
- `final-reboot-932ef51/{prepare,verify}.json`: distinct boots, 15 matching hashes and post-reboot normal closes.
- `final-accounting-932ef51/{result,scratch-close}.json`: process/mount/mapping/vnode/lock accounting and final plain scratch close.
- `vm-diagnosis/final-package-interruption-20261129/`: panic screenshot, disk snapshot identities and recovery facts.
- `final-docs-20261129/geometry.json`: candidate README rendered by GitHub Markdown API and inspected in a GitHub article; tables fit the 839 px article, OS headers remain single-line, and softraid keeps two lines. Preview only; no publish/push.

Earlier Go five-backing and 32-assertion receipts remain under the canonical
`target/goal-validation/host-finish-20261128/dragonflybsd/validation/` directory,
respectively `current-go-backings-20261129/` and
`installed-go-product-20261129/20261128T225451Z-967924e9/job/`.

## Installed acceptance and recovered OS panic — 2026-11-29

The installed `932ef51` package passed **120 CLI checks** (20 explicit + 20 Auto
per directory engine), zero failed/skipped, plus three helper payload/normal-close
cycles per engine. Receipts include actual `/usr/local` package manifests and
engine hashes. Off-host summary: `final-acceptance-932ef51/checkpoint.json`.

The final static-Boost CryFS artifact then passed UFS1, ext4 and NTFS plain backing
helper cycles and outer detach/reattach verification. exFAT completed write, append
and two normal closes; its third mount was interrupted by an OS panic. The VM
console showed HAMMER2 I/O error 5 followed by assertion `dio->bp == NULL` in
`_hammer2_io_getblk`, `hammer2_io.c:254`. No storage-exhaustion test was active;
last root free space was 3,731 MiB. The hypervisor reported no block-device error.
The panic stack establishes the kernel failure, not an encryption-engine cause.

The four-disk state was preserved by an atomic external libvirt snapshot before
resetting the panicked VM. New boot seconds: `1795952254`. Disk serial/PCI/size
were rechecked; the same plain HAMMER2 scratch remounted and installed package
checksums passed again. No kernel/driver patch, sysctl workaround or filesystem
repair was applied. Panic image, XML/disk identities and incident facts are under
`vm-diagnosis/final-package-interruption-20261129/`. The original interrupted
exFAT receipts remain unpassed; a separate resume is verifying the retained
vault's five post-append hashes and normal/outer closes. This reset is recovery
from failure, not the outstanding ordinary reboot-persistence qualification.

## Final native package installed — 2026-11-29

Product source `932ef5111396a51d5471ea8d01df163eec006c5d` built all three
release binaries successfully. Full staging passed its source, notice and ELF
dependency audit. Native wrapper commit `420450c88e08587c4c245c34722078e451910d89`
created and verified the 1,209-entry package. SHA-256:
`f0ba826af3601faf99ad50feeabc642fa5e1cfb3c87c3a8e30a695a4dfa2b6d3`.
Selected backends are gocryptfs, CryFS, Cryptomator, LUKS1 and VeraCrypt.
Administrator-owned installation replaced the earlier Go-only directory package;
all 1,187 regular payload hashes and 21 legal symlinks, pkg checksum/dependency
checks, CLI help and helper capabilities passed. A verified package copy is
retained off-host at `final-package-932ef51/lurker-0.1.0.pkg`.

Packaging exposed host Boost DSOs with RPATH `.`. The audit was not relaxed and
OS libraries were not modified. The CryFS builder now uses FindBoost's documented
component-library cache overrides to select the installed static Boost archives,
recording their hashes and retaining the package license. Only three executables
were relinked; no source recompilation or crypto/allocator change was made.
The new engine is `6078d3e540d9f8c891112b994041121e378c9542a2682c8438ebe652f107f47d`.
Native component/source/ELF validation and all 23 builder tests passed. The native
wrapper also needed to accept literal `$` in four ordinary jextract-generated
Java source names; all seven wrapper tests and actual package byte verification
passed. Original preflight/provenance/staging/wrapper failures remain preserved.

Installed CLI/helper acceptance is running. The new CryFS linked artifact still
needs installed backing checks; interruption/recovery, representative device
reboot and final resource accounting remain open. Earlier development-prefix
passes retain their original engine identities. GUI and encrypted-outer tests
remain excluded. Evidence: `final-source-932ef51/`, `final-package-932ef51/`,
`cryfs-static-boost-20261129/`, and guest `final-package-932ef51-002/install-result.json`.

## Cryptomator UTF-8 CLI and five-backing checkpoint — 2026-11-29

Launcher commit `c18271d1d640543923cf850b05cc4866b5213c52` selects the
installed `en_US.UTF-8` locale. A matched Unicode-path initialization control
failed under C and passed under UTF-8. No JAR or crypto/key behavior changed.
Native builder tests passed 10/10. The trusted development prefix
`/usr/local/libexec/lurker-directory-all-utf8-20261129` passed **20 explicit +
20 Auto CLI checks**, zero failed/skipped. Rust inputs remain the tested
`8244bf4`; the wrapper and source README are the only changed component files.

Cryptomator also passed shared-helper create, write/append/verify and three
normal close cycles on each existing plain UFS1, ext4, NTFS and exFAT image.
Each then passed payload verification and normal close after outer unmount,
vnode detach, reattach and remount. Existing CryFS vaults were preserved.
Together with the HAMMER2 device CLI/helper evidence, normal lifecycle coverage
now includes all five backing filesystems. This is development-prefix evidence,
not final installed-package, interruption/recovery or reboot qualification.
All four outer image mounts/vnodes closed; checkpoint found zero FUSE mounts.
The plain HAMMER2 scratch remains intentionally mounted.

Exact-source component/runtime/notices validation passed against `c18271d`;
component manifest SHA-256 is
`9d906d0ce3fec5a334c137ded66835ec46f00a301242f5900799d259b77ecbdd`.
Receipts: `cryptomator-package-20261129/utf8-cli-four-backings-checkpoint.json`
and `final-source-c18271d/cryptomator-staging-result.json` under the existing
off-host DragonFly evidence root. Final native product build is in progress.
Root free space recovered to approximately 4 GiB after ordinary bulkfree.
Recovery/interruption, representative reboot and final installed acceptance stay
open; GUI and encrypted-outer tests stay excluded.

## Cryptomator shared integration and runtime package — 2026-11-29

The existing native provider now integrates with the shared core/helper and
private builder (`454d432`, `6c019e4`, `4739d16`, `8244bf4`). jFUSE stays0.7.3;
upstream jextract regenerates native bindings. Fresh ABI controls passed34
assertions/eight callbacks. The full component includes a reduced native Java
runtime, original source archives, derived sources, LGPL/GPL/JDK notices and the
unchanged shared native mount helper `c636da96...`. All16 Java tests and71
builder/stager tests passed; exact-source component validation passed against
`6c019e40cd57ba8ab30b8a7b19bffea97a2bf5a6`. CryptoFS/cryptolib/SIV JARs are unchanged.

Core/helper native checks passed99 tests (zero failed, four ignored). The first
helper mount exposed one missing supervisor allowlist entry; no engine/mount
started. Its journal was verified unmounted/process-free and archived as failed.
The next close exposed the generic Java SIGTERM path, which interrupted the
native entry before its close acknowledgment. Both actual failures remain failed.
The small integration corrections admit the provider and wait for its natural
FUSE-loop completion on DragonFly. The created vault was reused: append verified
its original payload first, then final verification and two natural helper
closes passed using `/usr/local/libexec/lurker-directory-all-d78609af`.

CLI conformance then stopped at a Unicode vault pathname during initialization.
The guest Java process uses US-ASCII native pathname encoding under C locale;
its installed `en_US.UTF-8` locale yields UTF-8. A launcher-only locale correction
is being validated. Outstanding work: finish this CLI case and remaining plain
filesystem cases, recovery/interruption, reboot and final installed acceptance.
GUI and encrypted-outer tests remain excluded.

Space accounting found large terminal compiler outputs. Five old Cryptomator
prefix/image copies were archived off-host and all559 files verified before
retirement; archive SHA-256 `0adb556cea6b0df71e16314b34f8d70c45d912ac3697757bb9d291bf8afc085d`.
A scratch copy of the incremental cache failed readback with HAMMER2EIO; no
engine was running, no copy was activated and no OS patch was attempted. The
original cache's4570 files were independently archived and verified off-host
(SHA-256 `b20d93f0182efec384ce658d28f2a94c71c124df156692c76f43096ad933562f`)
before retiring those terminal incremental outputs. Failed copy/evidence remain.
Ordinary documented HAMMER2 bulkfree is reclaiming deleted space; tests pause
until adequate user-visible space is restored. Installed product and all vault
fixtures are preserved. Evidence: `cryptomator-package-20261129/`,
`cryptomator-natural-close-20261129/`, `retired-development-20261129/`.

## Five plain CryFS backings and mountpoint fix — 2026-11-29

The clean relinked CryFS engine `a4834f6d...` now has fresh shared-helper normal
lifecycle/persistence passes on **HAMMER2, UFS1, ext4, NTFS and exFAT**. Each
backing passed create/private publication, three write/append/verify cycles and
normal closes. UFS1/ext4/NTFS/exFAT additionally passed a payload verification
and normal close after plain backing-image unmount, vnode detach, reattach and
remount. HAMMER2 is the authorized plain16GiB scratch device. No custom allocator
or encrypted outer container was used. These are development-prefix results;
installed-package, interruption/recovery and reboot qualification stay open.

The first ext4 case retained a valid newly created vault: `/bin/mkdir -m0700`
created the plaintext mountpoint but then returnedEPERM. A matched control
reproduced that failure; ordinary mkdir with umask077 succeeded with UID1300 and
mode0700. Commit `fcc98c2e09327ee96bda34e49e2d7ae4ffc48c39` uses that ordinary
private creation method and retains the final ownership/mode check. No driver or
OS change was made. The existing ext4 vault was resumed successfully with a new
mountpoint, followed by backing detach/reattach and payload verification. Its
original failure remains failed in the evidence.

Native workspace check, non-GUI tests (99 passed, zero failed, four ignored) and
CLI/helper build passed. All907 frozen source files match commitfcc98c2; source
archive SHA-256 `5f8d1e4fe9343c19b499344350ea6abafe468443bb6934b3f0517879f49c815d`.
Candidate prefix: `/usr/local/libexec/lurker-directory-core-5f8d1e4f`. A focused
Go regression passed new private target creation, existing payload verification
and normal close using this prefix.

Go and CryFS each passed three ordinary helper/payload cycles on the HAMMER2
scratch device. Go's first mount was refused by the existing concurrent-operation
lock while the CryFS campaign was active; its successful create was reused, and
all three cycles passed when resumed serially. This was a harness scheduling
collision, not an engine or device failure. Device reboot persistence stays open.

Evidence: `directory-plain-device-20261129/five-plain-backings-checkpoint.json`
and `private-mountpoint-20261129/` under the existing off-host DragonFly evidence
root. The four plain images retain their vaults/receipts for reuse by Cryptomator;
all their outer mounts and vnode attachments are closed. The plain HAMMER2 device
remains mounted at `/mnt/lurker-directory-tests` intentionally. The checkpoint
found zero FUSE mounts and zero remaining filesystem-driver workers. Global
installation still has the earlier identified Go package; this development
prefix is not a final installed release.

## Current checkpoint — CLI/helper scope, 2026-11-29

CLI or helper tests are sufficient; GUI acceptance remains excluded. Two-layer
encryption and OS full-storage repair remain excluded. The following replaces
older pending statements for the exact candidates named here; other work stays
open.

- CryFS relinked engine `a4834f6d292627a38484c971eaa92222aeddeb2505518ae2c839889580dbeaf5`
  passed shared helper create/private caller-owned publication, listing, root
  worker identity, three payload write/append/verify cycles and normal closes.
  The same development prefix passed **20 explicit + 20 Auto CLI checks**, zero
  failed/skipped. Prefix: `/usr/local/libexec/lurker-cryfs-component-a4834f6d`.
  Evidence: `cryfs-packaging-20261129/component-{helper,cli-explicit,cli-auto}-result.json`
  beneath the existing off-host DragonFly evidence root. This is runtime evidence
  for the new component, not global-package installation or five-filesystem completion.
- Cryptomator recovered provider/directory-sync sources and native layout/loop
  patches are committed in `4fb49ac`. Stock-descriptor pilot002 passed payload
  write/append/verify, namespace/directory sync, foreign-user denial, busy close,
  stale-source refusal and three natural zero-exit closes. A separate real
  CryptoFS directory-sync control passed held-handle force across rename and
  invalid/released/live-handle checks. CryptoFS/cryptolib/SIV JARs are unchanged.
  Main launcher, core admission, reproducible builder/runtime/notices and
  installed-product qualification are still open. Signal/recovery and missing
  backing/device/reboot checks are still open.
- Cryptomator pilot001 remains failed. A stock unmodified libfuse2 hello control
  reproduced its protocol/disconnect diagnostics after successful native unmount.
  Pilot002 follows upstream jFUSE close semantics: wait for loop termination,
  separately require native unmount and successful adapter/CryptoFS close. No OS
  or libfuse repair was made. Pilot001's unmounted worker was identity-checked,
  terminated and confirmed absent; retirement is not a normal-close pass.
- The authorized blank 16GiB scratch disk was checked against VM UUID, vdc
  serial/PCI slot7 and guest `/dev/vbd2`, with no mount, swap, mapper or open-file
  consumer. It is now a **plain HAMMER2** backing at `/mnt/lurker-directory-tests`,
  UID1300/mode0700, ready for directory-engine device/filesystem tests. Preparation
  alone is not device qualification. No encrypted outer container was created.
  Identity and preparation receipts: `directory-plain-device-20261129/`.
- Harness commit `c46a056` adds only a fixture-root option to the existing helper
  lifecycle controller. Native input/tamper unit check passed. The original frozen
  3ab source tree was restored after copying this harness delta into its isolated
  `plain-harness/`; Rust and component build inputs were not replaced.

## CryFS CLI/package registration and Cryptomator binding reuse — 2026-11-29

CryFS's trusted development CLI, using the previously qualified clean engine
`321b6ef3...`, passed **20 explicit + 20 Auto checks**, zero failed/skipped:
create/no-overwrite, unlock, application/payload I/O, duplicate/alias refusal,
busy close, wrong password and repeated reopen/append/hash persistence.
Guest receipts: `/tmp/lurker-conformance-pmjn1pw3/result.json` and
`/tmp/lurker-conformance-xgdyi3sg/result.json`. These are development-prefix
results, not installation of CryFS in the global package.

Commit `3ab25eb1edf76a6e8dd8b7b941367df9409541c7` registers DragonFly CryFS
with the existing private builder/stager. It requires the shared native adapter,
root execution and the upstream allocator; shared payloads must agree rather
than overwrite a different helper. The standard native module loader is a host
prerequisite for Go/CryFS. The conformance controller now authorizes CryFS create
while preserving Go's login-user create route. Native Python checks passed
**140/0** (builder22, staging60, conformance31, package8, Unix builder19).
The frozen input archive `9120f51a...` matches all897 tracked files at this commit.

The real shared builder reused the verified CryFS source/cache and relinked three
executables without recompiling source. The resulting engine is
`a4834f6d292627a38484c971eaa92222aeddeb2505518ae2c839889580dbeaf5`;
the shared native adapter remains `c636da96...`. Source, patch, native tool,
21 notices and staging provenance validation passed. The two upstream allocator
source files remain byte-identical to their reviewed originals. This relinked
engine is a **new uninstalled component candidate requiring runtime qualification**;
the earlier321b engine, its40 CLI passes and existing prefixes remain preserved.
Two initial builder invocations used invalid option names and stopped in argument
parsing; the corrected positional invocation and both failures are retained.
The first validation controller also used the validator's returned Path as a
manifest; its corrected continuation passed without changing the artifact.
Evidence: `cryfs-packaging-20261129/` under the existing guest/off-host host-finish
cache, including `units-result.json`, `engine-build-003-result.json`,
`component-staging-result.json` and `qualification-checkpoint.json`.

Cryptomator recovery has begun without changing its dependency versions. The
11 macOS wrapper classes from pinned jFUSE0.7.3 are byte-identical to the upstream
base of the preserved native-header port. Reusing those layout changes and
native generated bindings with the **current0.7.3 API** passed34 native assertions
and eight C-to-Java callbacks, with zero mounts. API/platform JAR hashes and all
inputs are recorded in the guest's
`cryptomator-stock-fd-20261129/binding-control-result.json`. No crypto library,
product launcher, active provider, native bridge, allocator or shutdown protocol
was changed by this control. Mounted provider/directory-fsync/lifecycle and
packaging integration remain open. Recover those parts through existing public
FUSE APIs; do not revive the old broker protocol.

Read-only device preflight found the authorized16GiB scratch blank/unpartitioned,
without consumers. Current libvirt targetvdc retains serial
`lurker-finish-dfly-dir-20261129`; its active overlay chain is the incident-recovery
chain, not the original attachment filename. Guest native PCI slot7 is vtblk2,
matching `/dev/vbd2`. No partition, formatter or mount operation was performed.
Use the current domain/overlay identity for future device tests. GUI and double-
encryption tests stay excluded; native LUKS1/VeraCrypt qualification stays closed.

## CryFS shared create/helper pass — 2026-11-29

The clean engine is now connected to the shared core/helper create, mount,
listing and close flow. Creation reuses the existing privileged publication code
extracted from the OpenBSD adapter into `folder/publication.rs`: initialize under
the protected runtime, then publish through held directory descriptors after
permanently assuming the invoking account. OpenBSD keeps that implementation;
its prior internal publisher flag remains accepted. No allocator, cipher, KDF,
key-management or OS implementation was replaced.

DragonFly private initialization binds its root-owned source explicitly, while
the held empty target uses the caller ownership expected by the existing native
adapter. Normal sources/targets still require private caller ownership. Root
CryFS launch, stable per-caller upstream integrity state, native identity checks
and ordinary close use the previously tested descriptor route. Explicit and Auto
CryFS requests require authorization. This is source/development integration;
installed packaging and full qualification remain open.

Native input archive SHA-256
`16f122f535e9ad66938575ea78bdb94de55c42eff7b68c78b67af69862d6eb55`
passed workspace check, non-GUI tests (99 passed, zero failed, four ignored) and
CLI/helper build. The existing product helper controller now accepts a selected
directory backend; its native manifest/tamper unit passed. With the exact clean
CryFS engine `321b6ef3...`, the trusted development prefix passed real helper
create, caller-owned private publication, listing, writable mount and root worker
identity, payload write/append/verify, persistence and three normal closes.
Creation also normally closed its private initialization mount. The source fix1,
180-second allowance2 and original upstream allocator remain unchanged.

Development prefix: `/usr/local/libexec/lurker-cryfs-core-16f122f5`.
Guest evidence:
`/home/adjutant/.cache/lurker/host-finish-20261128-dragonflybsd/`
`cryfs-core-create-20261129/build-result.json` and
`cryfs-core-create-20261129/mounted-cryfs/go-product-result.json`.
Matching source archive/manifest are retained off-host under
`/srv/build/lurker-host-finish-20261128/dragonflybsd/cryfs-core-create-20261129/`.
The mounted controller's legacy result filename/status do not make this an
installed-package or Go test: its backend field, exact CryFS entry, prefix and
harness digest identify this CryFS development run. Remaining checks include
CLI/Auto, permissions/failure/recovery, all five plain backing filesystems,
applicable device/reboot tests and packaging, followed by Cryptomator integration.

## Stock descriptor integration checkpoint — 2026-11-29

Commit `e09a83f4219ef642c31eb059c5bc2dac39bb0732` loads the stock FUSE module
before native directory startup when `/dev/fuse` is absent, matching the existing
native disk-filesystem adapter. Native workspace check, CLI/helper build and
non-GUI tests passed (99 passed, zero failed, four ignored). After an explicit
successful unload with zero FUSE mounts, the temporary candidate helper loaded
FUSE and passed three write/append/verify cycles and normal closes. This fix is
committed and tested, but is not yet in the `/usr/local` package. Evidence:
`/srv/build/lurker-host-finish-20261128/dragonflybsd/go-fuse-autoload-20261129/`
and `resumed-ordinary-20261129/go-autoload-helper-result.json` beside it.

CryFS's unchanged clean engine also passed the existing native descriptor pilot
with stock libfuse `FUSE_DEV_FD` and `FUSE_NO_MOUNT`, already used by the qualified
filesystem adapter. It passed three payload/namespace cycles, busy normal-close
refusal, stale mount-identity refusal and three natural zero-exit closes. Worker
UID/RUID/SVUID were root; payload I/O was UID1300. Signal retention was deliberately
not exercised by this pilot and remains unqualified. Its root-private empty probe
directory is separate from the real held target mounted by the existing native
helper. No new channel implementation, memory bootstrap, shutdown protocol,
cryptographic code or OS patch was used. Host `fusefs-libs-2.9.9_3` owns the loaded
library and passes the native package checksum audit. The descriptor variables
are present in upstream libfuse2's BSD implementation:
https://raw.githubusercontent.com/libfuse/libfuse/fuse-2.9.9/lib/mount_bsd.c

Preserve both initial failed attempts: `/dev/fd/N` was rejected by CryFS's mount
directory validation before startup; the next controller incorrectly reused the
Go-specific backing-capacity equality assertion against CryFS's virtual statfs.
Both attempts normally released their acquired resources. The successful pilot
reused the second attempt's usable vault and retained the original failed result.
It records capacity without claiming the Go equality contract. Receipt:
`resumed-ordinary-20261129/cryfs-stock-fd-result.json`; the two failed receipts
are retained beside it. No full-storage campaign was launched.

The shared DragonFly supervisor now contains the root CryFS descriptor launch,
using the existing held source/target, unique native source label and ordinary
close logic. Its private persistent upstream integrity state is scoped per caller
under `/var/db/lurker-cryfs/`. The engine and allocator are unchanged. This is
prepared integration: current public CryFS admission and initialization remain
closed until trusted creation/publication and core/helper qualification finish.
Reuse the existing privileged publication implementation for that next step.

Native check, CLI/helper build and non-GUI tests again passed 99/0 (four ignored)
for this integration, input archive SHA-256
`8520552ea8767ba6092f18efaf3863dd7e86a66fdadc5fe9e99634aa09a79eaa`.
The modified shared launch also passed the existing Go helper's three mounted
persistence cycles. Evidence: `cryfs-shared-transport-20261129/` in the same
`/srv/build/lurker-host-finish-20261128/dragonflybsd/` directory and corresponding
guest cache. These checks do not qualify CryFS core/helper operations yet.
No FUSE test mount, vnode attachment or mapped device remains. Temporary trusted
candidate prefixes, protected failed records and ciphertext fixtures are retained
for continuation; no historical failure was relabeled as a clean close.

## CLI/helper scope and clean CryFS controls — 2026-11-29

The user excludes GUI testing; CLI or helper validation is sufficient for this
work. Stop the desktop campaign. The temporary Xvfb and desktop processes were
terminated after confirming that no test mount remained. Desktop create produced
a vault; no GUI mounted-lifecycle pass is claimed. Two failed startup records
are retained. They occurred before worker startup because `/dev/fuse` was absent
after reboot. Loading the existing stock FUSE module succeeded; no OS patch was
made. The hidden DragonFly Directory selector is an observed UI omission, left
unchanged outside this reduced testing scope.

The restored installed helper then passed write/append/verify, native writable
mount and caller identity checks, discovery and three normal closes, reusing the
existing `product.py --helper-only /usr/local` controller. Its status retains a
legacy development label; its actual package manifest and `/usr/local` prefix
identify installed-product execution. Receipt:
`/srv/build/lurker-host-finish-20261128/dragonflybsd/resumed-ordinary-20261129/`
`go-helper-result.json`.

The current clean CryFS engine SHA-256 `321b6ef3d7a24dbe46b603e5a33cc560ae4c2d8563080cc0350ea75c20e68901`
passed three native root-engine cycles each on HAMMER2 and plain UFS1: payload
write, directory fsync, normal close, reopen/append and final reopen/hash check.
All six engine exits were zero; payload I/O ran as UID1300 with standard FUSE
uid/gid, allow_other and default_permissions options. The upstream allocator,
publication fix1 and startup allowance2 remain unchanged; no arena/bootstrap or
custom shutdown protocol was used. These are engine controls, not core/helper
CryFS qualification. The UFS1 backing was a plain 384MiB image, normally unmounted
and detached afterward. The HAMMER2 backing is the existing host filesystem.

HAMMER2 receipt: `resumed-ordinary-20261129/cryfs-root-hammer2-result.json` under
the same off-host evidence directory. UFS1 guest receipt:
`/home/adjutant/.cache/lurker/host-finish-20261128-dragonflybsd/`
`cryfs-upstream-root-07fc399344c9/result.json`.
The first HAMMER2 controller attempt incorrectly expected filesystem type `fuse`
instead of the stock `fuse.cryfs`; it stopped before payload I/O. Its mount was
normally closed before the corrected attempt. Preserve that failed receipt.

## Active execution scope and package restoration — 2026-11-29

The user resumed implementation of the three directory engines. This section
supersedes older restrictions below: CryFS may execute as root through the
existing trusted core/helper route, while retaining its upstream allocator.
Ordinary mounting/lifecycle integration may be recovered from preserved work
after review. The custom allocator/bootstrap remains excluded. No cipher, KDF,
key-management or OS changes are authorized by this work.

The user excludes tests with two encryption layers. Use plain backing
filesystems for the remaining directory-engine filesystem/device/reboot tests.
Preserve earlier layered-test receipts as historical evidence; do not rerun those
campaigns or require them for completion. The OS full-disk stall remains outside
this goal. Completed native LUKS1/VeraCrypt qualification stays closed.

The corrected gocryptfs native package is now installed at `/usr/local`:
source `2e7b2a49551a5a028383ebbbf2501365880508e8`, package SHA-256
`02c800d78f428a443d16639a87da5d24654f8d21b488c7897c2785f71c9449c6`.
All 913 payload hashes, administrator-controlled paths, `pkg check -s`, CLI help,
helper capabilities and the engine version probe passed. No FUSE mount was live
before replacement. The previous package is preserved off-host. The first
controller attempt stopped before installation because its root-only temporary
package directory was unreadable; attempt two used a root-controlled executable
prefix and passed. Both receipts remain preserved.

Evidence: `/srv/build/lurker-host-finish-20261128/dragonflybsd/`
`gocryptfs-scope-correction-20261129T064728Z/restore-install-result-002.json`;
the same receipt is retained on the guest beside the validated source snapshot.
Desktop directory operations, missing recovery/device/reboot checks, and current
CryFS/Cryptomator qualification remain open.

Date: 2026-11-29 (Asia/Saigon). Branch: `host-finish-20261128-dragonflybsd`.
This supplements `dragonflybsd.md`; it does not replace or reduce its requirements.
Historical details and exact receipts remain in `results/dragonflybsd.md`.

## Corrected reassessment and user scope decision — 2026-11-29 (historical)

This checkpoint predates the completed work recorded in the completion audit
at the beginning of this file. Its remaining-task column is historical.

The previous global blocked conclusion was too broad. The user explicitly
excludes the observed DragonFly FUSE full-disk OS stall and kernel repair from
Lurker's scope. Preserve the incident and its failed results, but remove that
OS-repair dependency from Lurker completion and remaining normal qualification.
Do not label a backend unavailable solely because this OS failure occurred.
This decision supersedes the kernel-repair/readmission gates below. It does not
turn the failed full-storage test into a pass or revive the rejected
no-clustering workaround.

| Item previously treated as blocked | Actual evidence and corrected status | Remaining Lurker work |
| --- | --- | --- |
| gocryptfs | Implemented and working in recorded normal workflows. Five development backing cases each passed24 checks; installed explicit/Auto CLI passed20+20, helper three cycles, recovery32 assertions. The full-disk failure is an OS incident, outside the current work. | Remove the incident-only guard from CLI/core/helper/desktop selection; validate that reversal, restore an identified normal candidate, then finish installed five-backing, actual desktop directory flow, applicable device/reboot and remaining Lurker recovery cases. No upstream kernel repair is required before these tasks. |
| CryFS caller startup | A demonstrated functional blocker for the required nonroot route: the clean full engine logs mlock EPERM before mounting. A separate4096-byte control fails as UID1300 despite unlimited limits and passes as root. This is an OS privilege constraint encountered by the current caller integration, not proof CryFS cannot run on DragonFly. | Establish a proven caller-safe locking/mount route while keeping upstream key protection and caller-owned I/O. Fixes1/2 stay; custom allocator/bootstrap3 stays excluded. Eligible UFS1 startup, normal close, persistence and installed qualification remain unpassed. This constraint belongs to CryFS, not the whole assignment. |
| Cryptomator | Unfinished native provider integration. Active launcher dispatch and builder omit DragonFly. Native JDK/SDK and34 unmounted binding checks/eight callbacks passed; no current full mounted provider/lifecycle pass exists. Lack of a finished port is not proof of permanent OS unavailability. | Review minimal upstream-documented platform binding/provider integration and existing native mounting/normal close APIs; then implement/qualify eligible missing pieces, real directory fsync/error handling and runtime packaging. The archived custom bridge/lifecycle remains excluded. The newly archived header-port evidence is a prototype, not an approved or forbidden technique by itself. |
| Installed package/CLI/helper delivery | Earlier native package, installation and CLI/helper lifecycle passed. The immediate current launch gate is the incident-only product guard added by Lurker, not a missing gocryptfs OS capability. | Reverse that guard and validate the selected installed candidate. Keep artifact identities explicit; do not equate a source reversal with an installed-package pass. |
| Desktop directory flow | The actual installed Slint/winit window/rendering passed. The directory create/mount/list/close/reopen workflow is untested. | Continue through the restored Go candidate and shared helper. A missing test is unfinished work, not evidence the OS cannot support it. |
| Five backing filesystems, devices and reboot | All five Go development backing cases passed under their recorded identities. Final installed five-backing, directory-device and directory-reboot acceptance remain incomplete. VM is healthy, scratch disk exists and no resource/access blocker was observed. | Continue normal qualification; use the verified disposable disk only after identity/consumer checks. Preserve preboot payload identities and verify all five hashes after normal reopen. |
| Worker/control-loss and other recovery | Earlier32 recovery assertions passed; remaining process/control-loss and relevant product-failure cases were not completed. The OS full-disk stall was incorrectly made a prerequisite for all of them. | Finish the remaining Lurker cases separately. Record any OS failure distinctly; use authorized ordinary recovery/reboot as needed. Do not manufacture successful close receipts for old failures. |
| Harness/runtime accounting | Complete:52 native harness checks, six recipe validations, and fourteen verified empty runtime directories removed. | Preserve receipts and account for resources from subsequent tests. No prepared uncommitted harness work remains. |

The source correction restores only the ordinary gocryptfs admission that existed
before `f7d5f9a`; it changes no engine, kernel, cipher profile, privileged mount
technique, source identity or close policy. Native check/test/build validation is
being collected in `validation/gocryptfs-scope-correction-20261129T064728Z/`.
The installed package remains separately identified until its restoration is
recorded. CryFS and Cryptomator admission is not silently enabled by this change.

## First-release boundary and latest follow-up — 2026-11-29 05:47 UTC

The user's no-invention/no-overengineering rule remains binding. CryFS fixes
1 and 2 remain active; allocator/bootstrap 3 and the older provider/bridge/close
framework remain excluded. No kernel patch or new privileged workaround was
written, installed or admitted in this follow-up.

The ordinary upstream jFUSE module-copy/native-header procedure was assessed
in an isolated temporary checkout of released **0.8.0**,
`c21528fe2f5629d0bb04e33e6e4c0f1e463106cb`. Its native build and final **34 checks /
eight actual C-to-Java callbacks** passed, with **zero mounts**. The control
tested native widths, unsigned modes, UTF-8, large offsets/counts and callback
error propagation, including fsyncdir. It did not run Cryptomator or synchronize
a mounted directory. Earlier failed compilations and a signed-mode callback
failure remain preserved as failures.

This is an unqualified platform-port experiment, not a proven provider. It was
stopped before inventing mount authorization or shutdown machinery and is now
dormant under `DIRECTIVES/INVENTIONS/20261129-dragonfly-jfuse-header-port/`.
Commit `4f7a592` preserves rationale, exact non-generated patch/test samples,
license and identities. The complete 269-source/two-JAR snapshot was verified
off-host. No active product source, dependency lock, builder, installed runtime
or normal test workflow was changed. Mount/busy/failed-close disposal, actual
Cryptomator directory fsync, persistence, packaging and frontends still lack
accepted qualification. The former SDK checkpoint's proposed next porting work
below is superseded by this dormant disposition.

The bounded upstream kernel follow-up also found no eligible repair:

- Current upstream `175de3bdf7d1405aa062a5e916fc65b954e8bcf0` has byte-identical
  `fuse_vnops.c`, `fuse_io.c`, `vfs_cluster.c` and `vfs_bio.c` to the verified
  `e17b9176` kernel source. Updating to that tree is not an established fix.
- The 6.4 release branch at `fa3b19cbc1d785319e3359e67e3f806e59af267e`
  unconditionally returns EOPNOTSUPP from `fuse_vop_write()`. Downgrading does
  not supply the required FUSE read/write route.
- Published issue3464 addresses ext2fs write-error handling. It is not a FUSE
  repair; transplanting/adapting its patches was not attempted.

These are source observations, not tests of another kernel or a claim that no
future upstream fix can exist. Evidence and pinned URLs:
`validation/upstream-release-review-20261129T0546Z/`. Go admission stays closed;
the failed capacity fixture still needs a fresh run after an established repair.

Fresh native inventory confirms the same healthy boot `1795925459.888660800`,
unchanged installed CLI/helper/desktop hashes and passing `pkg check -s lurker`.
There are no FUSE mounts/module, mapped devices, attached vnodes, engine/build
workers or runner lock; native helper listing is empty. One inventory command
used the wrong dmsetup path and failed; the preserved follow-up used the actual
`/sbin/dmsetup` and returned “No devices found.” No experimental JAR was installed.
Root has about3.3GiB free; `/tmp`598MiB and `/build`1.25GiB. The SDK and download
cache remain accounted as before. Evidence:
`validation/jfuse-standard-module-20261129T051248Z/`.

The remaining accepted work is unchanged in substance: a proven Go kernel repair,
a proven CryFS caller-locking/mount route and a qualified upstream-based
Cryptomator route, then affected installed five-backing, failure/recovery,
desktop directory workflow, device and reboot-persistence qualification.
The 52 harness checks, six recipe validations, actual installed window pass and
empty-runtime cleanup are complete. Completed native disk scope and earlier
identity-bound Go passes remain usable. No current directory engine is admitted;
dependent storage tests have not been launched or relabeled as passes.

## Native SDK qualification and runtime accounting — 2026-11-29

The documented upstream jFUSE header-binding procedure now has a working native
toolchain on this guest. DPorts `jextract-g20260826`, `llvm19-19.1.7_4`,
`llvm19-libcxx-19.1.7` and `gcc14-14.2.0_7` were installed through native `pkg`.
The before/after package sets show exactly those four additions and no removals
or replacements; all four package checksum checks passed. `jextract --version`
reports JDK25 and libclang19. No product dependency/source pin was changed and no
new Cryptomator provider or engine was installed/admitted.

Before installation, two terminal unused Cargo caches (`806d27...`, `bc3a55...`)
were archived off-host and all **11544 entries** verified for type, mode, UID/GID,
symlink target and complete file length/hash. A second native inventory confirmed
neither cache changed before removal. Only those archived cache trees were
removed; active `f7fbca...` and all encrypted fixtures were preserved. Both stock
HAMMER2 bulkfree passes returned0, restoring about4.8GiB root free space before
installation. The first maintenance driver treated the package dry-run's exit1
as a failure despite its normal proposed-four-package report. It made no package
change. The separately recorded continuation completed installation and checks.
Canonical evidence: `validation/jextract-maintenance-20261129T044645Z/`.
Large cache archives and their verified digests remain in the corresponding
private `/srv/build/lurker-host-finish-20261128/dragonflybsd/` directory.

Using only the installed native headers, published jextract options and ordinary
native C/Java compilation, generated bindings compile and agree on eight values:

| Native interface fact | C and generated Java result |
| --- | --- |
| `sizeof(struct stat)` | 128 |
| `sizeof(struct statvfs)` | 160 |
| `sizeof(struct fuse_operations)` | 360 |
| `sizeof(struct fuse_file_info)` | 40 |
| `stat.st_mode` byte offset | 16 |
| `stat.st_size` byte offset | 80 |
| `fuse_operations.fsyncdir` byte offset | 224 |
| Real `fuse_version()` downcall | 29 |

The first generation attempt omitted the filtered structs' `timespec` and `uuid`
dependencies and failed; adding those actual native dependency names to the
published include options passed. Both attempts and compiler logs are retained.
Jextract warns that C bitfield accessors are unsupported; no workaround was
invented. These eight checks establish only the measured layout facts and one
real library downcall, not callback safety, flag handling, mounting, directory
fsync or Cryptomator qualification. All generated sources/control code remain
private evidence; no archived provider/bridge or custom allocator was executed.
Evidence: `validation/jextract-native-abi-20261129T045726Z/`, including
`attempt002/java-result.json` and native tool/header/library identities.
Published procedure and native SDK recipe:
https://github.com/cryptomator/jfuse/blob/f98d48e62d537965bde19e686225aa2608747333/README.md#adding-a-new-platform
https://github.com/DragonFlyBSD/DPorts/tree/master/java/jextract

The fourteen verified empty historical folder-session directories were removed
with ordinary nonrecursive `rmdir`; none contained a journal/file. Original
failed VM saves, ciphertext, receipts and recovery archives remain untouched, and
this makes no normal-close claim for those failures. Post-follow-up native helper
listing returns an empty volume list, installed Lurker package integrity passes,
and no engine/FUSE test mount/mapping/runner lock remains. Root has about3.4GiB
free and `/tmp`598MiB; the downloaded SDK package cache is intentionally retained
under its root-owned temporary directory recorded in the install receipt.
Runtime/cleanup evidence: `validation/ordinary-followup-20261129T044016Z/`.

Next eligible Cryptomator work is review of the ordinary upstream provider module
against these native bindings, followed by actual callbacks/directory sync and
managed lifecycle only through existing public APIs and shared lifecycle code.
There is no authority to revive the archived provider framework. The full goal,
Go upstream kernel repair and all still-unqualified product/backing/device/reboot
flows remain open; a toolchain/ABI pass supplies no scope waiver.

## Follow-up implementation — 2026-11-29

The eight prepared harness paths are now native-tested and committed, superseding
their pending status in the 04:23 assessment below:

- `1b3e03ed5b3b86b7b1f8af378ba7ab19ca3df553` keeps conformance reports/logs
  outside the backing filesystem being exhausted, including the actual backing
  controller and the shared keyfile report-path consumer.
- `d537f5fdfa12aaa4357e6db41d5d6441618d3df5` uses an explicit runner option to
  retain live storage operations on timeout/cancel, records the owned operation
  and retains its host lock. Ordinary termination waits are bounded.
- Native Python checks passed **52/0**: runner 19, conformance 31, keyfile 2.
  The exact input hashes match both commits. No real encrypted mount or capacity
  workload was launched by these units. Evidence:
  `validation/harness-review-20261129T043807Z/`.
- `77f679be5f3ce962006748061d0b123af50d65cd` enables that existing option in
  all four tracked DragonFly mounted pilot/product stages. Six actual runner
  recipes passed native specification validation. An initial validation invocation
  also selected the ABI metadata file `recipe.json`, which is not a runner spec;
  that invocation failure is preserved separately. No mounted recipe was run.

The **actual installed desktop window** now passes the existing X11/winit probe
as UID1300, with unchanged installed desktop SHA-256 `a9360bb4...`, product source
`f7d5f9a00426212d0cb6c8cde5f9e59641316a55`. It rendered a 1280×860 frame with
1092 sampled colors using Slint's software renderer, no loader overrides and a
private authenticated X server with TCP disabled. The frame was visually
inspected. Both owned children were reaped and its X authority/socket/lock were
removed. This closes the window/rendering subgate; the installed directory
storage workflow remains incomplete because no directory engine is admitted.

A fresh equivalent native **mlock control** tested only a 4096-byte aligned dummy
mapping, independently of CryFS. The caller's real/effective/saved UID1300 and
already unlimited soft/hard memory-lock limits still produced `EPERM`; root's
same-sized call and unlock passed. This confirms the privilege constraint rather
than a tunable-limit shortage. Pinned `vm_mmap.c` and `kern_caps.c` support this
observation, and the published `mlock(2)` manual documents the super-user rule:
https://github.com/DragonFlyBSD/DragonFlyBSD/blob/e17b9176356e3afb3427d71c21108a8a849cd4d5/lib/libc/sys/mlock.2
No allocator/bootstrap, unlocked-key fallback or routine root encryption/I/O was
introduced. Window and mlock evidence:
`validation/ordinary-followup-20261129T044016Z/`.

Independent Cryptomator prerequisite assessment found the existing DPorts
`jextract-g20260826` package and its published OpenJDK source pin
`2aaa694aa6d241f4704f5ac69c1f8d898e7cfcc8`. This is a route to the documented
jFUSE native-header binding step, not a ready Cryptomator provider or mounted
pass. Native package dry-run selects four new packages and no upgrades, requiring
roughly 3 GiB. The completed resource preparation and native installation are
recorded in the SDK section above; the active Rust cache and all mounted-test
images remain untouched.
https://github.com/DragonFlyBSD/DPorts/tree/master/java/jextract

Go admission remains disabled. The reviewed recent upstream FUSE write-path
history still lists the already-present lost-wakeup fix as its latest relevant
commit; it supplies no newly established repair for the demonstrated write-error
failure. No kernel patch, archived bridge or new lifecycle framework was added.

## Current reassessment — 2026-11-29 04:23 UTC

This assessment supersedes the present-tense status in the chronological
sections below. It follows a fresh reading of both plans, branch/code review,
read-only VM inspection and saved-evidence verification. The user resumed the
original work and authorized recovery/reboot followed by continued testing.
This reassessment did not launch another mounted test or change product code.

### Source, VM and evidence checked

- Worktree `lurker-host-finish-20261128-dragonflybsd`, branch
  `host-finish-20261128-dragonflybsd`, reviewed HEAD
  `362483d28d27d6be2d46d406581afb70ee8497f0`. Eight prepared harness/support/test
  paths remain modified, unvalidated and uncommitted; the index was empty.
  Canonical `main` and its unrelated WIP were left untouched.
- VM is responsive on kernel `e17b9176`, boot `1795925459.888660800`; libvirt
  reports no block errors. No engine/compiler/controller, FUSE test mount,
  device-mapper mapping or active runner lock was observed. Reported vn0–vn3
  are unused. Fourteen empty historical folder-session directories remain;
  there are no journal files inside them. Saved failed VMs and private archives
  retain the original failure evidence. Empty directories/reboot are not normal
  close receipts for those failed sessions.
- Installed package is `lurker-0.1.1`, source
  `f7d5f9a00426212d0cb6c8cde5f9e59641316a55`; all 913 manifest payload hashes
  and native `pkg check -s lurker` verified. Its model and core prohibit new
  DragonFly gocryptfs sessions, retaining owned legacy close. The installed
  engine is unchanged; a bundled engine is not an admitted backend.
- All 274 files in the checked five-backing, installed CLI/helper and clean
  CryFS evidence collections match their collection manifests. All five closed
  Go backing images still exist and match their recorded image hashes exactly.
  These observations preserve evidence for those recorded builds; they do not
  qualify a changed candidate or prove a current mounted payload readback.
- Root has about 2.5 GiB free, `/build` 1.25 GiB and `/tmp` 974 MiB. The 16 GiB
  scratch disk now appears as `vbd2`, with no partition table/data partitions;
  libvirt retains serial `lurker-finish-dfly-dir-20261129`. Device qualification
  has not started; recheck full disk identity/consumers before destructive use.

### Done, partial and not started

| Area | Status and verified progress | Work still required |
| --- | --- | --- |
| Existing native LUKS1/VeraCrypt assignment | Done under `8ca1a4e`: all five inner filesystems, assigned containers/devices, permissions, frontends and representative reboot | Preserve this closed scope; directory work does not reopen its cipher/filesystem matrix |
| Ordinary Go port/build | Compilation, native ABI/protocol controls, shared builder, provenance/notices and representative mounted pilots done | Port compilation is not the remaining blocker; product acceptance below is incomplete |
| Go native mounting/core/helper/close | Partial overall; held-directory/process/FSID/source checks, startup, normal/busy/signal close, source/target replacement controls and shared CLI/helper integration passed | Capacity/write-error handling fails in the native kernel path. A proven eligible upstream repair and fresh affected qualification are required before new-session admission. The rejected no-clustering workaround loses acknowledged bytes. Old failed closes remain failed, although no corresponding workers/mounts are live now |
| CryFS retained fixes and exclusion | Done: exclusive new-block creation, synced atomic replacement and separate 180-second startup policy retained; native blockstore checks and clean full-engine build passed with unchanged upstream allocator | No reinstatement or improvement of the archived allocator/bootstrap is planned |
| CryFS caller/product route | Partial; exact clean engine built with runtime notices, but actual UID1300 initialization logs `mlock` EPERM and never mounts | Find a proven eligible caller-memory-locking/mount route; then current caller confinement, startup including UFS1, normal/busy/signal close, persistence, shared integration and installed qualification. Upstream exit 0 after the logged initialization error is not success. Historical nine-close pilots depended on the excluded allocator |
| Cryptomator | Partial research/prototype work; JDK/native ABI and directory-sync/mounted experiments exist, but the custom provider/bridge is archived; active builder and model exclude DragonFly | Eligible native JVM/FUSE provider, real directory fsync/error propagation, nonforced lifecycle/disposal, mounted privacy/namespace/persistence tests, shared admission and private runtime/dependency/notices delivery. Inspected jFUSE/jnr-fuse sources did not establish a ready DragonFly provider |
| ext4, UFS1, HAMMER2, NTFS and exFAT directory backing | Partial overall. Go development product `3c364226af10d42720987b580b09bd39b30408b8` passed 24 checks on each: 120 total, including normal inner/outer close/reopen and final payload hashes. Images and receipts verify | Installed final-candidate five-backing qualification, applicable devices and directory reboot persistence. Current Go admission is closed. Eligible CryFS/Cryptomator cells remain unqualified; archived prototype passes cannot qualify replacement routes |
| Product delivery | Go shared core/helper, private builder/staging, notices and native package work done for recorded candidates; `2e7b2a4` installed CLI explicit/Auto passed 20+20 checks, helper three cycles and recovery 32 assertions | Final admitted candidate qualification and other engines' integration/runtime packaging. Current containment package passed native workspace check/test/build (143 passed, five ignored), six refusal controls, two legacy-close controls and install/reboot integrity checks |
| Actual installed desktop | Partial: Slint/software-renderer callback test passed against the development helper; desktop binary builds/packages | Installed `lurker-desktop` real winit window and directory create/mount/list/close/reopen flow have not passed. Callback coverage does not replace this test |
| Directory backing on disposable devices | Preparation only; scratch attachment and current blank-device observation exist | Actual applicable filesystem/engine device cases not started |
| Directory-engine reboot persistence | Not started as an accepted test | Preserve preboot payload/identities, orderly reboot, normal reopen and all five hashes on an admitted candidate. Incident marker/package persistence passes do not satisfy encrypted-directory persistence |
| Failure/recovery | Partial: credentials, duplicate/alias/no-clobber, busy/signal, changed source/target and failed-startup controls passed in recorded scopes; full-storage failure reproduced and documented | Remaining assigned worker/control-loss, relevant EIO/ENOSPC, SQLite-full/resumed-write, normal recovery/close and affected persistence; no capacity pass exists |
| Harness and final inventory | Partial: report-root and timeout/cancel retention fixes prepared in eight WIP paths; historical failures preserved; current live resources reconciled | Native review/checks and coherent commits for harness changes; explicit disposition of empty runtime directories/retained fixtures, final per-tag result ledger and inventory after remaining tests |

### Resume versus redo after the incident

1. **Carry forward completed work:** the five normal Go backing cases, earlier
   CLI/helper/recovery passes and clean build/publication checks remain usable
   under their exact source/artifact identities. The later stall does not erase
   them. Reuse closed images for focused continuation after admission is safe;
   do not repeat the entire completed native disk campaign.
2. **Redo the interrupted full-storage case from a fresh fixture:** run
   `20261128T230037Z-7fbb9856` passed only create/mount/baseline/capacity checks
   before stalling. No successful exhaustion, SQLite-full, resumed-write,
   normal-close or reopened-data result exists. The live process/boot state was
   not preserved as a successful checkpoint in the current boot. Preserve the
   original saved VM for diagnosis, fix/validate the harness, obtain a proven
   eligible kernel repair, then rerun the complete affected storage case. A
   reboot alone cannot qualify the same unsafe implementation.
3. **Repeat only affected acceptance after implementation changes:** prior
   ordinary passes guide regression selection, but they cannot certify new
   provider/kernel/product inputs automatically. Installed five-backing, device,
   reboot and real-window cases still need their own results. CryFS allocator
   and Cryptomator bridge prototype passes require eligible replacement routes
   and fresh mounted qualification; those prototypes remain excluded.

Fresh private evidence, relative to the canonical host evidence root:
`validation/status-reassessment-20261129T042312Z/`. It contains read-only VM and
package/hash observations, collection verification, empty-runtime-directory
inventory, guest disk geometry and libvirt disk/configuration observations.
The incident's full causal/preservation/containment evidence remains in
`../../INCIDENTS/20261129-dragonflybsd-full-storage/README.md`.

## Chronological checkpoints (historical; latest assessment above controls)

## 1. Decisions and present source

The user explicitly retained CryFS items 1 and 2 and excluded item 3 from this session:

1. Keep exclusive creation of new ciphertext blocks and synced atomic replacement
   of existing blocks. The common fsync/flush foundation remains.
2. Keep the measured bounded 180-second DragonFly CryFS startup allowance. Do not
   extend close timeouts merely because password authentication takes longer.
3. Keep the custom prelocked-key allocator, root bootstrap and its implementation
   documented under `DIRECTIVES/INVENTIONS/20261128-dragonfly-directory/`. They are
   excluded from this session and from active product/build workflows. Do not plan
   their reinstatement, improve them or invent a replacement allocator here.
4. Preserve the historical tests. Their success cannot qualify an implementation
   that depended on the excluded allocator as a current release route.

Retained-fix source: `9fdaf7e56f88347ab407f9c7460edc566e89c988`.
The new DragonFly block-publication patch is selected by the shared builder;
`folder.rs` retains 180 seconds for DragonFly CryFS startup only. The existing
common close budget and other platforms/backends remain unchanged. Neither change
admits CryFS on DragonFly. The key allocator remains the upstream implementation.
No archived broker, custom readiness/close protocol, native provider bridge or
six-module core experiment was restored with these fixes.

The goal is active. Current installed release candidate is
`2e7b2a49551a5a028383ebbbf2501365880508e8`. Native build/package,
install/remove/reinstall, explicit/Auto CLI, helper and 32 recovery assertions
passed (section 20). The earlier five-backing development results retain their
original `3c364226af10d42720987b580b09bd39b30408b8` identity. Current-candidate
five-backing/device/reboot/failure qualification and the actual installed desktop
flow remain incomplete. The current bounded UFS1 exhaustion case stalled in
native I/O after its corrected capacity check passed; its live actors and
journals remain retained (section 21). Ordinary guest recovery and safer test
report/timeout handling precede further native validation.

Earlier reports overgeneralized the CryFS constraint into a whole-goal blocker.
That was incorrect. gocryptfs and Cryptomator have independent engineering and
validation work. A CryFS-only failure must not stop them, shared delivery for an
eligible engine, or qualification of that engine on the five backing filesystems.

Ordinary bindings to published native structures/syscalls, use of base mount
commands and documented upstream extension points are reviewed by their actual
effect. Newly written integration code is not automatically a substantial
invention. Conversely, a locally passing custom security/lifecycle mechanism is
not approved merely because it calls public syscalls. Review ordinary adapters
separately; do not restore the connected archive wholesale.

## 2. What is already complete and must stay closed

The installed native disk candidate `8ca1a4e26d5f3701c379bb256382a72b388e2078`
qualified LUKS1 and VeraCrypt on ext4, UFS1, HAMMER2, NTFS and exFAT, including
assigned container/device, caller, installed frontend and representative reboot
work. These are inner filesystems of native encrypted disks/containers. Do not
repeat that completed cipher/filesystem campaign to finish directory encryption.

The following useful bounded historical work also exists:

- Go native ABI/build tests and real mounted pilots; the target-identity fix was
  retested and old failed Go sessions were separately normally closed.
- Patched CryFS blockstore/full-engine pilots, measured startup timing and normal
  closes, but the complete engine used the excluded allocator.
- Cryptomator native ABI/provider controls, real directory fsync and mounted
  lifecycle/persistence pilots; the complete provider used the archived bridge.
- Experimental ext4/UFS1/HAMMER2/NTFS backing-container tests for all three engines,
  including outer close/reopen/reverification. These are staged prototype results.
- Failed Cryptomator sessions were separately recovered/closed. The worker-free
  exFAT outer container was normally closed. Original failures remain failures.
- Restored baseline workspace check and134 passing tests, zero failed/five ignored;
  19 passing builder tests. These are build/unit coverage, not installed directory
  qualification. Retained-fix validation is recorded separately below.

## 3. Remaining task ledger

“Partial” means implementation or relevant native evidence exists, while current
acceptance remains incomplete. “Not started” identifies a specific missing test
or deliverable, not an assertion that no related code or harness was ever written.
A historical build pass stays a historical build pass after archival; it cannot
be relabeled as an admitted current product.

| Work / assigned tags | Current assessment | Exactly what remains |
| --- | --- | --- |
| Go compile/ABI: DFLY-GOCRYPTFS-PORT, GOC-PORT | Partial overall; native controls, shared builder/core and development CLI/helper/callback workflows pass | Five backing container flows passed; device/reboot/release/failure qualification remains; preserve the unresolved historical write-failure/close behavior |
| Go product port: GOCRYPTFS-PORT, DF-GOCRYPTFS-PORT, NTFS-GOCRYPTFS-PORT | Partial; Go candidate enabled, development CLI explicit/Auto and helper/Slint callback flows pass | Current Go product passed all five backing containers; finish device, reboot, failure and full release-package/desktop entrypoint gates |
| Native mounting/lifecycle: DFLY-DIRECTORY-BROKER, DIR-BROKER-CLOSE | Partial; native wrapper and shared supervisor/journal support observed startup and checked normal close; current CLI busy and close gates pass | Finish broader namespace/failure/recovery cases and resolve or explicitly account for the earlier retained failed close; no archived authority service |
| CryFS caller route: CRYFS-BROKER, DFLY-CRYFS-CALLER, DF-CRYFS-CALLER, NTFS-CRYFS-BROKER | Partial; clean full engine with retained fixes built, notices completed, unchanged upstream allocator; actual UID1300 initialization still logs mlock EPERM | Full-engine build gate is complete (section 17). Establish whether an existing eligible caller route can satisfy upstream locking/mounting; mounted UFS1/normal-close qualification remains unachieved. No substitute allocator, disabled locking or routine root encryption/I/O. Preserve the precise unresolved constraint separately |
| Cryptomator provider: CRYPTOMATOR-PROVIDER, DFLY-CRYPTOMATOR-PROVIDER, DF-CRYPTOMATOR-PROVIDER, NTFS-CRYPTOMATOR-PROVIDER | Partial; JDK/native ABI/fsync/mounted prototype evidence exists, provider/bridge inactive | Reviewed ordinary native bindings and provider registration, real directory fsync, supported mounting/normal disposal, runtime closure, current integration/admission and installed validation |
| ext4: EXT4-DIRECTORY-QUALIFICATION | Partial overall; current Go product passed encrypted ext4 backing and outer reopen, 24 checks | Applicable device/reboot/failure and final installed delivery; eligible CryFS/Cryptomator remain unqualified |
| UFS1: DFLY-UFS1-DIRECTORY-QUALIFICATION | Partial overall; current Go product passed encrypted UFS1 backing and outer reopen, 24 checks | Applicable device/reboot/failure and final installed delivery; original retained CryFS startup remains unresolved |
| HAMMER2: DF-DIRECTORY-PRODUCT | Partial overall; current Go product passed encrypted HAMMER2 backing and outer reopen, 24 checks | Applicable device/reboot/failure and final installed delivery; eligible other engines remain unqualified |
| NTFS: NTFS-DIRECTORY-QUALIFICATION | Partial overall; current Go product passed native writable NTFS encrypted backing and outer reopen, 24 checks | Applicable device/reboot/failure and final installed delivery; eligible other engines remain unqualified |
| exFAT: DIR-EXFAT-QUALIFY | Partial overall; current Go product passed encrypted exFAT backing and outer reopen, 24 checks | Applicable device/reboot/failure and final installed delivery; eligible other engines remain unqualified |
| Shared core/helper and discovery | Partial; current Go shared create/mount/close/list and caller/helper capability route is enabled and development-qualified | Complete broader Go acceptance; eligible CryFS/Cryptomator integrations remain pending; desktop continues through helper |
| Builders/runtime/dependencies/notices | Partial; full Go/native-disk release, notices, native package and install/remove/reinstall audits passed | Final runtime/backing/device/reboot/failure qualification; eligible other engines and private Java runtime/closure where applicable |
| Full directory package and installed frontends | Partial; full native release and install/remove/reinstall audits passed; installed explicit/Auto CLI, helper and recovery controls passed | Actual installed Slint/winit window and storage flow; final backing/device/reboot/failure gates; other engines |
| Directory-backed disposable devices | Fresh uniquely identified scratch disk attached in libvirt; not enumerated in guest and left unformatted; no device test pass | Applicable qcow2 backing cases after corresponding container cases pass; reuse already-qualified outer crypto profiles and verify disk identity/consumers |
| Directory-engine reboot persistence | Not started | Saved owned-state/preboot proof, orderly VM reboot, normal reopen and five-hash verification on the actual candidate; no repair/force substituted for acceptance |
| Failure/recovery matrix | Partial; current CLI wrong-password, duplicate/alias/overwrite, busy and normal-close controls pass; wider current matrix incomplete | Source/target changes, startup/daemon/control loss, relevant backing I/O/full-storage failures and verified recovery; carry earlier controls only under exact artifact/scope identities |
| Retained resources | Old inventory collected; new Go failure additionally accounted in section 7; cleanup incomplete | Resolve or explicitly retain old experimental workers/aliases/mappings and Go 24078/native-unmount 24088 with exact owner/evidence. No blind force/kill or clean-host claim |

The first ten rows map every one of the original 20 task tags once. Additional
rows expose the delivery/test requirements shared by those tags; they do not add
new backends, filesystems, a fault campaign or capability-score changes.

## 4. Execution sequence and acceptance gates

### A. Preserve the bounded fixes and exclude the allocator

Before a resumed host mutation, reconcile the actual host claim/runner lock,
boot, live retained processes/mounts and package/driver identities. Measure RAM,
swap and free space on /, /tmp and native/Cargo caches. Start with one compiler
worker, preserve the existing resource floors and qualified kernel/module cohort,
and perform only genuinely pending authorized prerequisite maintenance. Record
full source, patch, toolchain and artifact identities for each new candidate.

Review/select only common durability + existing native platform guard + exclusive
block creation. Apply from pinned CryFS 1.0.3 sources. Verify actual blockstore bytes,
not just a patch filename. Test collision/no-clobber, complete replacement, a held
reader retaining the prior inode, short-write/EIO preservation of the old block,
removal of a failed new block and normal remove/readback. Build with the unchanged
upstream allocator. Keep the180-second startup allowance separate from close.

Check every selected source, module dispatch, link input, builder and package path
for dependency on item 3. Preserve its source/design/evidence samples only. Existing
failed workers on the test host are a separate cleanup obligation; removing source
activation does not prove those already-running processes were safely closed.

Done for this gate means retained code is committed, native checks pass and item 3
has no product/build dependency. A full eligible CryFS mounted pass is a later,
separate gate. Do not label the allocator problem solved by retaining fixes 1 and 2.

### B. Finish gocryptfs independently

1. Review the pinned Go-FUSE/gocryptfs ABI/syscall changes against the measured
   stock native headers. Retain ordinary stat/time/dirent/errno/write-packet
   marshalling only where needed. Avoid foreign layout casts and invented syscall
   numbers. Unsupported optional operations must return real errors.
2. Use existing upstream algorithms/interfaces where possible. Separate the
   native bindings from old fixed FD/env acknowledgments, prepare/cancel/commit
   protocol and custom authority/disposal framework. Do not silently import those
   pieces while copying a compatibility patch.
3. Build the current candidate natively as the login user, with the pinned Go
   toolchain and existing module cache. Run bounded pure ABI/parser/syscall tests;
   do not run an upstream test suite that implicitly mounts unrelated fixtures.
4. Integrate the smallest native mount/unmount adapter through existing product
   helper/supervisor/session mechanisms. Base mount_fusefs accepts a FUSE FD, but
   root authorization is still required. Keep ciphertext I/O unprivileged and
   privileged executables administrator controlled. Qualify the actual startup
   interface rather than inventing a replacement mount service.
5. Run a representative HAMMER2 create/write/sync/normal close/reopen/append pilot.
   Include held source/target identity, native INIT/FSID, process birth, caller/
   foreign access, busy refusal and signal behavior. Confirm natural child wait0.
   A missing process or mount row is insufficient proof of successful close.

The old target-identity recovery is already demonstrated for its exact archived
artifact. Rerun only what new adapter/lifecycle inputs invalidate; do not reclaim
an old failed receipt as a new success. Finish current shared integration and
installed acceptance even if CryFS remains unresolved.

### C. Finish Cryptomator independently

1. Reuse the verified native JDK 25 and pinned CryptoFS/cryptolib/jFUSE inputs. Do
   not repeat a Java package installation as if it supplied a native provider.
2. Follow documented upstream platform-binding extension steps against actual
   DragonFly C headers. Review mode_t, stat/statfs, callback widths and errno.
   Generated native bindings and existing libFUSE public APIs are distinct from
   the archived custom lifecycle/authority bridge; assess them separately.
3. Retain real directory synchronization through the public CryptoFS ciphertext
   mapping and native directory-channel force. Prove correct mapping, handles held
   across rename, invalid/released-handle refusal and propagation of real errors.
   Never return success merely because an unsupported callback was omitted.
4. Supply eligible native mounting and normal disposal using the shared native
   adapter where appropriate. Do not call the BSD library's default forced
   unmount path as normal close. Dispose CryptoFS only after successful close;
   retain usable state on busy/uncertain failure. Avoid resurrecting an entire
   custom provider/close framework just to reuse a passing prototype.
5. Requalify actual mounted startup, privacy without rewriting stored metadata,
   directory sync, namespace mutations, busy/signal behavior, normal close,
   reopen/append/five payload hashes and actual JVM exit result.

Done means a native provider on the current candidate, ordinary lifecycle proof
and runtime/dependency closure. An unsupported upstream factory is a specific
provider task, not a reason to suspend Go or already-eligible engine delivery.

### D. Integrate and package each engine as it becomes eligible

Do not wait for all three engines before integrating an eligible one. Keep one
shared core, one internal helper route and existing session supervision. Reuse
common policy and native disk facilities. Add only justified DragonFly dispatch
and capability gates; coordinate overlapping common hunks with their behavior
owner. Do not fork the whole lifecycle or add another authority service.

For each passing engine: complete create/mount/unmount/list, source locking and
caller ownership, explicit helper capabilities and truthful platform admission.
Produce pinned private engine/runtime builds and source/patch/build manifests.
Keep FUSE, filesystem drivers and OS mount/format tools external. Verify notices,
private runtime dependencies and root-controlled install paths. Never elevate a
user-writable engine path. Desktop invokes the internal helper, not the CLI.

Run affected builder tests and cargo check/test --workspace remotely, including
desktop tests. Freeze one candidate per compatible batch and reuse its exact
outputs. Build/unit success does not substitute for installed native workflows.

### E. Qualify the five actual backing filesystems

For each admitted engine, run ext4, UFS1, HAMMER2, NTFS and exFAT container/backing
cases using the actual product route. Record directory backing separately from
the inner filesystem of the outer encrypted disk. Existing native disk passes
supply the outer capability; do not redo their entire cipher matrix.

Every cell needs authenticated real RW mount/identity; caller/foreign checks;
file/directory and cross-parent rename, unlink/rmdir; file/directory sync; pinned
payload hashes; normal close; reopen/verify; append/new file; second close/reopen
and all five final hashes. Check owned worker exit and outer close/reopen where
applicable. Keep original failures and source/artifact identities.

For exFAT, first fix the harness: a security alias/symlink fixture must live on a
host filesystem that supports that fixture, while the vault stays on actual exFAT.
This must not bypass a mandatory vault operation. If an operation required by the
engine itself needs an unsupported backing feature, record that actual limit;
do not manufacture a pass by moving the vault elsewhere or returning success.

Historical four-filesystem prototype results guide focused regression selection;
they do not qualify a new eligible installed engine. Do not run an unavailable
CryFS cell merely to keep pace with other engines, or block the other cells on it.

### F. Finish devices, persistence, frontends and failures

After corresponding container cells pass, run applicable disposable qcow2 backing
cases. Verify VM domain, serial, geometry, consumers and ownership; do not assume
a device name is safe. Reuse approved outer encryption profiles. This remains
inside the assigned five-filesystem/device scope.

Freeze/package trusted artifacts, then exercise installed CLI create/open/close/
list and equivalent Slint create/mount/unmount/reopen/active-volume flows via the
helper. Validate the actual platform window where required, dependency closure,
notices and isolated install/remove behavior. Do not replace GUI/helper tests
with CLI calls or a compiler check. Test only current installed capabilities;
never advertise an unqualified engine merely to make a frontend test reachable.

Run the scoped failure cases on that same candidate: wrong password; nonempty or
replaced target; duplicate/alias source; no-clobber overwrite; invalid/foreign
session; startup timeout/worker failure; busy close and retry; cooperative signal;
process/control loss; changed mount/process identities; relevant EIO/ENOSPC and
retained-session recovery. A final positive close needs the owned process result
and native mount/source proof. Missing or uncertain evidence retains the session.

Complete ordinary VM reboot persistence with pre/post boot identity and saved owned
state, then normal reopen/final payload hashes. Resolve safe host/recovery ordering
first: reboot must not conceal the old failed CryFS sessions. No force/repair is a
normal persistence pass. Assigned ordinary crash/forced-dismount cases stay in
normal order; only actual deep-memory/kernel-injection/debugging belongs last.
Do not invent a new crash, kernel repair or filesystem campaign.

### G. Finish the inventory and report

At completion, reconcile jobs, hooks, processes, source/target mounts, vnode
attachments, mapper nodes, scratch disks and authorization changes. Explicitly
identify every intentionally retained failure with owner and next safe action.
Full cleanup and complete accounting are different claims. Preserve original
failed receipts, ciphertext, required recovery metadata and exact exit outcomes.

Publish atomic committed fixes and a requirement-to-evidence ledger for every
original tag. State actual installed CLI/helper/desktop/package, backing/device/
reboot/failure results. Keep unchanged finalized filesystem capability findings;
implementation progress must not silently change them. No main merge, external
push or public release is included.

## 5. Current retained resources and concrete dependencies

Latest complete inventory: canonical ignored evidence
`target/goal-validation/host-finish-20261128/dragonflybsd/preflight/resumed-resource-inventory-002.json`.
It records two old outer sessions (ext4/UFS1), vn4/vn5 and vn6/vn7, four linear/crypto
mappings, twelve null aliases and CryFS workers 9026/10057/11428 with their brokers.
One broker and two old ls probes remain in native filesystem waits; two other
brokers paused after authentication deadlines. Worker 5519 has durable exit86;
absence of the other terminal receipts is not proof of clean close.

The historical failed Go/Cryptomator sessions and worker-free exFAT outer were
already separately normally closed. Preserve those completed cleanup results.
The new Go pilot in section 7 is a different retained failure. Do not reopen old
completed recovery work or stat/list either known stuck unmount target.

| Dependency | What it holds up | What it does not hold up |
| --- | --- | --- |
| CryFS caller memory locking without item 3 | CryFS admission and its own mounted product cells | Go/Cryptomator native adaptation, their package/frontend/backing work |
| Reviewed native mounting/normal close adapter | Representative native engine admission and current product lifecycle | Pure ABI/source review, retained blockstore tests, runtime/dependency preparation |
| Each engine's representative native pilot | That engine's admission and broader backing matrix | Another eligible engine's independent delivery |
| Passing container/backing cell | Corresponding device case | Other already-eligible container cells |
| Exact eligible package | Installed CLI/helper/desktop acceptance | Source/native engine controls and package preparation |
| Safe saved host/failed-session state | Reboot scheduling and a clean-host claim | Independent non-reboot builds and isolated native tests |

No global “wait for CryFS” dependency exists. No pending release-scope question
is required to continue the independent retained tasks. Item3 is excluded, not
an actionable future step in this session.

## 6. Validation of retained fixes 1 and 2

Run `20261128T173748Z-4c80e183` is frozen at
`9fdaf7e56f88347ab407f9c7460edc566e89c988`.
The native runner is terminal **passed**. Actual patched blockstore controls
passed without the custom allocator; shared builder tests20 passed/0 failed;
cargo check --workspace --locked passed; cargo test --workspace --locked reported
135 passed/0 failed/5 existing ignored, including the startup/close-budget
regression and43 passing desktop tests. No archived broker/allocator or mounted
engine was executed. The runner lock was absent after completion.

The blockstore control uses verified pre-allocator native archives and dummy
bytes, not an encrypted engine or root bootstrap. It reconstructs the real unit
from pinned upstream source plus the retained patches and checks its exact hash
against the earlier passed blockstore unit. No mounted CryFS release support is
claimed by this control. The full engine without item 3 remains a separate task.


Collected evidence: canonical ignored
`target/goal-validation/host-finish-20261128/dragonflybsd/validation/retained-ordinary-cryfs-fixes/manifest.json`.
Manifest SHA-256: `a8cabaa433d8067a7f5d958f9545779102e734ee73bd83ab14f42eacd60da1cd`.
It indexes the exact runner/source manifests, raw stage logs and native blockstore
receipt. Effective blockstore unit SHA-256:
`67599a4204864d163a0863c83eb7fb537f2b4d50392fe7ad8aa81adfa2515368`.
The blockstore receipt SHA-256 is
`ed51386bceca840741fa5c0ba614ab430337b0b06b112f2c2ddd8b809b8dcef1`.

The retained-fix run's bounded host observation confirmed the original boot, both old backing mount
rows, twelve null aliases and caller workers 9026/10057/11428. No new mounted engine
or clean-host result was claimed by that run. The later resumed implementation
and new retained Go failure are recorded below.

## 7. Resumed implementation: current evidence and next work

This section supersedes earlier pre-resumption descriptions of an entirely
archived Go port. It does not reclassify historical experimental passes as release
qualification. Current `model.rs::supports_platform` and `folder.rs::supported`
still exclude all three directory engines on DragonFly.

### Current ordinary Go implementation

Commits `d2a558f`, `6f1ecda`, `580dfed`, `bbc50d3` and `4ff780d` add independently
reviewed userspace adapters under `native/folder/gocryptfs/dragonfly/`:

- Native stat/time/dirent/syscall and FUSE packet bindings, direct adoption of a
  verified inherited `/dev/fuse` descriptor, and held relative ciphertext CWD.
- A short-lived C wrapper for public native process birth/UID observations,
  cached mount identities, authorized descriptor-based mount and normal unmount.
  It is not an installed service or a replacement close-authority protocol.
- A test-only root-controlled launcher that runs the encryption worker and payload
  as UID 1300, with root confined to native mount/control operations.
- A bounded pilot using existing payload and namespace harnesses. Tests written
  into a pilot are not tests passed: the latest run stops before namespace,
  unrelated-user, busy/signal, reopen/append and successful normal-close controls.

| Native run | Actual result | Limit |
| --- | --- | --- |
| `20261128T175557Z-5e9d6a86` | Native build and seven ABI/parser/syscall tests passed | No live mount or installed product |
| `20261128T180147Z-ac6c5664` | Seven tests plus native caller/zombie/reaped-child/privilege-refusal controls passed | No live mount or installed product |
| `20261128T181438Z-3bdf7649` | Build/seven tests passed; mount rejected diagnostic source label with ENOENT | No plaintext mount published; startup worker 23894 was later cooperatively terminated and observed absent, preserving the failed receipt |
| `20261128T181911Z-12ded376` | Build/seven tests passed; corrected `/dev/fuse` native mount returned 0; worker real/effective/saved UID 1300; native RW FSID published | First write-phase readback differed for bitcoin.pdf; recovery normal unmount exceeded 60 seconds; no successful close or persistence result |

Latest artifact hashes: gocryptfs
`0f49cb7089284a5c5eb005cb901ddd60c4a6c29657a8fee65ad0e2e071dc295f`;
native wrapper
`55ce72431fbe12ad83d395cd6248b7cd66879edca21c3b579f41edf0de4d54d2`.
Original failures, raw engine/command logs, native results, runner/source manifests
and verified log hashes are collected under canonical ignored
`validation/native-go-adapter-20261129/<run>/` in this host's evidence directory.
The custom recipe's generic runner reports zero Rust tests; the seven Go results
come from the native JSON test events, not from that generic counter.

### Immediate work, before another mounted Go run

1. Preserve and reconcile the newest failure using cached mount/process queries
   and exact root receipts. Worker 24078 has birth 1795889967.117352, UID 1300;
   unmount helper 24088 has birth 1795889969.839306, UID 0. Both remain present in the
   native public process snapshot. Root state is
   `/var/run/lurker-go-pilot-59b747b5bf897ea2`; source is the vault under
   `~/.cache/lurker/host-finish-20261128-dragonflybsd/native-go-pilot-e013564c61e5668d`;
   target is `/tmp/lng-pilot-3e5ef583e3ba632c/mount`. Cached FSID
   `3dffab6c0c000000` is now absent. That absence is not a recorded successful
   unmount or child wait. Do not create new blocked path probes or force cleanup.
2. Correct the ordinary preallocation policy before rerunning the write pilot.
   Current `EnospcPrealloc` returns EOPNOTSUPP; upstream `createHeader` treats it
   as fatal, matching repeated engine-log errors. Review the existing upstream
   no-preallocation option and platform fallback rather than inventing a storage
   reservation technique. Preserve real ENOSPC/EIO failures and document the
   upstream durability limitation when preallocation is unavailable.
3. Separately explain why attempted writes/sync reached a readback mismatch
   instead of reporting the header-creation error. Verify native FUSE write/error
   propagation with a focused ordinary control. The log/source match identifies
   a real preallocation issue, not yet the complete cause of the mismatch.
4. Diagnose normal unmount using ordinary logs and the pinned native source.
   Determine whether outstanding failed I/O, descriptor ownership, worker behavior
   or established host behavior explains it. No kernel cause has been proved.
   Do not enlarge the close timeout, terminate crypto to manufacture a pass or
   restore the archived lifecycle framework.
5. Reclaim only terminal source trees after verified archive/restore inventory.
   Preserve logs, caches, ciphertext, root state and failure receipts. Latest free
   space is about 314460 KiB on `/tmp`, 6086336 KiB on `/`, 1495616 KiB on ordinary
   work storage. Keep the existing 256 MiB run/1 GiB cache floors and one compiler
   worker. These are scheduling constraints, not permission to lower the guards.

Read-only failure snapshot:
`validation/native-go-adapter-20261129/20261128T181911Z-12ded376/read-only-status-20261129.json`;
SHA-256 `f993ac39ee5707b5a3e99fb7b8e42639a90c5fed540e52d39a9e5ef92242dcda`.
No force, signal, reboot, kernel modification or target path probe was performed
for this assessment. Existing old CryFS resource associations remain as section 5.

### Subsequent batches and completion criteria

| Order | Work batch | Required completion evidence |
| --- | --- | --- |
| 1 | Repair/retest current Go writes and normal close | Representative HAMMER2 payload/namespace, caller/foreign access, source/target identity changes, busy refusal/retry, cooperative signal, three mounts with normal unmount and actual successful worker waits; separately reconcile the retained failure |
| 2 | Integrate eligible Go into existing shared lifecycle | Current builder patch selection; create/mount/list/close in core and helper; source locking, native FSID/process identity, root-controlled executable checks, capability gates and durable failed-close retention; no archived authority service |
| Independent | Finish ordinary Cryptomator provider adaptation | Actual-header ABI bindings/provider registration, unchanged crypto jars, real directory fsync including renamed/released/error handles, public FUSE transport, natural loop completion and nonforced disposal; repeat current mounted privacy/namespace/payload/busy/signal/persistence pilot |
| Independent | Finish the bounded CryFS work | Clean pinned full-engine build with only retained ordinary patches; verify no allocator/bootstrap dependency. Reconcile the upstream caller-mlock constraint with established facilities only. A full eligible mounted lifecycle remains pending; no invented allocator, unlocked keys or root data-I/O substitute |
| 3, per eligible engine | Shared product/build/runtime delivery | Core/helper admission only for demonstrated behavior; reproducible pinned private engine and any Java runtime; external FUSE requirements, dependency closure, notices; remote affected builder and workspace check/tests |
| 4, per eligible engine | Five backing-container cases | ext4/UFS1/HAMMER2/NTFS/exFAT actual-product caller/privacy/namespace/file+directory-sync, normal close/reopen/append and all five hashes; verify outer close/reopen where applicable |
| 5, after each container case | Applicable disposable-device backing cases | Verified VM disk identity/geometry/consumers, actual engine on corresponding backing filesystem, same normal persistence and ownership checks; reuse qualified outer crypto profiles |
| 6 | Exact package and installed CLI/helper/Slint | Trusted install paths and component hashes, dependency/notices checks, installed create/mount/list/unmount/reopen flows, real desktop callbacks and platform window, isolated install/remove |
| 7 | Current candidate failure/recovery coverage | Credential/duplicate/alias/no-clobber/changed identity/startup/busy/signal/control-loss cases; relevant EIO/ENOSPC; retained state on uncertain close and verified normal recovery. Reuse earlier passes only for unchanged inputs |
| 8 | Ordinary reboot persistence and final accounting | Safe preboot failed-session record and owned fixtures, changed boot identity, normal reopen/five hashes; final process/mount/mapper/vnode/device/hooks/authorization inventory and per-tag committed evidence |

Packaging preparation and focused failure controls can run alongside source
integration; their final acceptance uses the exact frozen candidate. Engine-specific
work does not wait for another engine's prerequisite. Go's present write/close
failure blocks Go admission, not Cryptomator source/runtime work or CryFS's bounded
clean build. Shared final completion still requires every original tag to be
fulfilled or explicitly resolved under the agreed scope; no waiver is assumed.

For ext4/UFS1/HAMMER2/NTFS, only historical prototype directory-backing passes
exist. Current eligible product cells are unqualified. exFAT has no completed
mounted directory pilot: move only the harness alias/symlink control onto a host
filesystem that supports it, keeping the vault on exFAT, then test real engine
requirements. Device, reboot and eligible installed-directory-package acceptance
have not started. None of these pending directory jobs reopens the completed
five-filesystem native encrypted disk/container/device campaign.

## 8. Corrected ordinary Go pilot passed

Commit `4fad75b57a20311f257411918ba55cff518a67a5` selects the existing upstream
`-noprealloc` option in the test pilot. DragonFly lacks the KEEP_SIZE reservation
operation used by the port's preallocation wrapper. The wrapper still returns
the real unsupported-operation error; no allocator, reservation substitute,
kernel change or archived close-authority service was added. Upstream's option
does not supply partial-block protection against exhausted backing storage.

An eighth pure native test exercises the actual Go-FUSE request parser, callback
dispatch and reply serialization for EIO, ENOSPC and EOPNOTSUPP, through both
vectored and fallback writes. It verifies an error-only reply with the native
negative errno and original request identity. It passed. This establishes the
userspace protocol boundary, not the kernel's buffered-write/fsync error policy.
The first manual eight-test invocation omitted the existing time-control path:
seven passed and its timestamp test failed before executing the native helper.
The corrected manual invocation passed 8/0/0; the exact-commit runner below also
passed 8/0/0. Both manual outcomes remain preserved.

Exact-source run `20261128T183337Z-49405be5` is terminal **passed**. Its actual
caller-owned HAMMER2 pilot passed write/verify, eleven namespace operations,
unrelated-user denial with traversable ancestors, busy normal-unmount refusal,
cooperative signal retention, reopen/append and final verification. All three
normal native unmounts returned 0 and all three owned workers naturally exited 0.
Held source and original target-underlay identities survived all three cycles.
This is staged native qualification, not core/helper/installed admission.

The PDF comparison checks file bytes, not metadata. The failed earlier pilot's
mounted bitcoin.pdf readback differed; its exact length/difference is unknown
because further probes of the stuck target were avoided. Current reference
bitcoin.pdf/ethereum.pdf/transformer.pdf SHA-256 values independently match the
earlier pinned receipts. In the corrected pilot, all three PDFs match those hashes
on every phase, including the final reopen. Only page.txt is appended, and a new
second.txt is added. No intentional PDF modification occurs.

Canonical evidence: `validation/native-go-adapter-20261129/20261128T183337Z-49405be5/`.
Its 29 collected native logs/receipts include exact runner/source manifests and
verified log hashes. Collection manifest SHA-256:
`b3cb1962bf9c65b41888d14a367093c674440fe12ccf4134c8d40418aee9117d`;
root receipt SHA-256:
`5bd4fba01bbc913023f247441fb5f392db837f8c8a83cd6a7e26854d9f2c91b4`.
Reference checks and earlier manual controls are adjacent in
`reference-pdf-hashes.json` and `write-error-control.json`.

The previous Go 24078/helper 24088 failure remains retained; this successful new
fixture does not repair it or prove kernel error reporting. The next product step
is shared Go builder/native-tool provenance, followed by minimal integration with
the existing core/helper/supervisor/session journal. Current directory admission
remains off. Cryptomator and bounded CryFS work remain independent and pending.


## 9. Shared Go builder and its mounted artifact qualified

Builder commit `44b8037b9d93e2cf01490b1cac72ffcd66260d21` and pilot recipe commit
`a974f8c7d3fae09dc05e8fae9dafdcddd25c6c88` connect the ordinary port to
`scripts/build-folder-backends.py`. Engine patch selection is DragonFly-only.
The exact engine-required Go-FUSE module is checked against go.sum and
`go mod verify` before copying/patching privately. The shared module cache is
never patched or chmodded. The build also produces the small native tool with
source/header/compiler hashes. Other OS build paths remain unchanged.

Run `20261128T184155Z-85cb05e5` is terminal **passed**: 22 builder tests, actual
shared Go/native-tool builds, 29 Go-module identities and 60 notice files, plus
the representative mounted pilot using those exact shared artifacts. All 60
notices were independently rehashed on collection. The pilot passed native
RW/caller identity, payload/namespace/foreign-denial/busy/signal controls,
write/reopen/append/final hashes and three normal unmounts with actual exit 0.
This establishes the staged shared-builder result, not core/helper/package admission.

Engine SHA-256:
`472f5308c81cea8d4f56e407d43ccf0cc8228c8033c265e1504b7295fd3f7f2c`;
native tool SHA-256:
`d94d4e1c7f6a327bbc197a53f3a2e744a4168f69989d2d2f1b9fb7dd7f6b3c3f`.
Canonical evidence: `validation/native-go-adapter-20261129/20261128T184155Z-85cb05e5/`.
Its 70 collected files include notices and build/stage/engine/namespace/root
receipts; collection manifest SHA-256:
`f2b12d6ffc9f3cfefd8bdb49f6dbd22ec7cc44dd984a37287c406d2ba26f9d43`.
Root receipt SHA-256:
`d044473fc71336c1a456a57d9b83e910f9e7f90657863ef09983ef6e2958010d`.
Builder manifest SHA-256:
`c35f1daa745a3454c1c1f49bbfd31ffb3793bfae82d9e53b05c53d55b8305362`.

Next: connect ordinary native observations and caller-owned startup/checked close
to the existing shared supervisor/journal, then admit the demonstrated Go route
and qualify actual core/CLI/helper/Slint/package behavior. Current product
admission is still off. Previous retained failures remain separate obligations.


## 10. Native core observations, mount result and repeatable artifacts

Commit `d29ded4fef992be8d5d534bb6242a18e7dccaaa0` connects the shared folder
core's native process and mount observations to the existing C binding. It
reuses private program discovery; root queries require administrator-owned paths.
Public native PID/birth/zombie data distinguish exit from inspection failure;
cached native FSIDs replace textual mount-command matching. Admission remains off.

Native workspace check/test passed: 135 passed, zero failed, five existing ignored,
including 43 desktop passes. After adding native tests, the affected folder suite
passed 18/0/0, including live/reaped-child identity, exit before reaping and cached
root/absent mount observations. These are separate scopes, not 153 unique tests.
Exact tested Rust file hashes match the committed source. The initial manual
check used the wrong Cargo cache path; only its verified owned unprivileged Cargo
child was interrupted. The corrected check/tests passed using the established
cache. All attempt receipts and raw logs are collected under
`validation/native-go-adapter-20261129/core-native-observation/`.

Commit `1858fd25bf9bc6bc8cf2447ea10f38de65a896c3` makes native tool version 2
return the positive FSID/source/actual target after mount and INIT complete.
It uses held-target getcwd plus the cached native table, rechecking the path;
no new service, allocator or close-authority protocol was added. Its exact-source
shared-builder mounted run `20261128T190026Z-f889deea` passed all representative
controls and three normal closes with actual exit 0. Ancestor-rename/adversarial
startup integration still needs its own tests; this pass does not imply them.

The two earlier shared engine builds exposed absolute temporary replacement paths
in Go build metadata despite -trimpath. Commit
`12cbd28779a0d5b4cb450e43ee0c873832c55b8a` uses a temporary source-relative
alias for the verified private Go-FUSE copy. It refuses an existing alias and
removes only the alias it created. Other platform paths are unchanged.

Run `20261128T190823Z-c23c358b` passed 22 builder tests, two actual shared builds
with identical engine/native-tool hashes, and the full staged mounted lifecycle
with three native unmount 0/worker exit 0 outcomes. Engine SHA-256:
`a7582a8c4e88b77a41037d678ba81721a20317ae8e7db7470ad9c6a7c10fae2d`;
native tool SHA-256:
`07fb3adba0cd70b5cf20e443df6ee4a91265efaebbd4caa92fccf07b48ab4a08`.
This verifies repeatability for the recorded native toolchain/profile; it does
not replace installed CLI/helper/desktop or backing/device/reboot qualification.

Canonical collected manifests under `validation/native-go-adapter-20261129/`:

- `20261128T190026Z-f889deea/collected-manifest.json`, 70 files, SHA-256
  `1ef1a767e1232dacd11370bd6b0be0f787b65897c627deee9c41b0ca31fb1fa5`.
- `20261128T190823Z-c23c358b/collected-manifest.json`, 72 files, SHA-256
  `255f923cb9819ddad650dc8c8674fb9d403ff54ad9a3d312e8ac5caa40211bd9`.
- Latest successful root receipt SHA-256:
  `633403e358def9867cea2dead31dfba31460722449fe01cf503fa50804692a92`.

Next is actual core/helper caller-owned startup and normal-close/session journaling,
then helper capability and installed/frontend/backing qualification. Current
code supplies observations, not a completed mounted product route. The earlier
Go 24078/helper 24088 and CryFS failures remain retained; newer passes do not
repair their original outcomes. Cryptomator and bounded clean CryFS work remain
independent pending requirements. No native disk matrix is reopened.


## 11. Caller startup preparation and source-bound close controls

Source `7f1f201cd70a520451f47fa277c2f34dd84d05d7` adds the ordinary native
startup preparation to the existing supervisor: held source/target/parent,
invoking-account engine UID/GID before exec, inherited native FUSE descriptor,
root-trusted backend paths and actual native mount result recording. The engine
keeps its held source as CWD. This is preparation with platform admission off;
it does not establish a mounted CLI/helper product pass.

The native workspace check/test for these inputs passed 140 tests, zero failed,
five existing ignored, including 43 desktop tests. The initial attempt omitted
a newly added Session field in a supervisor test literal; the corrected inputs
passed. Evidence: `core-startup-wip-inputs-004.json` and
`core-startup-wip-check-004.json` in the canonical native-Go validation directory.

Actual native receipts show FSID reuse across consecutive mounts. Native tool
version 4 therefore reuses the already-qualified disk adapter's protected
per-session symlink to `/dev/fuse` as the native published source name. Ordinary
unmount checks both FSID and source name through the held target parent. This is
an existing OS/device-label pattern, with no new kernel code, mount service or
archived authority protocol. Native source/target labels must fit the host's
80-byte statfs fields; longer paths are refused rather than bypassed.

Run `20261128T193320Z-7b9ea288` at this exact source passed 22 builder controls,
two identical shared builds and the mounted write/append/verify pilot. All three
normal unmounts and engine waits returned zero. In both later cycles the FSID
was reused; a close carrying the previous source name was refused, preserving
the current worker. Busy/signal retention, namespace controls, foreign denial
and exact PDF readback also passed. These are staged adapter results, not
installed-product, backing-matrix or reboot qualification.

Collected 72 files, including raw root receipt/logs, all notices and manifests:
`validation/native-go-adapter-20261129/20261128T193320Z-7b9ea288/`.
Collected manifest SHA-256:
`3777eb1336d723696901e2c3d5b1f6b5c1553ff95be6e073f01b19e8e283013a`.
Root receipt SHA-256:
`a65baa148141760ce5375ae41a5f6c0459b7679baf5b5900a5f908f48c5fa837`.

The earlier `bitcoin.pdf` mismatch was in the mounted test copy: it failed byte
comparison, not merely a comparison of filesystem timestamps or permissions.
The exact byte differences were not collected from the retained failing mount,
so content versus embedded PDF metadata/length is undetermined. The reference
PDFs' hashes were independently rechecked and unchanged. Later successful runs
compare every PDF byte; only the text payload is appended.

After collection and verified absent runner PIDs, the three terminal source trees
from runs 190026, 190823 and 193320 were archived, restored and fully compared
(type/mode/file hash/symlink target) before removing only those source trees.
Fixtures, caches, root states, logs and all failed resources remain retained.
Receipt: `terminal-source-archive-004.json`; `/tmp` free space became 392704000
bytes. Shared core close/list/startup hooks and helper admission remain the next
product gate; CryFS and Cryptomator remain independent pending work.


## 12. Shared core/supervisor/helper hooks committed, admission still off

Commit `f5b03a3` connects the ordinary native startup preparation and checked close
through the existing folder supervisor and session journal. Root mounting records
the real native result; the backend runs as the invoking account. Discovery uses
cached FSID plus the protected session source and follows the observed current
target. Normal close rechecks the held parent, requires native unmount success,
checks the original underlay and retains the shared actual backend/monitor wait
and exit-result checks. Cached absence alone cannot confirm close. Busy, uncertain,
live native-unmount and missing-result states remain recoverable records.

The desktop now distinguishes a directory backend from a login-session request.
It checks the additive `dragonfly_directory_protocol: 1` helper capability before
sending explicit Go or conservative Auto requests; the helper advertises this
capability on DragonFly. No new mount service or archived authority framework was
introduced. All three directory models remain unselected at this commit.

Native `cargo check --workspace --locked` and `cargo test --workspace --locked`
passed: 143 passed, zero failed, five existing ignored (67 core, 44 desktop,
20 CLI, 11 helper, one capability test). New tests cover FSID reuse with a different
source, ambiguous/foreign mount rows and exact numeric helper-version gating
before stdin for create/mount/unmount/Auto. All six tested Rust file hashes match
the commit. The first close check used the wrong type for an existing trust
function; after correction, two desktop tests exposed the directory/login-session
conflation and the supporting frontend fix passed. Failed attempts remain failed.

Raw receipts/check/test logs from all attempts are collected under
`validation/native-go-adapter-20261129/core-startup-and-close/` (14 files).
Collected manifest SHA-256:
`166b424f90773b58111503b3b09edc0fddf4d3e9adbc00fec108abf252080259`.
These are build/regression checks, with no mounted Rust CLI/helper pass yet.

Next: enable only the Go candidate for native product qualification, reuse the
shared conformance/desktop harnesses, and validate actual create/mount/payload/
normal close/reopen, wrong credentials, busy and namespace changes. Then package
its native tool/notices and cover the five backing filesystems, applicable devices,
reboot and remaining recovery gates. CryFS's clean full-engine and caller-locking
assessment and Cryptomator's ordinary provider/integration remain independent.
No new active storage fixtures were created by this workspace check, and previous
retained failures were not altered.


## 13. Candidate admission and current test/staging support

Go candidate admission `3c364226af10d42720987b580b09bd39b30408b8` enables only
DragonFly gocryptfs in the core/desktop model and marks it selected/incomplete
in ENCRYPTION.md. CryFS and Cryptomator remain disabled. Native check/test009
passed 143/0/5 ignored, including 44 desktop tests. The first attempt008 exposed
the old two-format desktop expectation; updating it to three passed. All nine
recorded inputs match the committed candidate.

The existing conformance harness now explicitly supports trusted sudo -n mount/
close for this caller-created route (`b0d6c79`, 27 native controls passed). The
shared stager includes the native tool, both patch identities and module/native
source provenance (`266213e`, `c636204`, 59 native controls passed). The actual
staged artifact additionally exercised ELF dependency and Rust/Go notice audits.
Raw input/attempt/control evidence: `candidate-admission-and-staging/` beneath
the canonical `validation/native-go-adapter-20261129/`, collected manifest SHA-256
`a6ad81494894686d2b01ee522c8868478365592c2d6c48bed9e51cbde78679b4`.

Test support `30063d4` adds a separate plaintext mount/alias parent to the existing
harness, with 28 native controls passed. This lets actual backing tests keep
ciphertext on the selected filesystem while mount targets and the symlink alias
control use a suitable native filesystem. exFAT need not supply symlinks for an
alias test. No new product setting, filesystem emulation or archived mechanism
was added. The actual five-backing campaign is still pending.

## 14. Actual shared product development workflow results

Product source `3c364226af10d42720987b580b09bd39b30408b8` built the real CLI and
helper, then the shared stager produced a Go-only development archive with its
native tool and full notices. Archive SHA-256:
`c31159ccc5d6de1f82b73927c4fd855503322af53fe4fff9d9c3fdd336c83d15`.
Its 381 payload files were copied to and rehashed in the administrator-owned
prefix `/usr/local/libexec/lurker-go-product-3c364226af10`. This is a CLI-only
development artifact, not a final full release/native installer result.

Run `20261128T201157Z-53284a0c` passed all 20 explicit CLI checks and all 20 Auto
CLI checks: create, overwrite protection, native mount, application writes/fsync/
rename/truncate/SQLite WAL, pinned PDF/text payload, duplicate/alias refusal,
busy-close refusal, normal close, wrong password, reopen/verify/append and repeat
normal closes. The overall job remains FAILED: the following helper harness
used unsupported Path.open(opener=...) before creating a helper vault. No helper
mount was created by that failure; one empty test directory remains accounted.

Harness fix `069cfd4701e62c7b45c95044fac2e89adf91f96b` uses ordinary open() and
adds helper-only continuation after verifying every installed payload hash.
Run `20261128T201618Z-c2f766c9` passed against those same product binaries:
helper create, three mount/payload write-append-verify/normal-close cycles,
authorized native listing and actual real/effective/saved engine UID1300.
The harness revision differs from the recorded product revision; no Rust engine
or product was rebuilt, and the 40 passing CLI checks were not repeated.

Run `20261128T201939Z-a88e30ba` passed the existing opt-in real Slint/software-
renderer callback test, UID1300 through that installed helper: create, mount,
write/sync, close, reopen/read and close, with helper-backed active rows. The
existing desktop test executable SHA-256 is
`6100f76d504028533e1e215b174fe11132f853179e821ed796bb9910168731ff`.
All 142 tracked crates/apps/Cargo input files were compared to the current source
before carrying it forward from workspace009. This is real callback/renderer
coverage; an installed lurker-desktop executable and a real winit window remain
separate pending gates.

These new product fixtures used tmpfs backing. They establish shared workflow
behavior, not current HAMMER2/ext4/UFS1/NTFS/exFAT or reboot qualification.
All new owned directory mounts were closed. The postrun cached table has zero
current Go session rows; the same fourteen old retained mount rows and original
CryFS9026/10057/11428 and Go24078/unmount24088 processes remain. There is no
clean-host claim and the old failed close is not relabeled as recovered.

Evidence is under canonical `validation/native-go-product-20261129/`:

- Product/CLI run: 421 collected files, manifest SHA-256
  `1f39f9480ac919fc102966e476f9371aa70847315aec06a3294719a31db58155`.
- Helper continuation: manifest SHA-256
  `a1c44a39e9b5404289ef8783460c137cf5f532ee561fe4e8c89be328cda2a7a7`.
- Slint callback run: manifest SHA-256
  `a731a0d5c1ebc06a7c721aab69b5521d6f3cce4d71908242123f47def539a3ba`.
- `desktop-source-carryforward.json`, installed payload hash/mode/owner audits,
  postrun inventory and the complete development archive are collected.
- The two terminal product/helper source trees were archived, restored and fully
  compared before removing only their source directories; all fixtures, caches,
  raw logs, installed artifacts and failures were preserved.

Next: actual current Go backings and applicable devices/reboot/failures, complete
full package/desktop/installer validation, then final inventory/reporting. Continue
bounded clean CryFS full-engine/caller-locking assessment and ordinary Cryptomator
provider/integration independently. The excluded allocator and archived authority
framework remain inactive; completed native disk qualification stays closed.


## 15. Current Go product: all five encrypted backings passed

Product `3c364226af10d42720987b580b09bd39b30408b8` in the root-owned
`/usr/local/libexec/lurker-go-product-3c364226af10` passed 24 checks on each
of HAMMER2, ext4, UFS1, NTFS and exFAT: 120 passed, zero failed/skipped.
The same already-qualified native LUKS1 candidate provisions the outer encrypted
containers. This reuses its existing crypto/filesystem support; it does not repeat
or replace the completed native disk qualification.

| Backing | Native run | Retained home fixture suffix | Result |
| --- | --- | --- | --- |
| HAMMER2 | `20261128T203003Z-151ee777` | `go-backing-hammer2-97cd5aea52d5` | 24 passed |
| ext4 | `20261128T203845Z-a017ee2f` | `go-backing-ext4-a9c51a0e4f65` | 24 passed |
| UFS1 | same four-backing run | `go-backing-ufs1-420459ae4cce` | 24 passed |
| NTFS | same four-backing run | `go-backing-ntfs-b2484d104386` | 24 passed |
| exFAT | same four-backing run | `go-backing-exfat-54e0e0957cf3` | 24 passed |

Each case positively checked the native filesystem/provider, root journal, full
FSID/source and actual caller UID1300/mode700. The shared CLI suite exercised
create, native mount, application write/fsync/rename/truncate/SQLite WAL, pinned
PDF/text payload, duplicate/alias/overwrite/wrong-password/busy refusals, normal
close, reopen, append and five final payload hashes. Four additional checks per
backing cover inner reopen after normal outer-container close/reopen, application
bytes, all five payload hashes and another normal inner close. All inner and
outer mounts closed normally. These are current CLI-only development product
results; final release/installed desktop, applicable devices, reboot and wider
failure coverage remain separate incomplete gates. CryFS/Cryptomator are not
qualified by Go's passes.

Home fixture root is
`/home/adjutant/.cache/lurker/host-finish-20261128-dragonflybsd/`.
Images, private keys/passwords and expected application bytes are preserved for
reboot work; credentials are excluded from collected reports. Logs were exported
before outer close. HAMMER2 required one evidence-only third outer reopen/export;
its operation receipt records the updated image hash and successful normal close,
without relabeling or rerunning the original Go test.

Test support: `6e64a38` adds the bounded backing controller; `c0f017d` exports raw
logs before outer close; `6f7d207` uses exclusive private report creation and
synced atomic replacement without redundant chmod on ext4. The latter passed
29 native conformance controls, including mode600/no-follow/no-clobber and held
reader checks. None changed the mounted product binaries.

Canonical evidence: `validation/current-go-backings-20261129/`.
HAMMER2 collection: 26 files, manifest SHA-256
`49f21d23d8d27bf451615907886b625ac3a8b7ebfe1da881cb4b0774f25d2b24`.
Four-backing collection: 176 files, manifest SHA-256
`23275b0db64e5d50b627e2e25712d411a60cae3d41eb84f4559a67594cc40d07`.
Original historical failed workers/mounts remain separately retained and are
not repaired or reclassified by these successful independent fixtures.


## 16. Startup refusal and ancestor replacement regression passed

Source `a83d070d36a406f9468d0bf72767cb28925d4d78` moves native source/target
validation before private session-directory creation. A native preparation refusal
now writes the existing unsuccessful backend-result record before the monitor
returns, matching ordinary spawn-refusal handling. It cannot satisfy clean-close
validation. No backend/native mount has started at that point.

Native workspace check/test010 passed 143 tests, zero failures/five existing
ignored; all ten recorded input hashes match the committed source. Run
`20261128T205554Z-7744f59f` built and staged the actual CLI/helper into a new
root-owned development prefix `/usr/local/libexec/lurker-go-product-a83d070d36a4`.
All 381 installed payload hashes/ownership/modes were verified. The existing
Go engine and C4 native adapter were reused under their unchanged hashes.

The actual helper campaign passed 32 assertions, including operation results:

- Public source and target refusal leaves no empty active session; authorized
  listing remains usable and valid mount/close succeeds afterward.
- Source ancestor rename plus same-path replacement cannot redirect encryption.
  The stale source refuses close, the verified target closes normally, replacement
  source stays untouched and reopening the original source preserves bytes.
- Target ancestor rename plus same-path replacement refuses the stale target;
  closing by original source follows the actual native row. Replacement sentinel
  is untouched, original target/data reopens and closes normally.
- An explicitly constructed stale negative journal invokes the actual supervisor
  with a replaced source. It returns 1, writes code=null/signal=null/closed_ack=false,
  and creates neither backend-process nor native attach records. The helper
  archives that failed unmounted startup with an error, rather than reporting a
  clean close. Listing/retry/readback/normal close then succeed. This negative
  test journal is labeled in the receipt and supplies no positive close authority.

All new mounted sessions closed. The failed negative journal and private fixture
`/tmp/lg-recover-c869a1ec1498` remain as evidence. Original retained historical
resources were not manipulated by the test. Remaining gates include actual
daemon/control loss and relevant backing I/O failures, applicable devices/reboot,
full installed release/desktop delivery and the other engines.

Evidence: canonical `validation/native-go-product-20261129/startup-refusal-010/`
contains native check/test/receipt; run subdirectory
`20261128T205554Z-7744f59f/` contains six collected raw files, source/runner
manifests and installed audit. Collected manifest SHA-256:
`5eb4f749fe0aceaf7963f5e3ec4b66b22ae7c9b6c901176565b04217d3dc5ff4`.


## 17. Clean full CryFS engine and original allocator assessed

Shared builder source `d1c254cc02c3b21edb57a3e66922fc175654834a` adds the
existing FreeBSD native-package CMake route for DragonFly. The original FreeBSD
default is preserved; 22 native builder controls passed. Run
`20261128T205955Z-e7fcf706` completed all 367 compile/link steps and the actual
CryFS version check. Publication then FAILED because the installed external
`fusefs-libs-2.9.9_3` prerequisite lacked its license text. The original failure
and complete build log are preserved.

The missing text was supplemented from the original libfuse 2.9.9 archive after
verifying its official DPorts checksum; runtime binaries were unchanged.
Completion run `20261128T213141Z-8423c157` passed using the same cached native
objects and exact engine SHA-256
`321b6ef3d7a24dbe46b603e5a33cc560ae4c2d8563080cc0350ea75c20e68901`.
The manifest includes runtime dependency identities and notices. This engine
selects only common durability, the DragonFly platform guard and exclusive block
publication. Both allocator files match upstream HEAD byte for byte. The custom
allocator/bootstrap and archived authority/provider framework remain excluded.

An actual UID/EUID/SVUID1300 initialization with that full engine immediately
logged `Error calling mlock. Errno: 1`; cached mount tables were unchanged. The
upstream CLI nevertheless returned exit 0 after logging the exception. Neither
a successful version/build check nor this zero exit is a mounted workflow pass.
The first control classifier required nonzero exit and recorded an unclassified
result; that original record is preserved beside an explicit diagnostic/state
assessment. Fixture `clean-cryfs-caller-f4d6af40177a` is private and retained.

Full integration/build of retained item 1 is now verified without item 3. The
180-second startup policy remains unchanged. Eligible caller mounting, UFS1
startup and normal close remain incomplete: no allocator substitute, disabled
locking or routine root encryption/I/O was used. CryFS stays disabled while
independent Go/Cryptomator/delivery work continues. Canonical evidence:
`validation/clean-cryfs-full-engine-20261129/` (24 collected files), manifest SHA-256
`8b89d34a2af2ee18ae711283be71b801ecf41a3179c88fd40d1624b84ad4d4cd`.

## 18. Build space and bounded Go full-storage gate

An unused compiler target was archived outside the guest and restored/compared:
10,797 entries matched names/types/modes/file lengths/content hashes/link targets.
The first comparison incorrectly included OS-specific directory allocation sizes
(1,555 differences, no content/type/mode differences); its failure is recorded.
Only the unchanged, unused `cf480dbd5d198777184f/target` compiler tree was removed.
Archive SHA-256:
`ed96fb16b7257f627db0ba8657b5f85d2bd8a86f10afb105c9b278396ab4d790`.
Two ordinary documented HAMMER2 `bulkfree` passes returned 0 and reclaimed prior
deletions. Root free space became 7,102,336 KiB; fixtures/current binaries and old
failed sessions were preserved. Resource receipts are in
`validation/resource-archives-20261129/`.

A fresh 16GiB qcow2 was created and attached through the authorized system libvirt
connection as `vdc`, serial `lurker-finish-dfly-dir-20261129`. Domain UUID and all
three existing disk attachments were verified unchanged. Guest enumeration is
pending; no new device was formatted. No existing disk is expendable. Preflight
receipt: `directory-scratch-disk-20261129.json`.

Harness `b9841ea83a` adds the existing bounded ENOSPC/SQLite workload to the
owned UFS1 backing controller. Run `20261128T213318Z-ec9a6bc8` FAILED before any
full-storage write: create/mount/baseline application and SQLite WAL passed, then
the capacity safety guard refused. The new test mounted native UFS1 with
2,048-byte allocation units (394,274,816 bytes); the inner Go FUSE `statvfs`
reported 4,096-byte fragment units with the same block count (788,549,632 bytes).
The stock `fuse_vfsops.c::fuse_statvfs` fixes `f_frsize` to `PAGE_SIZE`, while
Go's native conversion preserved backing block units. The subsequent count
normalization passed the controls in section 19; the guard was not relaxed.

Both new inner and outer mounts were normally closed with exit 0 in a separate
recovery receipt. The original run remains failed and its fixture is preserved.
No ENOSPC/SQLITE_FULL/recovery pass is claimed. Raw collection is under
`validation/current-go-backings-20261129/20261128T213318Z-ec9a6bc8/`, manifest
`c3c65890d8164a4b5df52cb73d0e41cef8221b66b46e36350f79103f05f710f2`.
The new engine and mounted capacity controls passed separately (section 19).
Bounded full-storage and final installed-artifact qualification remain pending.


## 19. Go capacity normalization passed native and mounted controls

Commit `f500044` converts backing block counts into DragonFly FUSE page units
using ordinary checked integer arithmetic; partial pages round down and an
unrepresentable count saturates. Both reported block-size fields use the native
page size. This matches the existing kernel interface without changing the kernel
or weakening the bounded-storage safety guard. Nine native controls passed with
zero failures/skips; their source hashes match the committed inputs.

Source `919238f5374b8f926a5bf0190cf1aae72c3ae18c` adds an actual mounted-capacity
comparison to the existing native pilot. Run `20261128T215035Z-bc9476ad` passed
22 builder controls, the shared native build and three mounted lifecycle checks.
Each mount reported exactly 33,211,547,648 bytes, matching the backing despite
its different fragment size. Pinned payload persistence, namespace operations,
busy/signal handling and source identity controls also passed. All three mounts
closed normally with successful natural worker exits. This validates the count
conversion; the bounded UFS1 ENOSPC/SQLite recovery gate remains unexecuted.

The new shared Go engine SHA-256 is
`9863975e9e692c995a8eaedae7160762f66c53d110ffa680325391b373ff0c89`;
the native C4 adapter retains SHA-256
`c636da9668a08ef85fdfb2f62acc319707757bf51e2b9a58e9e5a25b64059c77`.
Canonical evidence: `validation/go-statfs-units-20261129/`; native-control
manifest `3c5d14543c8d4a8e69b8026a468c58e7b26b02baab59840716ea2276bfeecc63`,
shared build/pilot manifest
`4985e250631f861c63d48408fe0876f9840cee0bdcfe1ff1002c450bcc11ccff`.

Full release run `20261128T215728Z-97e522ec` is building the frozen source
`919238f5374b8f926a5bf0190cf1aae72c3ae18c` through the existing shared Unix
builder, including CLI, helper, Slint desktop, native disk backends and this
exact Go engine. Native package creation follows in the same job. It remains
in progress; no release, package installation or installed-desktop pass is
claimed. Compiler temporaries use owned persistent storage and the one-worker,
continuous 1GiB free-space guard remains enabled.

Test-only commit `80ec106` reads either the existing development manifest or the
standard shipped package manifest, verifies all recorded payload hashes and
administrator-controlled paths, and permits the same backing/helper/recovery
controllers to target the real installed prefix. Its native unittest passed,
including rejection of a modified helper. This does not change the frozen
product binaries or manufacture a development manifest for an installed package.


Commit `c6b2d27021ae6d90b9766f4f0499c2e09721ef4f` extends the capacity comparison
to every mount in the five-backing controller. Its native regression test passed
one test with three cases: the corrected UFS1 page count is accepted; the actual
historical doubled capacity and an excessive rounding discrepancy are refused.
These controls do not constitute execution of the pending installed matrix.

The full-desktop notice review found that the stager omitted standalone notices
for its embedded Inter Tight and JetBrains Mono fonts. Commit
`2e7b2a49551a5a028383ebbbf2501365880508e8` adds the unchanged pinned upstream texts,
their provenance and conditional desktop-package staging. All seven TTFs match
the source being compiled; their copyright metadata matches the supplied notices.
Native controls passed: 59 staging, 6 BSD-package, 8 archive and 19 build-controller
tests (92 total, zero failed). Evidence is in
`validation/full-product-release-20261129/`, manifest SHA-256
`19e5a157128b69fad5088af94c67be3822303cb5c62996f8c24954eb35b52e14`.
The original 919 release job remains in progress and is preserved. Before any
installation, build/package the notice-corrected 2e7 revision using the existing
compiler cache and unchanged verified Go artifact. No installed-package or
installed-desktop pass is claimed for either revision yet.

A private read-only archive preserved 428 protected journal entries and process/
boot/mount observations, excluding mounted aliases before stat or traversal.
The same 14 old retained mount rows remain among 28 total native rows. Skipped
paths are explicit; this is not a complete storage backup or a close receipt.
Archive SHA-256 is
`ab3aec05b4981edad2a57767ab2215cd36fbfa4207cfeb0c92adf38aaa14123c`;
receipt `validation/retained-resources-20261129/20261128T221303Z-receipt.json`.
The ordinary X11 automation prerequisite is installed for actual window testing.


## 20. Full native package and installed CLI/helper qualified

Release source `2e7b2a49551a5a028383ebbbf2501365880508e8` passed the complete
optimized CLI/helper/Slint build, shared staging and native package creation in
`20261128T224351Z-86871a55`. The native package has 914 payload files, including
the manifest and both embedded-font notices. Package SHA-256:
`42216aa79bc6c85770dcfad4312819c0c8d7ba09fd671e8379989668ea70c8b1`;
staged archive SHA-256:
`b377ba527471103c9802cd9e525fe3502aeb754221ae7c9382b49f6df3feb127`.
The Go engine and C4 binding retain their section-19 hashes. All three Rust
product binaries are byte-identical to the original 919 release build; its
native package remains preserved separately and was never installed.

The actual native package was copied to administrator-controlled storage,
installed at `/usr/local`, removed with native `pkg`, verified absent and
reinstalled from the same package. Both audits verified all 913 manifest entries,
root-controlled paths, the exact manifest and package database integrity, helper
capabilities, and actual Go/tcplay runtime probes. The first audit attempt stopped
at the unsupported CLI `--version` argument after installation and integrity
checks succeeded. That original harness failure and its exact controller source
are preserved. A separate corrected continuation used `--help` and completed
removal/reinstallation; no product change was made for the unsupported flag.

Run `20261128T225451Z-967924e9` then passed against that installed package:
20 explicit CLI checks, 20 Auto checks, the real helper's three mounted
write/append/verify phases and all 32 refusal/ancestor-replacement/failed-startup
recovery assertions. All new mounts from this campaign closed normally. The
helper harness retains a legacy development-lifecycle status label; its actual
`/usr/local` prefix, native package manifest and full payload verification identify
this as the installed full product. The actual installed desktop window/storage
flow remains unqualified.

Canonical evidence:
`validation/full-product-release-20261129/20261128T224351Z-86871a55/`
(manifest `b764f255c6f6e8c2de7d5bbf4c1b148107d81da1e480a997f94307294f9565d8`),
`validation/full-product-release-20261129/native-install/`
(manifest `b75f698624b52750c1a4cc17b2e80b071939747a77766d557a5688c5e018d69d`),
and `validation/installed-go-product-20261129/20261128T225451Z-967924e9/`
(48 files, manifest `20b17ee88a292a3eb91a0e9ca85e0cfbe77f66174e98392d2de16e128f3df5a3`).
Verified private candidate archives are retained under
`/srv/build/lurker-host-finish-20261128/dragonflybsd/candidates/2e7b2a49551a/`.
No public release, main merge or push was performed.

## 21. Installed bounded-storage case stalled; no exhaustion pass

Run `20261128T230037Z-7fbb9856` uses the same installed package and a new
384MiB encrypted UFS1 backing. Create, mount and baseline file/rename/directory
sync/SQLite WAL checks passed. The new capacity guard passed with source
394,274,816 bytes and mounted 394,272,768 bytes: the 2,048-byte difference is the
required page rounding. The previous doubled-capacity bug is not reproduced.

The exhaustion phase then stalled in native buffer waits. Controller 45529
remains live with TERM/KILL pending after the existing runner's 1,200-second
stage timeout attempted to terminate its process group. Runner 45520 waited for
that uninterruptible child. An identity-checked SIGINT was sent only to the
orchestration runner; it released its active-job lock during cleanup but then
also entered a native wait. Neither this interrupt nor the timeout is a normal
storage close. The original runner result is preserved without rewriting its
unfinished status. Exact storage completion and the cause of the stall remain
unknown. No ENOSPC, resumed-write, SQLite recovery or normal-close pass is claimed.

Fixture `go-backing-ufs1-56710f027af4`, outer `/tmp/lg-outer-95311e1b5f49`,
inner `/tmp/lurker-mounts-l6g3z3pg/mount with spaces`, root session
`/var/run/lurker-folders-1300/session-45636-1795906866204188112`, monitor 45640
and worker 45643 are retained. The worker uses the installed engine as UID1300.
The source, journals, private credentials and image must remain preserved.
Known historical failed resources remain separately accounted for.

The review also found that this adapter put test reports on the same filesystem
it exhausts. That is a harness hazard requiring reports/logs outside the bounded
backing before a retry; it is not a demonstrated cause of the native wait.
Future native-storage observation timeouts must retain their operations rather
than invoke the runner's forced process-group termination. These harness changes
are pending. Guest recovery is needed before independent native validation can
continue; an orderly recovery reboot must be recorded separately from the
required payload persistence campaign. No forced unmount or additional storage
worker signal was used to manufacture a passing result.

Pre-interrupt state:
`validation/installed-go-full-storage-20261129/20261128T230037Z-7fbb9856/pre-orchestrator-interrupt.json`,
SHA-256 `67966438e193f749882ee04b706e67d67667fb859162b33155033417056e708a`.

## 22. Recovery archive verified; orderly shutdown has not completed

Before recovery, a private external archive captured the live job source,
selected job records, protected native/session journals and the new fixture's
credentials/expected application bytes. All 1,487 TAR entries were verified
against the archive inventory: regular-file lengths and SHA-256, permissions,
UID/GID/type and symlink targets. Mounted aliases and special files were skipped
explicitly. The live source was not deleted. This is neither a disk/RAM snapshot
nor evidence of a clean storage close.

Archive: `/srv/build/lurker-host-finish-20261128/dragonflybsd/private-retained/20261128T233735Z-pre-recovery-002.tar.gz`,
SHA-256 `7e060ed98faa6e7e489647ba7afeb93e0d9cce07c72817d6271ae87577238df2`.
The first archive attempt failed on a special file and is preserved separately.
The second archive's initial validator incorrectly compared full `st_mode` with
TAR permission bits; verification succeeded after accounting for TAR's separate
file type. No archived bytes were changed to obtain verification.

At 2026-11-28 23:43:51 UTC, `sudo -n /sbin/shutdown -r now` was requested on the
owned DragonFly guest. It printed `Shutdown NOW!`; SSH then timed out. The domain
remains running and repeated console captures show dirty-buffer sync warnings.
A new boot has not been confirmed. No forced reset, power-off or forced unmount
has been issued. This maintenance recovery does not qualify payload persistence.
The storage test and old retained failures remain failed/incomplete.

Receipts beside the section-21 evidence: `pre-recovery-archive.json`,
`pre-orderly-recovery.json` (SHA-256
`2cbb31b5460b9421c4fbc9fba9da616ba80c8dcf890f47f2215b9aed8a280dee`),
`orderly-recovery-request.json` and `orderly-recovery-observation-001.json`.
Console captures are private external evidence under `private-retained/`;
three captures through 23:46:16 UTC have identical SHA-256
`1dc52ed5e7cf80ba56902398d28aa970da33e01be1932540dae028b4813a5af6`.

Harness changes are prepared in the worktree to put reports/logs outside the
exhausted backing, preserve explicitly marked native operations on timeout or
cancellation, and bound ordinary termination waits. They are not yet tested or
committed; required native checks await guest recovery. The installed product
remains frozen at `2e7b2a49551a5a028383ebbbf2501365880508e8`. No new mounted
validation or unsupported backend admission is claimed.

## 23. Upstream provider alternatives checked; native work still pending

The exact-source review in results section 23 found no ready DragonFly module in
current jFUSE or documented DragonFly support in jnr-fuse. jnr-ffi itself detects
DragonFly, which does not establish the higher-level FUSE ABI. The ordinary
upstream jextract/header porting procedure remains eligible for assessment;
neither a dependency switch nor a new provider was activated. Six frozen source
files and commit identities are retained in
`validation/cryptomator-upstream-route-20261129/sources.json`, SHA-256
`9ad8292d980303e7b0208c6a274ba136df12dd3041d044b66aa5381a634b96b8`.
The required Cryptomator provider, directory fsync and mounted qualification
remain incomplete. See `results/dragonflybsd.md` section 23 for the primary
source URLs and bounded conclusions. The guest still shows the same shutdown
console and SSH timeout; the explicit forced-reset decision remains pending.

## 24. Recovery prerequisite remains unresolved

One alternate graceful ACPI shutdown was requested at 23:56:05 UTC. At
23:58:18 UTC the domain was still running, SSH timed out and no new boot or normal
power-off was established. See results section 24 and canonical
`orderly-acpi-{shutdown-request,observation}.json` in the retained full-storage
case. No forced action was performed; the explicit reset decision remains
pending. Native validation and the required checks/commits for eight prepared
harness paths await guest recovery. The full plan remains unfinished.
