# Ubuntu host finish — complete

Branch: `host-finish-20261128-ubuntu`. Latest complete handoff revision:
`222dab60fbf81788ef0eef709a8af50df583e4ef`. Ubuntu's independent-authority change
`0b3827e17706b407a8ea8d77376f4bbe45c34a00` was reviewed and cherry-picked as
`c505bcb`; the effective Ubuntu plan matches canonical. The older shared-owner
blocker is superseded. No peer approval, main merge, push or public release was
performed. Capability ratings and encryption profiles were not changed.

## NTFS

**Already done:** Historical container/device payload, normal reopen and reboot
qualification retains its original 678/e927 identities. The create-only root
correction is `4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c`.

**Work completed in this run:** The earlier host-finish phase built and installed
Ubuntu product `33b45aa2f7967027f245da9bbeb7e2b74498c06a`, qualified the exact
retained first-four scope and completed all four NTFS namespace scopes. The
independent UFS2 continuation verified unchanged package/product identities and
rechecked all 1,117 installed manifest entries; these NTFS results are carried
forward under their actual source/harness identities. The bounded permission
rerun below closes the subsequent process-identity evidence gap.

| Assigned tag | Decisive result |
| --- | --- |
| NTFS-CANDIDATE | Done. Ubuntu-native package built and installed through dpkg. Workspace check/test/build passed: 199 tests passed, zero failed, 15 ignored. CLI/helper/desktop, public launchers, private engines, notices, native dependencies, trusted ownership and `dpkg -V` passed. |
| NTFS-VERIFY | Done. The bounded rerun records and asserts actual owner and foreign UID/EUID/GID/EGID, with zero effective capabilities (see identity evidence closure below). Fresh AES binary-keyfile file containers: installed CLI LUKS1, LUKS2 and privileged VeraCrypt, plus LUKS2 helper. Four cases × seven normal operations. Each of three payload phases proved UID/GID1300 root0700, owner list/read/write/create and actual UID/EUID/GID/EGID65534 denials with zero capabilities and traversable ancestors: 48 denials. No fresh-root chmod. A separate disposable old-root clone preserved root0755/directory0750/file0640, UID/GID, ACL observations, recorded data and five payload hashes over two reopens; original unchanged. That is preservation, not old-root privacy. |
| NTFS-NAMESPACE | Done. Native NTFS3 and actual gocryptfs/CryFS/Cryptomator plaintext over NTFS3: four scopes, 44 actions, worker exit0, protected bytes and deletion absence after normal reopen. Folder payloads were also reverified after reopening the outer backing. |

**Still remaining:** None. The exact installed
desktop passed a real winit/X11 software-rendered window probe as UID1300:
1280×860, 1,125 sampled colors, owned display processes/auth/locks/sockets removed.
The affected helper path performed strict JSON storage requests. No interactive
GUI NTFS create callback is claimed; helper lifecycle and installed window are
separate evidence. The first-four scope excludes new device/cipher/credential
permutations, unprivileged VeraCrypt NTFS and a full GUI storage matrix. Earlier
physical/backend/reboot matrices retain their original identities.

## UFS2

**Already done:** Historical creation, read/write payload, normal persistence and
three namespace profiles remain recorded successes. The original Cryptomator
namespace failure and its snapshots were preserved; its original daemon exit and
post-failure protected-payload integrity were not captured and remain unproven.

**Work completed in this run:** Independent Ubuntu reproduction, a bounded
userspace repair, reproducible external-prerequisite source delivery and all
four affected installed namespace/payload scopes.

| Assigned tag | Decisive result |
| --- | --- |
| UFS2-UNLINK-DIAGNOSIS | Done. With the actual installed package and original driver, a disposable LUKS2/UFS2 backing plus Cryptomator reproduced plaintext `unlinkat(5, "child.bin", 0) = -1 EIO` after seven passed actions, before parent fsync. The separately waited foreground driver exited101. Its trace/backtrace reaches `blk_free(bno=11240,size=32768)` and the boundary assertion at balloc.rs125. An unmodified pinned upstream native control on this same Ubuntu host/privilege/mapper/geometry also produced unlink EIO and driver101. The confirmed unit error was corrected; the matched Cryptomator candidate control then passed all eleven actions, protected hashes and normal closure with actual driver exit0. |
| UFS2-REQUALIFICATION | Done. Installed `/usr/bin/lurker` LUKS2/AES/keyfile container completed create plus three native payload open/close phases, five hashes, append/new file and Auto reopen. Installed helper then completed native UFS2 and actual gocryptfs/CryFS/Cryptomator scopes: all 44 namespace actions, worker exit0, protected payload and allocation-guard hashes, deletion absence and normal closes/reopens. Every folder performed write/close/reopen/append/new-file/close/reopen/verify; five hashes were checked again after reopening the outer backing. Actual root-owned driver PID/birth/arguments/hash, native mapper/mount IDs and packaged engine executable hashes were recorded. |

**Still remaining:** None for either named tag. No required late debugging
operation remains. This is the retained container/native LUKS2 and three
folder-backing scope; no new physical-device, cipher, reboot or fault campaign
was added. The app Rust/native helper/desktop binaries remain unchanged; the
repair is an external userspace filesystem prerequisite, never bundled in the
Lurker package. Existing frontend/window qualification retains its original
identity. Other OSes require their own integration and validation.

### Cause, remedy and reproducible prerequisite

The driver counts `bno` in fragments, but the old assertion evaluated
`bno % bsize / fsize + nfrag`, mixing fragment IDs with byte sizes. For the
observed block11240 with 32768-byte blocks, 4096-byte fragments and eight
fragments to free, it computed2+8 and panicked. The correct fragment offset is
11240%8=0;0+8 fits. The correction converts bytes to fragments before modulo.
It retains the boundary check and changes no allocation, bitmap/counter write,
filesystem format, cipher/KDF or kernel behavior.

Repair commit: `b8e449b79fe76e3cf5c1b17f27f545bcd894c910`.
Reproducible prerequisite bundle: `02715713e1ec4b0aee894fcc6f8247d313e84b6c`.
Paths: `native/linux-ufs2/fragment-boundary.patch`,
`native/linux-ufs2/retained-prerequisites.patch`, `native/linux-ufs2/README.md`
and the preserved upstream BSD notice. The retained prerequisite patch is the
exact seven-file diff from public upstream to the previously qualified source;
it adds no new functionality beyond that existing cohort.

| Identity | Value |
| --- | --- |
| Upstream pin | `ee5c4a447da98220a11edb69a225d51379afc4fb` |
| Previously qualified prerequisite pin | `51f0f3cc5c1c68b2b1e93d23cfdd6e0d720c841f` |
| Retained prerequisite patch SHA256 | `77aa05e6e9f1cec64eb9e7338fbc4c5969a74a0bf296fd2ace0267a97bd3b22b` |
| New fragment patch SHA256 | `5692b2eb0e691e4615bb5ce8c091f163f525ad8369c744bf3aa01de803d5f887` |
| Original installed driver SHA256 | `78c7e182b87d1e7ad7d3ba21ad49d79444e55db70c9a740788efff57a936b7cb` |
| Ubuntu unmodified-upstream control SHA256 | `a7a7f2d062ba6a8356b0fe3854f1daccff8d07766cc6d212b702dee37c43749d` |
| Repaired installed driver SHA256 | `e6c0f35ed92bf959db5dbea1679fd326fba7c3c91051d20bb5a9b1d5a6089ef0` |
| Native checks | Cargo check passed; rufs library tests28 passed/0 failed/0 ignored; release build passed, one worker, Rust1.100.0 |

Reconstruction from public upstream plus both tracked patches matched **all44
regular source files** before/after the compiled correction. The matched
candidate freed the same full blocks11240 and11168 successfully and exited0.
The external driver was atomically installed at `/usr/local/bin/fuse-ufs` only
after that gate, with no active mounts/driver processes. Old binary backup:
`/usr/local/libexec/lurker-ufs2-qualification-20261128/installed-before-fragment-repair`.
The separately retained candidate/control executables are administrator-owned;
no user-writable executable was elevated. Upstream source:
https://github.com/realchonk/fuse-ufs

### Failed and partial attempts retained

| Attempt | Observation and disposition |
| --- | --- |
| Initial small installed-driver Cryptomator case | All eleven actions passed at smaller allocation positions; the harness incorrectly expected a crash and timed out waiting for the still-live driver. The known mounts/process identity were revalidated and closed normally; original result retained, no driver-zero claim reconstructed after parent exit. |
| Installed-driver allocation-equivalent case | A retained32MiB backing file moved subsequent full-block allocations into the failing range. Exact unlink EIO/driver101 captured. The vanished backing caused product close refusal (`Cannot inspect directory identity`). Failure image/session bytes were archived before explicit nonforced inner unmount and birth-checked cooperative SIGTERM; all session bytes retained, mapper closed and encrypted diagnostic image unchanged. This is manual failed-fixture cleanup, never a normal product-close pass. |
| Unmodified upstream Cryptomator case | Payload write failed with EIO before the namespace probe; driver remained alive. Exact failing payload syscall was not retained, so no further cause is asserted. Known live resources were closed normally. The unmodified native control below isolates allocator behavior without claiming this incomplete Cryptomator control passed. |
| Unmodified upstream native case | Same host, privileged LUKS2 mapper, UFS2 geometry and frozen worker; later full-block unlink EIO/driver101 captured. Closed mapper normally, failed image retained. |
| Repaired candidate control and installed qualification | Same allocation-range trigger now passes, waited foreground exit0; all four actual installed product scopes and normal payload/close/reopen checks pass. |

The32MiB file is bounded ordinary fixture setup to reproduce allocation state,
not stress, kernel injection or an added crash campaign. Logs and existing
backtraces were sufficient; no deep-memory inspection/kernel debugging occurred.
Original historical snapshots were never reopened, repaired or relabeled. The
current reproduction uses the installed33 package/Cryptomator SDK; historical
e927/old JAR inputs remain separately identified in preflight evidence.

## Product, package and harness identities

Frozen product: `33b45aa2f7967027f245da9bbeb7e2b74498c06a`;
package `0.1.0+hostfinish20261128.33b45aa`.

| Artifact | SHA256 |
| --- | --- |
| Ubuntu .deb | `c8f16c73a1c3a194ffa3cabae5548be271fbf9a51bb55fbd02306ebc2c093a0a` |
| Staging archive | `c61c369cdaa05d77dab5fc44f848896d7b274b3e82450ad8f516da672e35be3a` |
| CLI | `fd6eedbb7c51d8eb5df14aab3c57b6b78afa24d20568753ff6081b37e8581870` |
| Helper | `ab6c46f2bce8a0fe951a17a8f4ac6857e47eed4a938fda8c6a9b9b6f5d757804` |
| Desktop | `7f63366816001c7b6da87f78d6bb9245671b750b3799b2dfd292999f63cd6abc` |
| Current Cryptomator helper JAR | `216831ca8a3b8abadf2d5118056768423e20779ea3e788c9c68e3698dde2d65f` |

Original NTFS runs: workspace `20261128T072646Z-c1e1bd8a`; native packaging
`20261128T073130Z-1f14df9f` (harness
`5ecbf2a4716fcc6e8340602fc166db9225d2a554`); storage acceptance
`20261128T073524Z-c49a307d` (harness
`81e390931fac3f875f0124507f40af26833249af`); installed window/audit
`20261128T073946Z-03775591` (harness
`931db718ff6cc4fe921b08fa8d562ed2663337d4`). The initial stale native-envelope
staging rejection and desktop output-location rejection remain recorded; only
affected packaging/window stages were corrected/rerun, never failed storage
results hidden. Reused native crypto producer and Debian Cryptomator SDK
(`e71db1bd6b2d76567fbf0e61cb826a88fa6df817`) retain their exact identities;
no donor Rust binary or distro package was substituted.

UFS2 remote runs, all dispatched from this worktree:

| Run | Frozen harness/source | Outcome |
| --- | --- | --- |
| `20261128T081611Z-83370588` | `f5636fd83c1f0b31225096d55e0bbff46971b2c9` | Upstream built; small installed case passed namespace, harness expectation timeout retained |
| `20261128T081839Z-fd2668a9` | `27d2f8257f2321d19a49ba5e6f8dedfb2fe197ef` | Initial-case normal cleanup; installed unlink panic captured, product close refusal retained |
| `20261128T082237Z-706a0630` | `19c58b086994e0803365d2ab08a6943db95feecd` | Failed fixture manually preserved/cleaned; unmodified Cryptomator payload EIO retained |
| `20261128T082602Z-bdb82ec3` | `5f03d4cab21d953ff2fb7c38a162b3cade7c3886` | Live upstream fixture normally closed; unmodified native unlink/driver101 captured |
| `20261128T082846Z-a4b321b5` | `1d6d3e2734f92b2e913088ae10f5772ae08bf42f` | External driver check/28 unit tests/build, matched control and conditional installation all passed |
| `20261128T083026Z-5f8651dd` | `5fd4b86588c0fe4d4fea2780b67104ad20597fa3` | Installed native payload, four namespace scopes44 actions and final audit all passed |
| `20261128T083342Z-94a69d1e` | `02715713e1ec4b0aee894fcc6f8247d313e84b6c` | Public-source reconstruction/all44 input hashes/original custody all passed |

## Evidence, artifacts and terminal inventory

Canonical private evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/ubuntu/`.
NTFS raw receipts remain under `validation/validation/`, with original audit
receipt hashes independently rechecked. Installed engine/file hashes are in
`manifests/installed-package.json`.

New UFS2 evidence: `ufs2-independent-20261128T081224Z/`. Key files:
`complete-summary.json`, `complete-evidence/qualification/final-audit.json`,
`complete-evidence/qualification/namespace/result.json`, native CLI result under
`complete-evidence/qualification/native/lurker-fs-cli-*/result.json`,
`complete-evidence/reconstruction-custody.json`, `completion-audit.json` and
`final-host-inventory.json`. Per-scope frozen namespace receipts were compared
byte-for-byte with their embedded results; audit hashes match collected bytes.
Full archive:208 members, SHA256
`40c8d5ca5da99a9e7c981ec183e87c7a50ea39304d3db3b7e9d1e7f91a63a5d5`.

Remote UFS2 work/evidence:
`/home/adjutant/.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage/ufs2-independent-20261128/`.
Complete compiler logs and source manifests remain at their named runner/build
paths; this worktree's `target/remote-test/` retains run manifests/results.

Local artifacts, hashes verified after collection:
`/srv/build/lurker-host-finish-20261128-ubuntu/lurker_0.1.0+hostfinish20261128.33b45aa_amd64.deb`
(136,312,348 bytes) and
`/srv/build/lurker-host-finish-20261128-ubuntu/fuse-ufs-fragment-repair`
(1,792,472 bytes), with the separately retained upstream notice. The driver is
an external prerequisite, not part of the application package.

The original archive remains520,437,760 bytes, SHA256
`57bb7179fa819a861700b91f15e70d4234b57f7198d9925ccb0ac0c5e35c72ef`;
original encrypted image268,435,456 bytes, SHA256
`d45dc18df873d53f0e33e20d428fa4f11ca88d20693e83f389fa1c625921836c`.
Both were rehashed unchanged after all product qualification. Original historical
failure material remains under `mounted-namespace-0071bd8-fresh/`; new diagnostic
and positive encrypted fixtures/factors/session archives remain private under
the UFS2 work root. Owner: Ubuntu host-finish work; next action is retention for
review, with no queued repair/retry of originals. These are preserved failures,
not claims of recovered original protected payloads.

Host: Ubuntu26.10/x86_64, kernel7.3.0-11-generic, boot
`72b4ebbb-7518-481b-82d3-907835408129` throughout; Rust1.100.0,
managed Python3.15.2, FUSE3 3.18.3-1, formatter SHA256
`1aca69ac4434b9433d9d3a0bc8b180e097fa8ba3957bb579734c067f52b09c37`.
Maintenance refreshed apt metadata and found no pending upgrades. Qualified
kernel/module cohort and old driver backup were preserved. No reboot, physical
scratch use, system-disk formatting, hook or authorization change. Existing
build/evidence ext4 mounts remain intentionally mounted with `nosuid,nodev`.
Available RAM was2,091,048KiB at the recorded CryFS startup observation; this
is a sample, not a continuous peak measurement. Sequential builds used one
Cargo worker and reused owned caches. Final free
space: root5,228,994,560 bytes, temporary1,673,019,392, build6,575,513,600,
evidence3,409,244,160; guest4GiB RAM/no swap.

Final audit: all Ubuntu jobs terminal, native runner lock absent, zero test
plaintext/backing mounts, crypto mappings, loops, folder sessions or privileged/
login backend workers. Installed package integrity and all1,117 file entries
passed. Only the accounted driver installation/backup, encrypted fixtures,
private factors, logs and source/build caches remain. The worktree is committed
and no canonical tracked WIP was edited. The reassessment below identified one
identity-evidence gap, now closed by the bounded rerun. No user decision or
deferred debugging stage remains.


## Completion reassessment — 2026-11-28

The user requested a fresh, requirement-by-requirement review. The current
canonical Ubuntu plan is byte-identical to this worktree's plan. All five named
tasks were compared with raw receipts and the current installed host state.
The earlier unconditional completion statement was too strong in one respect.

**Gap identified at reassessment, now resolved: NTFS-VERIFY.** The benchmark
explicitly asks for actual UID/EUID/GID. All twelve original foreign permission phases record
UID/EUID65534, supplementary groups `[65534]`, zero effective capabilities,
traversable ancestors and four actual denials. However, neither the controller
nor those twelve receipts records `os.getgid()`/`os.getegid()` for that worker.
The owner probe records effective UID and mounted-root GID, rather than the
complete caller identity. Supplementary groups and filesystem metadata do not
supply the missing primary/effective-process-GID observation.

The bounded follow-up identified at this point was to add explicit real/effective
UID/GID capture and
assertions to the owner and foreign permission workers, then repeat only the
four affected permission routes with the same installed candidate. Preserve
existing receipts and use new run identities. No package rebuild, full namespace
rerun, additional cipher/device matrix or UFS2 rerun is justified by this gap.
The48 recorded denials remain valid observations; no access-control defect was
found by this review. No capability rating is changed.

The other four named tasks have decisive scoped evidence: NTFS package delivery
and44 namespace actions; UFS2 waited daemon failure and causal repair,28 native
library tests, matched candidate exit0 and44 installed namespace actions with
five-file payload/normal-reopen verification. The original failed snapshot's
post-failure payload integrity and original daemon exit remain historical
unknowns, not recovered-data claims. The incomplete unmodified Cryptomator
control is retained separately from the successful native upstream comparison.
New GUI callback/device/cipher/reboot campaigns remain outside the retained
scope. Peak-resource figures were not continuously captured; the report
explicitly labels its resource observation as a sample rather than a peak.

The fresh read-only host check again verified all1,117 installed manifest
entries, unchanged CLI/helper/desktop and repaired-driver hashes, clean
`dpkg -V`, preserved original archive/image hashes, and no active runner lock,
test mounts, loops, mappers, folder sessions or backend/root workers. Raw review
receipt: `review-20261128T135338Z/current-host.json` beneath the canonical private
Ubuntu evidence root. No encrypted workflow was rerun during this assessment.


## NTFS identity evidence closure — 2026-11-28

Harness commit `76f5c3628a1007f22e9c9f4391f2112b0b0f2a75` adds actual
real/effective UID/GID capture and assertions in both owner and foreign workers.
Ubuntu run `20261128T140054Z-cb392f92` passed all four fresh AES binary-keyfile
NTFS permission routes: installed CLI LUKS1, LUKS2 and privileged VeraCrypt,
plus installed LUKS2 helper. Each case completed seven normal operations and
three write/append/verify phases, with all five final payload hashes matching.
The installed product remains `33b45aa2f7967027f245da9bbeb7e2b74498c06a`;
no package rebuild or UFS2 change/rerun was required.

The collected receipts contain **24 owner identity proofs** with
UID/EUID/GID/EGID all 1300, **12 foreign identity proofs** with all four IDs 65534,
and **48 actual list/read/write/create denials**. Both workers have zero effective
capabilities; the foreign worker has no supplementary group 1300. Ancestors
remain traversable and the fresh mounted root is UID/GID1300 mode0700. No
root chmod was used to manufacture the result. Owner I/O and foreign denials
were checked on every payload phase, before and after normal reopen.

The final audit passed all 1,117 installed manifest entries and clean `dpkg -V`,
with zero test mounts, loops, crypto mappings or backend processes. The final
runner lock is absent and the repaired UFS2 driver hash is unchanged, recorded in
`ntfs-identity-20261128T135904Z/final-runner-inventory.json`. Original
receipts and the historical read-only reassessment remain preserved. New closed
encrypted fixtures and factors remain private under the unique remote test root;
owner: Ubuntu host-finish work, next action: retention for review.

Private local evidence beneath the canonical Ubuntu evidence root:
`ntfs-identity-20261128T135904Z/summary.json` and
`ntfs-identity-20261128T135904Z/evidence/{audit.json,cases/result.json}`.
The evidence archive has 131 members, 21,470 bytes, SHA256
`01180ef9e1bb9eb9fda81d7425649b7d0a09ed796fe71914fcf46ae68b14670b`.
Audit SHA256: `c0859e963983f4fe712c89393e824505413251b2b05e36a95c70ed6e6cb4f3c1`.
Case-result SHA256: `2f2be65f8c9c525538ef2fb3f02732ea269c24c815c541e7638ea031975a9848`.

Remote runner: `/tmp/lurker-matrix-1300/runs/20261128T140054Z-cb392f92-ubuntu`.
Remote test root:
`/home/adjutant/.cache/lurker/native-fresh-20261127-ubuntu/e927-build-storage/host-finish-20261128/33b45aa2f7967027f245da9bbeb7e2b74498c06a/identity-permissions-20261128T140054Z-cb392f92-ubuntu`.

**Still remaining:** None for the five assigned Ubuntu tags. The identity gap
required a test-harness change and actual native testing; both are now complete.
Capability ratings and the previously documented scope/limits remain unchanged.

## Evidence preservation before branch retirement

At the user's merge-and-close instruction, all 60 ignored worktree files
(393,288,420 bytes), including runner logs, manifests and frozen source archives,
were moved to the canonical checkout at their same relative `target/remote-test/`
paths. Every destination file's size and SHA256 was verified. The private custody
inventory is `target/goal-validation/host-finish-20261128/ubuntu/worktree-retirement-files.json`.
Existing qualification evidence remains in the canonical checkout, and packaged
artifacts remain under `/srv/build/lurker-host-finish-20261128-ubuntu/`.
