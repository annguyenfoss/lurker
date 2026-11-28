# macOS host finish — native-only CLI policy implemented

The current user instruction is: “testing the desktop app is OUT of scope.
only need to test cli”. That instruction supersedes the earlier desktop
qualification wording for this completion batch. The user subsequently approved
native macFUSE/kext for VeraCrypt and local FUSE-T/FSKit for the three directory
methods, retaining network implementation code without selecting it for new
product mounts. That policy is now implemented and CLI-qualified below. The
pristine ext4 control retains its explicitly different native transport. The
plan's literal source-pristine, same-FSKit comparison was not performed because
the pinned upstream dependency has no FSKit selector. The user approved retaining
the native macFUSE comparison as the bounded disposition, without developing a
new adapter. This is an accepted comparator constraint, not a same-FSKit pass.
Actual release-desktop storage interaction was not performed and is not a gate.
Earlier helper/callback results remain historical integration evidence.
No capability rating was changed. Buran was never rebooted or shut down.


## Native-only product policy implementation

Product source: `52e62497647e238cb0cb52af97fa753c3e6e5c87`.
Build/package run: `20261128T155539Z-8074a063`.
CLI workload run: `20261128T155805Z-ca3c8ba3`.
Final receipt/resource audit: `20261128T160129Z-5990c5f1`, harness `ff4320f8fd`
(full identity in runner metadata). All source and harness commits are retained
on `host-finish-20261128-macos`; no main merge or push was performed.

- `a9c79dd`: normal VeraCrypt builds default to macFUSE; existing package
  provenance validation rejects the historical network-based FUSE-T variant.
  Network source/build code is preserved, not admitted to product packages.
- `d62a5b1`: all new macOS directory-vault readiness checks require an actual
  local FUSE-T FSKit mount. Unexpected mounts retain their existing authenticated
  session identity for ordinary close. Legacy close is not blocked by this gate.
- `c795a94`: missing macFUSE loader failures receive the native prerequisite
  diagnostic; unrelated volume discovery can continue without that runtime.
- Existing production gocryptfs pins FSKit at link time; CryFS requests FSKit;
  Cryptomator already forces FSKit and refuses network/provider fallback.
  No adapter expansion, new transport, new protocol or kernel change was added.
- This branch already includes the tested CryFS chmod correction and disables
  new legacy Btrfs VM/network selection. Their earlier qualification is retained;
  no additional guardian/filesystem development was introduced in this batch.

Buran workspace check and tests pass: **161 passed, 0 failed, 12 ignored**.
Package/backend/native-builder policy checks pass, including rejection of a
network VeraCrypt manifest. The new protected app has 24 audited Mach-O images,
verified dependencies, administrator ownership and valid strict ad-hoc signatures.
Its four Auto-detection CLI suites each pass **20 checks**, **80 total**, including
wrong credentials, duplicate/alias/overwrite protection, application I/O, busy
close and repeated five-payload persistence. The gocryptfs suite inherits an
experimental SMB-selection variable; its fixed production FSKit choice still
passes the new actual-mount gate. No desktop interaction test was run.

The first aggregate CLI job remains **failed** solely because its final wrapper
counted three archived wrong-password `failed-session-*` records as active
sessions. All four workload receipts had passed. Commit `ff4320f` restricts the
active-session audit to `session-*`, preserves the archived failures and supports
hash-bound re-auditing. The successful continuation validates those exact four
receipts and unchanged package bytes without rerunning successful workloads.
Final audit confirms no owned mount, crypto view, active session, worker or runner;
the six intentional negative guardians remain authenticated and preserved.
Buran boot is unchanged; no host security settings or unrelated USB state changed.

New developer DMG: `Lurker-0.1.0-macos-native-policy-52e62497647e.dmg`.
SHA-256: `3c8c28a15af59add84dc492e7d0eb186bba66f7b095701a011b455575b365193`.
Protected app:
`/usr/local/libexec/lurker-qualification/host-finish-20261128-52e62497647e/Lurker.app`.
Private `native-policy-evidence.tgz` contains 133 individually verified files;
archive SHA-256 `40b1894c5711bee0940477b74d9b6ad3e93485834d4d44a2d298c6cc59988120`.
`native-policy-cli.json`, `native-policy-resources.json` and
`native-policy-frozen-package.json` are copied beside it. This is an ad-hoc
qualification artifact, not a notarized public release.

## Targeted final-package backing checks

Following the user's approval of the remaining-work assessment, run
`20261128T163746Z-029af34e` passes the two affected CLI backing combinations
against the unchanged latest installed app. Product source remains
`52e62497647e238cb0cb52af97fa753c3e6e5c87`; harness source is
`d37a5d2166e50d4facb51693ece1c71d1d91fd71`. CLI SHA-256 remains
`a0f882f015e754bb39ac6dc3fae36530ac4bcf7891a1beb29ae1c2a386064bb5`;
DMG SHA-256 remains `3c8c28a15af59add84dc492e7d0eb186bba66f7b095701a011b455575b365193`.

| Backing / encryption method | Installed latest CLI | Direct packaged-engine control | Persistence and teardown |
| --- | --- | --- | --- |
| Fresh ext4/macFUSE with `noapplexattr` / gocryptfs | All 15 namespace/syscall checks return 0 | All 15 return 0 | Protected hash and deleted-name absence survive normal reopen; both direct children and backing driver exit 0 |
| Fresh exFAT/macFUSE / corrected CryFS | All 15 namespace/syscall checks return 0 | All 15 return 0 | Same normal-reopen checks and actual exit-0 proofs |

These are **30 successful CLI syscall checks plus 30 successful direct-control
checks**, distinct from the earlier 80 general CLI checks. They exercise mkdir,
chmod, file creation/fsync, cross-parent file rename, directory rename, unlink,
rmdir and directory/root synchronization. Both opens of each plaintext mount
are actually observed as local FUSE-T FSKit; the new startup admission check
accepts both assigned backing combinations. No engine, Rust product or package
was rebuilt or changed. The direct controls use the packaged engines and are
not new pristine-upstream comparisons.

Normally closed fixtures are `/private/tmp/lurker-boundary-ext4-yur1j8_p`
(receipt SHA-256 `b5dc488679f4a2ef260a6b301b9cd5345e8b9049bf68563903a091ecd35a56db`)
and `/private/tmp/lurker-boundary-exfat-qfq00ple`
(`f966c9b462070a1a4505846af5c450053230f385e021b7938e43134183ff4f70`).
Before/after audits verify all installed bundle hashes/symlinks, protected
ancestors and strict signatures. No owned mount, active session, backend worker
or runner remains. The six intentional negative guardians and three archived
wrong-password sessions are preserved; boot and unrelated mounts are unchanged.
No desktop interaction, USB mutation, security-policy change or reboot occurred.

Private evidence: `targeted-cli-boundaries.json`, `targeted-cli-post-run.json`,
`targeted-cli-boundaries-spec.json` and `targeted-cli-evidence-manifest.json`.
`targeted-cli-evidence.tgz` contains **30 individually SHA-verified files**,
archive SHA-256 `26085b9ba40007a64c3f909b98ee07d3f4bf5087ed7442824e15fab32753cc83`.
Raw namespace receipts, driver/engine/CLI logs, runner metadata and frozen-package
identity are retained. Images and credentials are excluded from the archive.

The earlier package `b1219d28...` retains its XFS/Btrfs/APFS and original
filesystem-specific results under its own identity below. Those unchanged
implementations were not rerun in this targeted batch. The latest package now
has the two directly affected backing checks as well as its existing general
CLI, workspace and package-policy coverage. No additional implementation or
testing remains in the approved closing batch; the literal ext4 upstream
comparison retains the accepted constraint described below.

## ext4 pristine upstream closing controls

The strict comparator investigation requested after the CLI-only closing batch
is executed. Source `23e1eb2b6e65736fc75bc7ae5c1cfc1251ecc4ad`, run
`20261128T145747Z-b2387728`, builds gocryptfs 2.7.0 revision
`756cd453d7afe69fd2a00a7592fd2d9869a6f756` with **zero source patches and zero
module replacements**. It uses the original locked Go-FUSE dependency
`v2.12.1-0.20261018182834-2d50fff207d7`, existing Go 1.27.4, CGO disabled,
two build workers and the existing offline module cache. All 455 tracked source
entries, including symlink target bytes, and 238 Go-FUSE files match before and
after the build. `go mod verify` passes before and after; the actual binary's
module inventory contains no replacement. Pristine binary SHA-256:
`25591bbfe5736addc8fb70efeadf3cad423810c69bcc5dad706f3ba3aa09235e`.
The application, shipped engines and frozen DMG remain unchanged.

The original Go-FUSE Darwin source selects the native macFUSE mount helper,
with an osxfuse fallback; it contains no FUSE-T/FSKit transport selector. Its
unchanged executable therefore cannot provide the literal same-FSKit comparison.
The published FUSE-T vendor fork at
`37474d962a878555599c596487277ad7b1266a70` was also source-reviewed: that older
adapter does not forward a `backend=fskit` selector. It was not built or mounted,
and no default/network transport was exercised. Neither finding authorizes
inventing another transport or relabeling a patched build as pristine.

Instead, run `20261128T145941Z-9576de01`, harness
`099cd62437c75ff7485275b22c77d27173eeb48f`, supplies a pristine native
control on the same native macFUSE ext4 backing, UID/EUID501/GID20 and identical
15-operation workload. It additionally reopens the **exact ciphertext created
by the CLI's FSKit route**, preserving its existing sidecars, through pristine
upstream. The plaintext transport difference is explicit:

| Backing configuration | Installed CLI / FUSE-T FSKit | Pristine upstream / native macFUSE | Pristine follow-up on the exact CLI-created vault |
| --- | --- | --- | --- |
| Default | Empty and parent rmdir each ENOTEMPTY66; other 13 operations pass | The same two rmdir failures; other 13 operations pass | Both retained directories and a newly created empty directory return ENOTEMPTY66 |
| Fresh `noapplexattr` | All 15 operations pass | All 15 operations pass | All three directory create/remove checks pass |

Default fixture: `/private/tmp/lurker-boundary-ext4-zdfc_z23`.
Configured fixture: `/private/tmp/lurker-boundary-ext4-c8qgonti`.
Both preserve protected hashes through normal reopen. The configured case proves
deleted-name absence through both routes and the exact-vault follow-up; failed
names remain present in the default negative control. All eight directly owned
upstream engine processes exit0, and both actual backing drivers exit0 after
ordinary unmount. CLI mount/close commands also exit0. No sidecars were manually
removed or hidden. This independently demonstrates that Lurker's FSKit adapter
is **not necessary for the default-backing rmdir failure**; it does not certify
every behavior of that adapter or attribute the precise OS sidecar-creation path.

Audit run `20261128T150156Z-a2ec6e78`, source
`c2ca1669b5574548c7afc1ba1a6a23bcf73db9f3`, verifies the exact expected default
errno66/configured errno0 results, actual waits, receipt hashes, pristine inputs,
unchanged frozen bundle/signatures, empty owned mount/crypto/session inventories,
restored prerequisite alias and all six intentional negative guardians.
No runner/controller/build remains. Boot is unchanged at `1795846978.652740`;
80% memory is free/reclaimable, swap is unallocated, and APFS has 453624840 KiB
available. Unrelated mounts and the six intentional custody fixtures are preserved.
No desktop test, new privilege rule, host configuration or product change occurred.

Two original build-harness failures remain preserved: run
`20261128T145634Z-0afd2951` encountered an intentionally dangling upstream test
symlink while inventorying it; `a20a938cce` corrects inventory to hash symlink
target bytes. Run `20261128T145718Z-9fb42821` refused the already existing native
cache directory before building; `23e1eb2b6e` isolates attempts beneath their
own run IDs. Neither attempt mounted storage or is relabeled a pass.

Private closing evidence: `pristine-gocryptfs.json`,
`pristine-gocryptfs-comparison.json`, `gocryptfs-finish-audit.json`,
`gocryptfs-post-run.json` and `gocryptfs-finish-evidence-manifest.json`.
`gocryptfs-finish-evidence.tgz` contains **78 individually SHA-verified files**,
archive SHA-256
`495f0b7ac8fe4ac6672045d592b821fcfd7fc1df2b2df8ad6dd867a1673ce241`.
Original failed build receipts, raw controls, module/source inventories and
published vendor source are retained; binaries, images and password files are
excluded. No new Cargo run is needed for these Python harness/documentation
changes; the exact frozen product's workspace check and 161/0/12 still apply.

The later user-approved disposition retains the pristine native comparison as
diagnostic evidence, with its transport difference explicit. Native-only policy
alone does not satisfy or waive the literal same-FSKit upstream requirement.
That exact comparison remains unavailable with these pinned upstream inputs;
the configured CLI workflow is qualified and no new transport adapter is assigned.

## CLI-only closing validation

The literal unmodified-upstream CryFS comparison is now complete. Run
`20261128T141614Z-ca8ad6d4`, source
`a1a825134b5096475fef3ef2f9aa4eedc0d9ede5` (full source identity is also recorded
in its runner result), built CryFS 1.0.3 at upstream revision
`5d0cc36785d93e12250696a3ffc928042f2e8d61` with **zero source patches**.
All **1,487 tracked files**, including recursive submodule inputs, have identical
SHA-256 inventories before and after the build; Git's tracked diff is empty.
This includes the unchanged `Fuse.cpp`, CMake files and `IdWrapper.h` that the
older comparator had adapted.

The already-installed LLVM 19.1.7 compiler and its libc++19 headers avoid the
newer compiler/header compatibility changes. The normal external pkg-config
search path selects the same installed FUSE-T 1.2.9 runtime using a byte-identical
copy of `fuse-t.pc` named `fuse.pc`; upstream source/CMake remain untouched.
Locked Conan dependencies are reused. The executable links the native system
libc++ runtime, installed libomp and the same FUSE-T library; compiler flags,
source inventories, dependencies and actual loader paths are retained. This is
a Buran-native control, not an older-macOS compatibility or shipping claim.
Pristine upstream executable SHA-256:
`0c800df4e05c7479be3af6c612a3c7afc5f73b0e5d22e0580963ad80fc3946b2`.
The frozen application and all shipped engine bytes remain unchanged.

Run `20261128T142131Z-9e3541b6` passed the same-backing comparison:

- Corrected installed CLI: all **15 namespace/syscall operations return 0**.
- Literal pristine upstream engine: mkdir returns 0; each chmod 0755/0700/0755
  returns EIO 5. The other twelve operations return 0. Its actual log traces the
  assertion through `DirEntryList::setMode`, `FilesystemImpl::chmod`, the unchanged
  FUSE callback and `libfuse-t-1.2.9`.
- Both routes preserve protected hashes and deleted-name absence after normal
  reopen. Both direct engine children exit 0 and the actual backing driver
  exits 0 after ordinary unmount. This is an expected-negative upstream control
  paired with a successful corrected CLI, not an upstream success claim.

The final fixture is `/private/tmp/lurker-boundary-exfat-1_z3gitp`, normally
closed. The preceding run `20261128T142018Z-194dc37e` reached the same actual
outcomes and normal exits, then failed its wrapper's route-name assertion:
its explicit upstream engine had been labeled `direct-packaged-engine`.
Original failed runner/log/receipt remain preserved; commit
`1b1355d87f752fcedbc8a70d5d4363e428c644bd` (full identity in runner metadata) corrects only that diagnostic
label before the successful fresh rerun. Its normally closed earlier fixture
is `/private/tmp/lurker-boundary-exfat-95j5qq8n`.

Final run `20261128T142243Z-7ecef2bb` passes the CLI-only finish audit, checking
all frozen installed bundle hashes/symlinks, root protection, strict signatures,
unchanged earlier XFS/Btrfs/APFS/ext4/exFAT CLI receipts, the pristine comparison,
empty owned mount/crypto/session inventories and restored native prerequisite.
Earlier four-open/five-payload/refusal/recovery CLI passes remain valid under
the exact unchanged product identities. No new Cargo run is needed for these
Python-only harness/documentation changes; the frozen product's workspace
check and 161/0/12 remain recorded below. The six intentional negative guardians
still match their authenticated PID/birth/sticky-error/actual-worker-exit records.
Boot remains `1795846978.652740`.

The earlier UI authorization preflight reported denied permissions. The user
then excluded desktop testing, so no permission or security setting was changed.
The unused administrator-installed UI tool was removed in stage
`remove-unused-ui-tool` of run `20261128T142018Z-194dc37e`; its temporary source
helpers were removed in commit `5dcb55288e8110b2c4c77e462b88f973428de4e6`. No UI permission or desktop test is
required to finish the clarified scope.

Closing evidence under the same private root:
`pristine-cryfs-build.json`, `pristine-cryfs-comparison.json`,
`cli-finish-audit.json`, `cli-finish-post-run.json` and
`cli-finish-evidence-manifest.json`. The additional archive
`cli-finish-evidence.tgz` contains **76 individually SHA-verified files**,
SHA-256 `a81ed6ea0d3c49653364595db613824fd98daa342006d70f85790e8f6ed7a05e`.
It preserves the unchanged-source build/compiler/loader inventories, native
control logs, original route-label assertion and UI-tool removal. Raw images,
password files and binaries are excluded. The original evidence archives and
failed receipts below are preserved with their original identities.

## Original frozen delivery and host evidence

Branch: `host-finish-20261128-macos`.
Handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae`.
Frozen product source: `b1219d28fd90bbc26c0c20378fe27fc66efd34df`.
Original installed audit source: `12e7e3a720c2d0060f498ef6cac162e6c26ac2c8`.
CLI-only closing audit source: `984046111ecf4fc0eb92adaf13b2afc5e3538b30`.
All original-campaign product changes are ancestors of that original frozen
source. The later native-only policy batch changes directory-vault readiness
and missing-FUSE diagnostics; its separate product and package identities are
recorded above. The GUI fixture-retention change affects tests only.
No merge to main, push, public signing or publication was performed.

## Filesystem handback

| Filesystem | Already done (reused historical scope) | Work completed in this run | Still remaining |
| --- | --- | --- | --- |
| ext4 | Recorded encrypted image/directory payload and inner-filesystem namespace/deletion/reopen | **EXT4-GOCRYPTFS-RMDIR completed under the user-accepted comparator constraint:** pristine original-dependency upstream reproduces default ENOTEMPTY independently and on the exact FSKit-created ciphertext; fresh `noapplexattr` passes CLI/pristine namespace and normal reopens | Literal pristine upstream on FSKit was not performed: pinned upstream lacks that transport. The native macFUSE comparison is the accepted disposition, not equivalent transport evidence. Existing sidecars are preserved; xattr/resource-fork workloads and immediate recursive ciphertext-fixture deletion remain outside the demonstrated boundary |
| Btrfs | Older native formatter/RW and compile/refusal controls under their original artifacts | **BTRFS-GUARDIAN, BTRFS-PRODUCT, BTRFS-QUALIFICATION done:** public native service/caller and terminal exit, released-library real mounts, sticky-error/custody controls, core/registry/fencing and actual encrypted VeraCrypt regular-file provider, exact installed CLI workflows, with prior helper/callback integration evidence | None assigned under the user’s CLI-only scope. Mapped/Apple/physical/read-only providers are refused by this route; no reboot result is claimed |
| XFS | Older native formatter/RW and compile/refusal controls under their original artifacts | **MAC-XFS-SERVICE, MAC-XFS-NATIVE-PILOT, MAC-XFS-CORE-CREATE, MAC-XFS-INSTALLED done:** corresponding native service/real-library pilot/provider/core/owned-close and exact installed CLI/lifecycle/refusal/recovery qualification | None assigned under the user’s CLI-only scope. Same provider boundary; external administrator-controlled prerequisites remain required |
| APFS | Six recorded native/directory payload lifecycles and deletion/reopen checks | **APFS-MOUNT-PRIVACY done:** native owners-on/off controls, narrow hdiutil/diskutil owners-on correction, actual foreign denial with public positive control, mounted deletion and exact installed three-cycle payload regression plus GUI callbacks | None assigned. Existing UID99 metadata is preserved rather than silently chowned |
| exFAT | Recorded encrypted image/directory/frontend payload and reopen workflows | **CRYFS-EXFAT-EIO done:** independently separated mkdir success from chmod EIO, literal pristine upstream comparator (closing batch), Darwin adapter mode-type normalization and corrected exact packaged CLI/direct namespace/reopen regression | None assigned. Claim is the recorded macFUSE ciphertext backing + local FUSE-T FSKit plaintext route |

## Exact delivery and changes

The original frozen DMG is retained privately as
`Lurker-0.1.0-macos-arm64-b1219d28fd90.dmg` under the evidence root below.
SHA-256: `bcad35034a8040eb149b12c4a6d41cbff21948920556f375f614acadff63ecba`.
Its exact app was extracted/copied and installed at
`/usr/local/libexec/lurker-qualification/host-finish-20261128-b1219d28fd90/Lurker.app`.
Every file and symlink was compared before/after installation; all ancestors and
installed executables are administrator protected. All 24 Mach-O images have a
resolved audited dependency closure. Deep strict ad-hoc signatures passed before
and after installed tests. This is a developer qualification artifact, not a
notarized/public release.

| Shipped component | SHA-256 |
| --- | --- |
| CLI | `bbd09481b3522b8965accb11f513c33e44ec83a35839ca2b435e17de35a00997` |
| helper | `87020b993612cea8352f33a44ed70b4757b2d41d7ec3008952b16343dcf8a40c` |
| desktop | `3663765767ae936a12fc6e1d800e777fdde0b86c4c10181c4ffe5b4514ce4aa0` |
| VeraCrypt | `e0646095fd9b45d1066b811f5962ddde217aac2c3d71ab635f2b325a49bfa6aa` |
| gocryptfs | `9ca51dcf238cb7da7c78f4a6843852a398f9ea16d21879f2dac8da9df4607fb4` |
| CryFS | `d124a2e0f02221fb2da9d356f29e27064e19a7cb6b91936c8b80ffdfd9551a61` |
| Cryptomator launcher | `f86d46481e24acc90ad40dddd42d72a6fee637c73bc08f15f105412bc47a7665` |

`frozen-package.json` contains the complete bundle inventory, runtime/library
hashes, external dependency hashes, Rust/UI source inputs, helper capabilities
and native prerequisite identities. Raw pre-packaging engine hashes differ from
relocated/signed shipped hashes; they are recorded separately in the earlier
execution record and the collected provenance manifests.

The separately installed native prerequisite is
`/usr/local/libexec/lurker-filesystems/host-finish-20261128-a0c2b7e5e5e8`,
selected through the root-protected `native-guardian-v2` symlink.
Driver SHA-256:
`30da7fe3252270ee6c8d7c89cd08dd4eb5a9b80c7b1a1253bdcd0c5d58fe16f8`.
Unchanged released eligible LKL archive SHA-256:
`393adeda69a338c8085c68c5178337c27f67c6ba99d0f8db454be0b3827314cd`.
The frozen audit matched every driver header/patch input to its build manifest.
Formatters, drivers and FUSE remain external; no new encryption engine or
filesystem implementation was bundled. No common `native/lkl` file was edited.

Ready source commits are cumulative on this branch; inspect the specific named
changes and their required predecessor contracts before integration:

| Change / tags | Full commit | Decisive validation |
| --- | --- | --- |
| APFS owners-on integration / APFS-MOUNT-PRIVACY | `0003a940774b9a194950a483bcb96b01e13812ee` | Native five-policy controls and final installed APFS regression |
| CryFS Darwin chmod type normalization / CRYFS-EXFAT-EIO | `49976fbdf234836110db95d2e0195d7137f14c1d` | Matched comparator/fixed controls and final exFAT cells |
| Native service and new-root integration / guardian and service tags | `13c0a4db76c008f0a21719c91a7180b186e8864d` | Real native XFS/Btrfs pilot, 576 checks/13 cases, protected final driver |
| Public component-bound native caller | `22af470971a656112e308b092dd0960c1dadaa75` | Protected caller/driver contract and owned worker/service waits |
| Core native VeraCrypt provider/session integration | `179bd2577d92a371efbe3b1b48e29074bee3711d` | Supporting correction 856e00e; workspace and installed four-open controls |
| Darwin opaque FSID / native dispatch correction | `856e00e77123a90ceced610d0a8a8a806cf09e8b` | Actual encrypted product/Create/lifecycle controls |
| Native desktop file-container selection | `e786d6eb563da8359881985355cfd9a5acf7b4b3` | Rendered material form and actual helper callbacks |
| Darwin helper/caller capability fence | `34c3389a547289c01650ecd6ff783cc295615bfc` | FreeBSD owner agreement, supporting ef580d3, workspace 161/0/12 |
| Optional normally closed GUI evidence retention (test only) | `33173750909cc1beb15290acd24f9f74c6847a02` | Desktop 44/0/1, source-equivalence patch and final backing cells |
| Final installed receipt/resource audit | `a3daeef84d90b3850526ecf8c0ab5f27d3c02cbf` | Final audit job 20261128T094804Z-2a6b6754 |
| Reconcile native-route policy documentation | `12e7e3a720c2d0060f498ef6cac162e6c26ac2c8` | Documentation diff/reference review |

The shared FreeBSD behavior owner approved the exact Darwin-only additive
core/helper/desktop fence hunks at `2026-11-28T08:46:21.767359+00:00` in its
coordination record. No BSD/Linux admission behavior was changed.

## Original frozen package validation and evidence

All engineering execution was remote on `adjutant@buran`, UID/EUID501/GID20:
Darwin 27.2.0 arm64, macOS 27.2.1/26B131, Xcode 27.2, Rust/Cargo 1.100.0 and
managed uv Python 3.15.2. macFUSE 5.5.0 provides native backing/inner mounts;
directory plaintext uses local FUSE-T FSKit 1.2.9, not its SMB transport.
OpenJDK 27.0.1.1/Maven 3.10.2 refreshed only the already-required Java wrapper and
private runtime. Toolchain, engine pins, patch hashes and invocation argv are in
the collected manifests/logs. At most two Cargo workers were used. Existing
qualified released-library/tool caches were reused. Softwareupdate reported no
new update; no reboot-dependent maintenance was performed or remains queued.

| Run | Exact outcome |
| --- | --- |
| `20261128T090317Z-340785cf` | Verified package inputs restored; current Java wrapper **16 tests, 0 failures/errors/skipped**, with reports preserved |
| `20261128T090535Z-d18d74db` | Frozen source workspace check; **161 passed, 0 failed, 12 ignored**; Python package/backend/native-builder policy suites **18+1+11 passed**; release DMG build and protected installation/dependency/signature audit |
| `20261128T091436Z-f657ddd0` | XFS, Btrfs, APFS installed cells and four native desktop callback cases passed. Whole run remains **failed** at later ext4 disposable recursive teardown; no relabeling |
| `20261128T094559Z-2c5355ed` | Native-observed normal close of third retained backing; desktop **44 passed, 0 failed, 1 ignored**; separate protected test artifact prepared from source-verified inputs |
| `20261128T094655Z-dbc9c48c` | Final ext4/noapplexattr and exFAT/CryFS cells both passed: **15/15 errno0 operations through each of CLI/direct routes**, protected hashes/deleted absence after reopen, actual direct workers and backing daemons exit 0, real GUI callbacks and five payload hashes |
| `20261128T094804Z-2a6b6754` | **Passed installed receipt and resource audit**; validates every namespace errno rather than treating diagnostic completion as success; frozen app unchanged/signatures valid; six intentional negative guardians accounted |

XFS and Btrfs each passed actual encrypted Create, write/sync, four normal opens
(write, append/new fifth file, verify, extra reopen), reviewed 11-action namespace
and protected data/metadata, wrong credentials/no-overwrite/duplicate/hardlink
alias refusal, actual encrypted-provider competing flock refusal, old-helper
session refusal, busy cwd consumer close failure/recovery, component-identity
failure/recovery, and missing external prerequisite refusal before password or
allocation. Existing sessions close using their recorded protected versioned
component after the discovery alias is temporarily unavailable; the alias was
restored. Real native identities were checked throughout. Fresh roots are caller
owned 0700; no test chmod manufactured a pass. Foreign-user public-ancestor read
succeeded and mount admission was denied with actual Darwin nobody credentials;
this is mount admission privacy, not a selective inner-file ACL claim.

APFS passed owners enabled, actual private 0600 read / 0700 write denial with
searchable ancestors and foreign public positive controls, deletion absence and
three normal payload cycles. The exact shipped release desktop displayed a native
winit window confirmed by WindowServer child PID. Separate same-source test
executables invoked actual UI callbacks through the shipped helper/engines for
XFS, Btrfs, Apple/APFS and refreshed Cryptomator. Final backing GUI cases added
ext4/gocryptfs and exFAT/CryFS. The app never invokes the CLI for those callbacks.
Four native material-form snapshots at 100%/120%, top/bottom scroll positions,
were visually reviewed: controls/hints fit, no horizontal overflow, full
credentials/Create reachable. See `ui-snapshots/review.json` and its four PNGs.

Five final payload SHA-256 values:

| File | SHA-256 |
| --- | --- |
| bitcoin.pdf | `b1674191a88ec5cdd733e4240a81803105dc412d6c6708d53ab94fc248f4f553` |
| ethereum.pdf | `d67c009c5d5a0542c8288aee3c4d470b3e2dbe6e664f72f00011543608477fa9` |
| transformer.pdf | `bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697` |
| page.txt | `2598be762cc3763d5f1b2d2ae944f3a5a30712b4878beacb365c5b903074490a` |
| second.txt | `86439bc0761646c5ed65902279dd551d892c1f038a76974783fd66b814e0f677` |

Private evidence root on the shared workstation:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/macos/`.

- `frozen-package.json`, the one DMG, `installed-audit.json`,
  `retained-gui-test-harness.json`, final recipes and `final-post-run-inventory.json`.
- `final-installed-evidence.tgz`: **220 individually SHA-verified files**,
  archive SHA-256 `5c7135087baf73bd9d4806f165ee71b5a77e03c57b54abddf86d29de4ca722b4`;
  index `final-installed-evidence-manifest.json`. Includes final CLI/direct/GUI
  receipts/logs, original teardown failures and actual native exit proofs,
  source/job/toolchain/bundle/backend manifests and Java reports. Ciphertext/raw
  images and synthetic-password files were excluded from this archive.
- `native-core-and-signal-evidence.tgz`: 107 files, SHA-256
  `6889fea3015e6ed2343b357f8539f4cef7d7cc7df230be6d4df1ada72d7f42d2`,
  with its manifest; real provider/lifecycle/signal controls and retained faults.
- Earlier `installed-and-encrypted-pilot-logs.tgz`, native pilot/policy/comparator
  receipts and manifests retain their original identities. Earlier evidence is
  not silently upgraded to the frozen package.

Remote runner metadata/logs remain under
`/var/folders/v4/ygpb7xgn3vd_p18mtk1ggmfr0000gn/T/lurker-matrix-501/runs/RUN_ID-macos/`.
Decisive final receipt paths and their hashes are enumerated in
`installed-audit.json`; its final product fixtures are
`lurker-native-product-x3nm41oa` (XFS), `lurker-native-product-6pk0eeje` (Btrfs),
`lurker-apfs-product-8h19_ni3`, `lurker-boundary-ext4-96c9d_1l` and
`lurker-boundary-exfat-5sdl7u79`, all beneath `/private/tmp` and normally closed.
The completed backing GUI encrypted artifacts remain inside those last two raw
images as explicitly recorded evidence.

## Bounded findings and retained failures

ext4: the direct pinned gocryptfs application code reproduces the original
empty plaintext Rmdir failure on the same default macFUSE ciphertext backing.
Raw enumeration identifies `._gocryptfs.diriv`, violating upstream Rmdir's
only-IV-directory expectation. Fresh backing `noapplexattr` is a documented
configuration disposition and passes byte/namespace workloads; it is not a
migration, resource-fork/xattr certification, hidden-AppleDouble workaround or
blanket deletion policy. Existing sidecars are never removed. Source controls
and the native mount-option reference are recorded below and in
`native/macos/fuse-ext2-macfuse.md`.

CryFS: the original comparator retains necessary pinned Darwin compiler/FUSE-T transport
compatibility, explicitly excluding the Lurker chmod/durability/publication
repairs; it is not called an all-files-pristine build. It establishes mkdir 0 and
chmod EIO when FSKit passes permissions-only mode bits into the pinned upstream
type assertion. The narrow Darwin adapter restores missing type bits from lstat;
matched fixed and final packaged cases pass. The CLI-only closing batch adds
the literal source-pristine control described above. No crypto profile changed.

Three final GUI attempts passed all payload/normal-close checks but failed
immediate recursive deletion of the disposable ciphertext fixture:
`20261128T091436Z-f657ddd0` / `lurker-boundary-ext4-x61hjymq`,
`20261128T093556Z-8c367dbd` / `lurker-boundary-ext4-dxdvl8zd`, and
`20261128T094421Z-cf050430` / `lurker-boundary-ext4-g1v822k1`.
Both Rust recursive removal (including three 100ms attempts) and immediate native
`rm -r` can leave an empty parent with ENOTEMPTY. Later ordinary empty removal
succeeded; FD-relative/absolute empty-rmdir controls all returned 0. The exact
native recursive-removal mechanism is **not attributed**, and no immediate
recursive ciphertext-tree deletion capability is claimed. This is separate
from the assigned plaintext Rmdir operation, which passes first try in the
final 15-operation workloads. No repair, hidden-sidecar option or forced unmount
was used. All three backing closes have bound PID/birth/native-event actual
exit 0 proofs, not disappearance inference; originals remain failed.

Final test commit 3317375 adds an explicit optional retention flag, consistent
with the CLI harness's normally closed evidence policy. All frozen Rust/UI inputs
were compared: only the cfg(test) teardown hunk differs, proven by applying the
committed patch to the hash-verified frozen original. Patch SHA-256:
`681e1ac57fb6d59255a0123b8627c43a19c8e8e8ca3514a67e65f65cbb26d0ba`.
Final separate callback test binary SHA-256:
`6c1e37d2ec3e0fd4d8bf0e3af65fd5c5ebf797b08240582314e4eee899f1987b`.
Shipped release binaries and DMG were not rebuilt or modified for these tests.
Earlier source/UI test failures, Java preparation failures and native negative
fixtures remain in the historical record and original receipts.

## Final resource disposition and limits

The post-run inventory confirms no active runner/controller/build job, owned
mount, mapped crypto view, hdiutil image, core/folder session or held prerequisite
alias. Only the six intentional negative raw guardian services remain. Each has
an authenticated live state 5/sticky error, actual owned worker exit 1, no mount,
no outer crypto and retained source/status/flock custody:

| Fixture under `/private/tmp` | Service PID / birth | Reaped worker | Sticky errno |
| --- | --- | --- | --- |
| `lgp-xfs-fuiky95g` | 13974 / 1795852518:261646 | 13976, exit1 | 1 |
| `lgp-xfs-87hl4q8z` | 14103 / 1795852660:358631 | 14105, exit1 | 1 |
| `lgp-btrfs-0n3mp5hq` | 14274 / 1795852767:99302 | 14276, exit1 | 66 |
| `lgp-btrfs-c7ba41ky` | 14421 / 1795852956:523027 | 14423, exit1 | 70 |
| `lgp-xfs-3d66bhoy` | 20250 / 1795855633:560778 | 20252, exit1 | 5 |
| `lgp-btrfs-es7y18cl` | 20281 / 1795855635:436490 | 20283, exit1 | 5 |

Owner remains `macos-host-finish-20261128-root`. Next action for these intentional
failures is preservation; any later explicitly requested recovery must revalidate
boot/PID birth/source/status identities and must never be called normal-close
success. Closed successful/failed fixtures, exact protected app/test prefixes,
raw evidence and valid build caches are retained and inventoried. No forceful
cleanup is pending. Only this instance's coordination claim is released after
the report commit; native runner locks were already absent.

Final APFS free space is 455314936 KiB (about 434 GiB); system memory reports 79%
free/reclaimable, 16 GiB total, no allocated swap. Unrelated `/Volumes/LFBACKING`
USB and developer resources are preserved. No authorization/hook/sudoers or boot
policy was added. Buran boot remains `1795846978.652740`.

XFS/Btrfs admission remains regular writable VeraCrypt file containers only,
with minimum 513 MiB/2049 MiB respectively and the documented fixed create profiles.
Apple/mapped/physical/read-only providers are refused rather than silently routed
to a VM/SSHFS transport. Ordinary opens preserve existing metadata; only explicit
fresh roots are initialized, including the native Btrfs converter's protected
read-only `image/ntfs.img` shape. No general filesystem/ACL/xattr certification,
USB/device campaign, broader backend matrix or public release is claimed.
No assigned operation needed deep-memory inspection or kernel injection/debugging;
there is no queued final-stage work. Extra normal reopens were used; Buran reboot
remains deliberately unexercised and prohibited.

## Earlier execution record (historical checkpoints)

The following checkpoints preserve original failures, intermediate artifacts and
then-pending work. Their pending statements are superseded by the completed
handback above; they are not current outstanding tasks.

## Initial inventory

Read-only SSH on 2026-11-28 confirms Darwin 27.2.0 arm64, macOS 27.2.1/26B131,
16 GiB RAM, no allocated swap, approximately 458 GiB free on the shared APFS
root/data/tmp/cache storage. Rust 1.100.0, managed uv Python 3.15 and Xcode 27.2
are present. Boot epoch is now `1795846978`, different from historical receipts;
the previous `/tmp` jobs and fixtures are absent. No Lurker/guardian/engine/Cargo
worker was observed. This run did not reboot Buran and will never do so.

All 240 files of the root-owned installed `025f558499695a9962ff9754ee9663c0ba7bc95e`
qualification app match the recorded manifest. Historical storage results retain
their original source, artifact and boot identities. The unrelated physical
`LFBACKING` exFAT mount at `/Volumes/LFBACKING` is preserved; no USB writes are
assigned. The shared host claim is `coordination/claims/macos`; remote operations
will also use the existing runner's host lock.

Private evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/macos/`.
Initial read-only observations are `preflight/initial-ssh.txt`, `paths.txt`,
`artifact-inventory.txt` and `native-mount-policy.txt`. The first observation's
exit 1 came from an optional absent `/tmp` listing after successful reads.

## Task-to-case ledger

| Tag | Backend / filesystem role / source | Frontend, caller, prerequisite | Required next evidence |
| --- | --- | --- | --- |
| APFS-MOUNT-PRIVACY | Apple image and native APFS encryption, inner APFS, disposable container | CLI/helper, UID501 vs nobody, native hdiutil/diskutil | Native owners-off/on control; narrow policy fix if confirmed; packaged denial, deletion and normal reopens |
| EXT4-GOCRYPTFS-RMDIR | gocryptfs, ext4 ciphertext backing, regular image | CLI and equivalent pinned direct upstream, UID501, ext4/macFUSE and plaintext FUSE-T FSKit 1.2.9 | Attribute exact rmdir; supported namespace/normal close/reopen/absence; no blanket sidecar deletion |
| CRYFS-EXFAT-EIO | CryFS, exFAT ciphertext backing, regular image | CLI and equivalent pinned direct upstream, UID501, Free exFAT/macFUSE and plaintext FUSE-T FSKit | Separate mkdir/chmod calls and exact errno; disposition and namespace/normal reopens |
| BTRFS-GUARDIAN / MAC-XFS-SERVICE | Native guardian, Btrfs/XFS inner regular-file pilot | Login-user service/caller, released eligible LKL and macFUSE | Bootstrap, valid BIND, owned-worker wait, checked RETIRE reply and service exit; common owner agreement requested |
| MAC-XFS-NATIVE-PILOT | Native XFS inner regular-file pilot | Exact guardian/library, UID501, native mount identity | Real initialization, RW/drain/sticky fault and custody controls |
| BTRFS-PRODUCT / MAC-XFS-CORE-CREATE | VeraCrypt decrypted-file provider, Btrfs/XFS inner container | Core Session/Registry/helper fencing, trusted tools | Actual encrypted Create/open/close/recovery, fresh root ownership; mapped providers remain unadmitted without separate proof; remove reachable VM fallback |
| BTRFS-QUALIFICATION / MAC-XFS-INSTALLED | Same encrypted product routes | Exact frozen CLI/helper/desktop from DMG and external tools | Payload five hashes, namespace/permissions/refusals/recovery and extra reopen, package hashes/dependencies/trust/callbacks |

## Filesystem checkpoint

- **APFS — Already done:** historical six payload lifecycles and native deletion.
  **Work completed in this run:** five native policy controls, both mount-policy
  corrections and affected workspace check/tests. **Still remaining:** exact
  frozen-package CLI/helper/desktop denial, deletion and payload/reopen regression.
- **ext4 — Already done:** historical image/directory payload and inner namespace.
  **Work completed in this run:** direct pinned-engine/product reproduction,
  documented backing xattr configuration control, namespace and normal reopen.
  **Still remaining:** final candidate regression and bounded configuration
  disposition in the delivered package; existing sidecars remain untouched.
- **exFAT — Already done:** historical payload/frontend/inner namespace flows.
  **Work completed in this run:** attributed chmod EIO, matched pinned comparator,
  adapter correction, fifteen corrected namespace operations and normal reopen.
  **Still remaining:** final packaged CLI/helper/desktop regression and delivery.
- **Btrfs — Already done:** older formatter/RW and compile/refusal controls.
  **Work completed in this run:** protected public service/caller, real released-
  library and actual VeraCrypt regular-provider integration, native core sessions,
  legacy-session fencing, fresh-root ownership, helper capability fence, encrypted
  development CLI five-payload/namespace/busy/refusal/recovery and real-worker
  signal/custody controls. **Still remaining:** frozen installed package/frontend
  qualification. No common `native/lkl` files were edited.
- **XFS — Already done:** older formatter/RW and compile/refusal controls.
  **Work completed in this run:** the corresponding public service/terminal exit,
  protected native prerequisites, actual encrypted provider/core integration,
  helper fence, encrypted development CLI lifecycle/namespace/permission/refusal/
  recovery and real-worker sticky signal-error/custody controls.
  **Still remaining:** frozen installed package/frontend qualification.

No task is complete yet. No support rating is changed. All engineering execution
is remote. Native controls are separate from installed-product qualification.
Deep-memory inspection and kernel injection/debugging are not currently needed;
ordinary service/fault/namespace checks remain in the normal sequence.

Native policy attempt 1: source `d68d05b183b9ab339f85622dc0284fe7ddf03947`,
run `20261128T072822Z-2eef2895`. Maintenance query completed. The control created
and attached its encrypted disposable APFS image, then stopped at a harness
`KeyError('ReadOnlyVolume')`: this diskutil plist reports `WritableVolume` and
`WritableMedia`. No permission result was reached. Raw receipt:
`apfs-policy-attempt1.json`; retained fixture:
`/private/tmp/lurker-apfs-policy-zoa9yw2u`. Next serialized run will normally
detach that exact known fixture before the corrected control; no force cleanup.

Attempt 2 (`20261128T072931Z-e71e804d`) normally detached attempt 1 and
reproduced owners-off foreign read/write. Reattaching with owners enabled changed
the mount flags and `GlobalPermissionsEnabled`, but files created under noowners
still appeared owned by each querying UID (foreign stat reports nobody; caller
stat reports 501). This is consistent with Darwin's documented UID99 semantics;
changing a mount policy must not rewrite existing ownership. The next control
creates files with owners enabled before comparing off/on and diskutil mounts.
Attempt 2's fixture remains `/private/tmp/lurker-apfs-policy-qavgpmx9` pending
normal detach. Raw receipt and inspection are `apfs-policy-attempt2.json` and
`preflight/apfs-owners-inspection.txt`. Neither attempt is a product pass.

Attempt 3 (`20261128T073056Z-b8835c63`, source
`56506f980f2` abbreviated; full source in runner manifest) normally detached
attempt 2 and passed five native policy probes: on/off/on/diskutil-on/on. All
caller reads, deleted-name absence and unchanged protected hashes passed across
normal detach/reopen. Actual nobody credentials, public positive controls and
private read/write denials passed with owners enabled and searchable ancestors;
the same files were accessible with owners disabled. No mounted-root chmod was
used. Fixture `/private/tmp/lurker-apfs-policy-41prup66` is normally detached.
This demonstrates the narrow userspace correction, now applied to both native
mount entry points. Workspace and packaged-product checks remain pending.

Namespace attempt 1 (`20261128T073417Z-44d822c5`) stopped after product mount
because it referenced a historical harness-overlay API absent from current
tracked source. Its exact mount closed normally in attempt 2; actual historical
driver exit code is not recovered or claimed. Attempt 2
(`20261128T073458Z-f93e2536`, `5293b0cbac` abbreviated) completed both product and
direct pinned packaged gocryptfs controls on fresh ext4/macFUSE backing, with
plaintext FUSE-T FSKit. Both returned ENOTEMPTY66 at `rmdir-empty` and
`rmdir-parent`; the other eleven recorded operations passed, protected bytes
survived normal close/reopen, and both direct workers and backing driver exited
0. Ciphertext listings include `._gocryptfs.diriv` inside those nominally empty
directories; this is still correlation pending a bounded configuration control.
No sidecars were deleted. Receipts are `lurker-boundary-ext4-kh50u0eh.json` and
`namespace-attempt1.txt`. The separate exFAT stage stopped before creating a mount
because current hdiutil rejects `-format` without a source; its next attempt uses
the native default writable image format and retains that formatter identity.

Documented macFUSE `noapplexattr` is a bounded configuration control for fresh
backings, denying `com.apple.*` attributes rather than removing stored metadata.
`noappledouble` would hide existing entries and is not used. Primary reference:
https://github.com/macfuse/macfuse/wiki/Mount-Options
The pinned upstream gocryptfs Rmdir implementation is independently available at
https://raw.githubusercontent.com/rfjakob/gocryptfs/756cd453d7afe69fd2a00a7592fd2d9869a6f756/internal/fusefrontend/node_dir_ops.go
Direct packaged-engine controls retain their transport/storage patches and are
not relabeled as an unmodified CryFS upstream comparison.

## Validated milestones and exact identities

APFS correction is `0003a940774b9a194950a483bcb96b01e13812ee`.
Native policy source is `56506f980f41ea34058c8fe6c68c18a7c39eaa66`.
Workspace run `20261128T073936Z-8758bb78` checked source
`49976fbdf234836110db95d2e0195d7137f14c1d`: `cargo check --workspace` and
`cargo test --workspace` passed **159 passed, 0 failed, 12 ignored**. Later Rust
Btrfs fencing needs a new workspace pass. That run's subsequent comparator
staging failed on a missing imported `macos_backend` module. The compiled cache
was preserved and reused after correcting the import path.

The CryFS correction is also in `49976fbdf234836110db95d2e0195d7137f14c1d`.
Run `20261128T074615Z-8c4de1b8`, source
`7388c8da88ebcfee760a505b590ac990c4ff864a`, built these exact artifacts:

- Comparator `c86ffaa2e216adf070f602d4833c37ef2ccd78a8250546d5aa8c40718558b4fa`:
  pinned CryFS with existing Darwin compiler/FUSE-T compatibility only. No
  Lurker durability, exclusive-publication or chmod repair. This is not a
  pristine all-files-unmodified build; the necessary compatibility is explicit.
- Corrected engine
  `1c79a33b3dc4774f9cef22ce600284799ddd0ebd42caf7a22981678aee736ffd`:
  normal product patches plus FSKit chmod normalization. Only CryFS was rebuilt.

Matched run `20261128T074945Z-f9ce688a` reproduces chmod EIO with the comparator
at `/private/tmp/lurker-boundary-exfat-4v80l8jk`. The corrected engine at
`/private/tmp/lurker-boundary-exfat-7s0tagyv` passes fifteen recorded operations,
protected-byte verification and deleted-name absence after normal reopen.
All four direct engine processes and both backing drivers exit 0. The
comparator's reopened directory enumeration is not promoted to a product pass.
Manifests are `upstream-cryfs-manifest.json` and `fixed-cryfs-manifest.json`;
raw receipts are the corresponding `lurker-boundary-exfat-*.json` files.

ext4's default failure is independently reproduced through both product and
direct routes in `lurker-boundary-ext4-kh50u0eh.json`. The fresh backing
`noapplexattr` configuration passes the same thirteen namespace operations
through both routes in `lurker-boundary-ext4-6to4y42b-result.json`, with unchanged
protected hashes on normal reopen and direct workers/backing exit 0. Pinned
gocryptfs application code is unchanged; its qualified Go-FUSE FSKit transport
patch remains. The default backing configuration still fails this workload;
the mount option does not repair stored sidecars.

### Guardian/service and real released-library pilots

Common wire/runtime bytes are unchanged. Darwin terminal policy was introduced
in `37289ca` and corrected/tested at
`7388c8da88ebcfee760a505b590ac990c4ff864a`. Native run
`20261128T074615Z-8c4de1b8` reports **570 assertions across thirteen cases**,
including bound terminal reply plus native service exit0 for parent and sibling
callers, and withheld success after an error from an actually closed status FD.
Six original faults use labeled fixture recovery; the additional terminal-close
failure happens after storage release and is not successful retirement. The
first strict compile attempt (`20261128T074544Z-8c3df05e`) required the recorded
Darwin wait-macro lvalue correction. Raw output: `guardian-service-control.log`.

The released library remains exactly
`393adeda69a338c8085c68c5178337c27f67c6ba99d0f8db454be0b3827314cd`.
It was restored with 128 matching headers, released profile and provenance
`38b810250fa3c97aff35c9314fa5280c461ac5a545603baf9c1ad7466b9ecc2f`,
rather than rebuilt or patched. The 370-file restore archive is
`85dd23c07fd8c67ed1cc14735b1ac9c9a52209a9fc3b1a9057031c40f65d0046`;
see `released-library-inputs.manifest.json`, `released-library-restore.txt` and
`formatter-restore.json` for the exact native prerequisite restore.

- **XFS pilot:** run `20261128T075920Z-6a208008`, source
  `944c45b52e4078eb4f0e37f36ec3bae798105ccd`, fixture
  `/private/tmp/lgp-xfs-pzolet1q`. Two actual native macFUSE opens pass valid
  BIND, library initialization, FSID/source/component binding, UID501 root
  initialization, write/fsync/rename/rmdir, normal native unmount, live checked
  release with actual worker exit0, terminal reply/service exit0 and reopen.
- **Btrfs pilot:** run `20261128T080315Z-75763e5e`, source
  `13c0a4db76c008f0a21719c91a7180b186e8864d`, fixture
  `/private/tmp/lgp-btrfs-jtq2kbk9`, driver
  `97f5c390d012356fcf59615d21cfcbd9de80c8e1173cae82f02c2c4a804d6caa`.
  The same two-cycle regular-file control passes. Fresh initialization preserves
  the native converter's exact read-only `image/ntfs.img` shape and checked
  extent, then changes only the new root's owner/group/mode. Existing upstream
  open/stat/getdents syscalls establish the shape and actual EROFS. No ioctl,
  kernel ABI or filesystem implementation was added.

Both preserve canary SHA-256
`0f7d16d0b149843f5acd61821163b8cb93071a9923744636955b0d90011cda81`
and deleted-name absence. CLOSE while mounted withholds release; this is not a
consumer-busy native-unmount test. Full logs/receipts are in
`passed-native-pilot-logs.tgz` and the two `lgp-*.json` receipts. These are native
regular-file canary controls, not five-payload encrypted Create, installed
product, mapped-provider, permission-matrix or final fault qualification. LKL's
checked halt emits its own internal reboot message; Buran's boot is unchanged.

New Btrfs sessions refuse the legacy VM/network path in
`586055f94da4727edb8900b57e47e2039cdce6a2`; existing owned legacy close code is
preserved. Native core integration remains pending.

### Retained failures and resource custody

XFS attempts 1/2 refused new-root group assumptions. Offline inode decoding
confirmed the formatter's actual stored group; new-root initialization now sets
the caller group explicitly. Btrfs attempt 1 refused the converter's retained
metadata; attempt 2 refused an overstrict metadata-length assumption. The exact
shape/extent checks subsequently passed without changing or deleting any prior
fixture. Failed source revisions and all logs remain under their own run IDs.

Fresh `native-pilot-inventory.json` verifies these live negative guardians, each
with its exact worker actually reaped at exit1 and no mounted filesystem:

| Fixture under `/private/tmp` | Guardian PID | Birth seconds:microseconds | Live error |
| --- | ---: | --- | ---: |
| `lgp-xfs-fuiky95g` | 13974 | 1795852518:261646 | EPERM1 |
| `lgp-xfs-87hl4q8z` | 14103 | 1795852660:358631 | EPERM1 |
| `lgp-btrfs-0n3mp5hq` | 14274 | 1795852767:99302 | ENOTEMPTY66 |
| `lgp-btrfs-c7ba41ky` | 14421 | 1795852956:523027 | ESTALE70 |

They intentionally retain source/status custody as negative discovery services,
with no outer crypto. Owner: this macOS host-finish session. Preserve their raw
source/status/logs. Any later explicit fixture recovery must stay separate from
normal-close success and revalidate PID/birth/boot. Successful pilot services and
workers were normally reaped, with no remaining mounts/sockets. The runner lock
is absent and no build job remains. Unrelated physical/developer mounts are
preserved. Buran boot remains `1795846978.652740`; softwareupdate reports no new
software. No Buran reboot/shutdown, USB write, boot-policy change, kernel
injection or deep-memory inspection occurred.

## Protected component, real encrypted provider and core milestones

Run `20261128T081734Z-4ca569b9`, source
`a0c2b7e5e5e8fa14eef8c20831991a58ffd5cb97`, passes the native service controls
(576 reported checks, 13 cases), protected administrator installation, and both
real XFS/Btrfs regular-file pilots through the public component-bound caller.
The installed prerequisite is
`/usr/local/libexec/lurker-filesystems/host-finish-20261128-a0c2b7e5e5e8`;
driver SHA-256 `30da7fe3252270ee6c8d7c89cd08dd4eb5a9b80c7b1a1253bdcd0c5d58fe16f8`.
It and every resolved ancestor are root-owned and deny group/other writes.
The same root-owned binary beneath `/private/tmp/lgs-unsafe-iok5a0dm` is refused
before worker creation. Only native OS install/copy/signing tools run elevated;
all drivers, formatters, engines and product tests run as UID/EUID501.

Run `20261128T081922Z-38801ab1`, harness
`a1a132f0ffbc9b5da584fc430f128e85881496ce`, passes actual VeraCrypt decrypted-file
provider pilots for XFS (`lgp-xfs-5sb6qwar`) and Btrfs (`lgp-btrfs-1vnyzxt5`).
The exact baseline engine is
`e0646095fd9b45d1066b811f5962ddde217aac2c3d71ab635f2b325a49bfa6aa`.
Each uses a fresh encrypted file, native formatter, checked private regular
`volume.dmg` identity/geometry, correlated normal native-device detach, actual
macFUSE BIND/READY/FSID, RW canary and namespace operations, normal unmount,
checked worker drain/flush/exit0, outer crypto close, terminal guardian exit0,
and a second authenticated open. Provider inode/device identities are captured
anew on each crypto open. No mapped/Apple/physical provider is admitted by this
proof. Raw receipts and service logs are in
`installed-and-encrypted-pilot-logs.tgz` under this report's evidence root.

Core integration `179bd2577d` plus correction `856e00e77123a90ceced610d0a8a8a806cf09e8b`
adds native Session kinds that legacy helpers cannot decode, a protected
external-prerequisite capability check, exact component/source/status/boot/
process/native binding correlation, and checked public close/retire calls.
Persisted frames remain discovery/identity only; each release uses a fresh
live authenticated reply. Interrupted outer-close recovery still requires live
clean storage release. Fresh native formatting copies blank metadata only,
initializes the new root through the guardian, and normally closes before
publishing ciphertext. Existing metadata is preserved on ordinary open.
New native routes never select VM/SSHFS; legacy close code is retained.
Read-only and mapped/Apple providers remain explicitly refused. New encrypted
file minimums are 513MiB XFS and 2049MiB Btrfs including encryption headers.

The first core compile (`20261128T082458Z-85e8ef4c`) found the opaque libc FSID
representation and one obsolete format dispatch; both were corrected in
`856e00e77123a90ceced610d0a8a8a806cf09e8b`. Run
`20261128T082532Z-0017da03` then passed workspace check, **159 tests, zero failures,
12 ignored**, and built the three development products.

Run `20261128T082734Z-ae803040` uses those exact Rust products in a separately
identified root-owned development app copied with unchanged qualified engines;
this is not the final DMG. Both XFS and Btrfs pass encrypted Create and three
normal mount/close cycles, four original pinned payloads then append/new fifth
file, with all five bytes/hashes verified after reopening. Source is
`856e00e77123a90ceced610d0a8a8a806cf09e8b`, staging harness
`a3d550795306` (full SHA in runner manifest). Fixtures are
`/private/tmp/lurker-fs-cli-y0ybply6` (XFS) and
`/private/tmp/lurker-fs-cli-ndr2u4qx` (Btrfs); neither remains mounted.
Actual Btrfs native discovery takes longer because native hdiutil probes precede
the fallback; it completed within the bounded product harness.

Desktop change `e786d6eb563da8359881985355cfd9a5acf7b4b3` exposes the existing
native file-container selection and extends the real callback test to optional
five-payload verification. Its new checks and helper capability fence are still
pending. Shared additive helper/desktop hunks were requested from the FreeBSD
behavior owner through `coordination/macos.json`; no common native/lkl edit was
made. The goal remains active.

## Targeted lifecycle, helper fence and package inputs

Run `20261128T083831Z-aeb06b28` (harness `7279fa25f0`, full SHA in runner)
passes both development-product controls using Rust source
`856e00e77123a90ceced610d0a8a8a806cf09e8b`. XFS fixture
`/private/tmp/lurker-native-product-zgidek91` and Btrfs
`/private/tmp/lurker-native-product-7y03d1rw` pass actual encrypted Create,
no-overwrite/wrong-password/duplicate/hardlink-alias refusal, four normal opens
(write, append/new file, verify, extra reopen), all five payload hashes, the
reviewed 11-action namespace workload with protected metadata/hashes, deleted
absence, and live native identity at each open. An actual cwd consumer makes
ordinary close fail while storage/data stay live; after its actual termination,
normal close succeeds. A deliberately invalid recorded component digest refuses
close before unmount; restoring only the exact original owned journal permits
normal close. Real old installed helper025f558 rejects each unknown
`NativeGuardianXfs`/`NativeGuardianBtrfs` record without closing its provider.

Foreign-user probing records Darwin nobody UID/EUID4294967294, a successful
public file read through the same searchable fixture ancestors and native mount
admission refusal. The product root remains caller-owned 0700 throughout; no
mounted-root chmod is used. macFUSE hides the mount from nobody with ENOENT.
This proves mount admission privacy; selective inner-file ACL/permission denial
is not inferred. All these encrypted product fixtures are normally closed.

Two earlier supplemental harness failures remain preserved: run
`20261128T083452Z-264ef3f4` used the Linux nobody UID in an assertion after the
namespace/duplicate checks. Its fixture `lurker-native-product-1kinomfj` was
normally closed only after fresh live identity and protected hashes were
verified (`recovery-close.json`). Run `20261128T083648Z-b3672d43` reached all
XFS refusal/recovery checks and normal close, then failed its own pathlib
postcondition (`join` instead of `joinpath`); `lurker-native-product-n6fwym41`
was already unmounted with crypto/session gone. Neither original failure is
relabeled as a complete lifecycle pass.

The FreeBSD behavior owner approved the exact additive Darwin-only helper/core/
desktop hunks in `coordination/freebsd.json` at
`2026-11-28T08:46:21.767359+00:00`. Commit
`34c3389` adds the numeric macOS guardian fence before any Auto/VC operation or
secret stdin, and limits the existing DragonFly selector capability to
DragonFly. The new test covers Create, Auto mount and Auto close, rejects
missing/bool/string/float/wrong-version keys before helper execution, and admits
only integer1. Existing credential-test setup was updated to advertise the new
prerequisite while still testing missing keyfile support. The initial workspace
run `20261128T084945Z-c37e2f6d` reported160/1/12 due that stale mock; corrected
runs `20261128T085130Z-6ba2ab91` and `20261128T085410Z-a1fb9ac7` each passed
**161 tests, zero failures, 12 ignored**, plus workspace check and development
build. The latter compiles the new callback five-hash reporting.

Real released-library worker signal controls use the unchanged installed
native driver30da7fe, actual fresh macFUSE storage and native PID/birth/UID
revalidation before cooperative SIGTERM. XFS run
`20261128T084710Z-58b11b95`, fixture `/private/tmp/lgp-xfs-3d66bhoy`, passes
normal native unmount followed by sticky EIO5, actual owned worker exit1,
repeated negative live replies, RETIRE refusal and exclusive source-flock
custody. Btrfs `/private/tmp/lgp-btrfs-es7y18cl` reports sticky EIO before unmount;
the first harness incorrectly demanded error0 at that intermediate point.
The original failed receipt stays intact. Continuation
`20261128T084945Z-c37e2f6d` normally unmounts that exact owned fixture and passes
the same actual wait/sticky/refusal/flock controls. Neither is a normal-close
pass; both negative guardians intentionally remain live without mounts or outer
crypto. `guardian-custody-after-signal.json` verifies all six retained guardians,
including the original four. New guardian identities are PID20250,
birth1795855633:560778 (XFS), and PID20281, birth1795855635:436490 (Btrfs).
No extra signal, forced unmount, reboot, kernel debug or deep-memory operation
was used to finish the Btrfs continuation.

Package input run `20261128T090317Z-340785cf`, source
`0c97a91b07` (full SHA in runner), passes current native manifest verification.
VeraCrypt uses its existing pinned macFUSE source/object/wx cache and preserves
raw SHA53278679a13f13477cca0ce425a891eee4da7605dd8c25cc8e0046cfd31bd1a0.
The raw gocryptfs FSKit stage was lost with old temporary fixtures; it was restored
through the pinned Go builder/cache, SHA
d22ab83cd6ab89282c6282a34c9ecd807f26d588b87eda6379ceec666f237178.
Corrected CryFS is copied unchanged from the already-tested build, SHA
1c79a33b3dc4774f9cef22ce600284799ddd0ebd42caf7a22981678aee736ffd.
The old Cryptomator cache correctly failed current source-pin checks: it predates
jdk.net/managed-source changes already in the handoff. Only that wrapper/private
runtime was refreshed with the existing Homebrew JDK27.0.1.1/Maven cache; source,
dependency and artifact manifests are verified, manifest SHA
6fc7dc0eeb98a51abca2d2313d1c0ef56244780b831bc50037fd021f54234447.
The original old raw image remains untouched.

Preserved package-preparation failures are: old Java source mismatch in
`20261128T085130Z-6ba2ab91`; unregistered Homebrew JDK discovery in
`20261128T085410Z-a1fb9ac7`; long Darwin Unix-domain test paths in
`20261128T085850Z-b5b3cc95`; and JAVA_TOOL_OPTIONS banner interference with a
synthetic retained-child handshake in `20261128T090137Z-c0e9c45b`. The correction
uses a short owned test temporary directory and explicit Maven/Surefire
properties, without changing Java protocols or product behavior. Failed unit
children have existing actual-wait cleanup; these are no-mount test fixtures.
No stale jar was relabeled as current. The final package is not yet built.
