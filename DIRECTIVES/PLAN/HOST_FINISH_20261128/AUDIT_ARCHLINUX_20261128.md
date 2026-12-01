# Arch Linux host-plan status audit — 2026-11-28

**Arch Linux / NTFS: FINISHED within the assigned host plan.** Both
NTFS-CANDIDATE and NTFS-NAMESPACE have decisive installed-product evidence.
No assigned technical test, code change or report closeout remains. This finding
does not change the finalized filesystem capability assessment or qualify other
hosts, encryption combinations or a later integrated release.

This audit read the canonical archlinux.md goal, code and Git history, the host
branch controllers/report, original packaging failures and successful raw
results. Fresh read-only SSH observations began at 2026-11-28T12:56:11Z on
adjutant@archlinux-core-01. No build, engineering test, installation, mount,
reboot, process signal or cleanup was performed during this audit.

## Assigned work and outcome

| Task | Independently supported result | Remaining |
| --- | --- | --- |
| NTFS-CANDIDATE | Corrected native Arch package built and installed; CLI/helper/desktop provenance and integrity verified; four fresh-root privacy workflows and separate ordinary-open metadata preservation passed | None within the plan |
| NTFS-NAMESPACE | Native inner NTFS and gocryptfs, CryFS and Cryptomator over actual NTFS backing passed all eleven namespace actions per scope, protected-data checks, successful worker exits, normal reopen/absence checks and normal closes | None within the plan |

Fresh-create routes are AES LUKS1, LUKS2 and privileged VeraCrypt CLI file
containers, plus AES LUKS2 through the installed helper. All four completed
create, mount/write, normal close, mount/append, normal close, mount/verify and
normal close. Receipts establish native writable NTFS3 and independent blkid
filesystem identity. Caller UID/GID1300 has root0700 at all twelve mounted phases;
caller list/read/write/create succeeded before and after actual foreign probes.
Unrelated UID/EUID65534, without effective capabilities, traversed the ancestors
and read the public control; all four attempted operations were denied in each
phase: **48 actual denials**. The fresh-root controller does not chmod the root
to manufacture that result.

The old-root control is a different disposable clone. Deliberately recorded
root0777, probe0640, ownership and five payload hashes survived two ordinary
helper open/close cycles unchanged. This establishes metadata preservation;
it is explicitly not a privacy pass for the permissive old root.

The four namespace scopes record **44 successful actions** as UID/EUID/GID1300,
four actual zero-exit workers, unchanged protected data, deleted-name absence
after normal reopen and final normal closes. Directory-engine executable hashes
match the installed package manifest; source/mount arguments and native NTFS
backing identities are bound in their receipts.

## Source, delivery and history

- Host branch: host-finish-20261128-archlinux; clean at inspected HEAD
  adecf19ee1215bcb9147d094c9ac3c50470b7af9.
- Frozen product: 682c8fa39b4c9a14a00bed94572cd47e90eed339.
  Acceptance controller: aa351b3e5938e0b90a8e5347aafb472a15047280.
- No new product or kernel/driver repair was made in this host branch. Its ten
  changed files are host-specific recipes/controllers/reports. The existing
  4cdd3e6 correction is present; linux_workflow.rs hashes to
  7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35.
  Source inspection confirms initialization runs after fresh NTFS formatting;
  ordinary open does not invoke it. All 713 files in the frozen product snapshot
  manifest match the corresponding committed Git archive.
- Installed package: lurker 0.1.0.finish20261128.682c8fa-1.
  Recorded package SHA256:
  1ae54e7fabfa6c7ca23a0fe5e0f99e3062ea405a3c05257df11617b8d2fc99f2.
  The retained package is on the normally unmounted work disk; this audit did
  not remount it or freshly rehash the package archive.
- Fresh VM hashes match the successful acceptance receipt: CLI
  b98dbc8bf27fe6955bcb2763be939319fb209944f9921a1f7c31a6a052dd779c;
  helper cfc395a00302db94d82c253c8fd96c02753a98a3b4970539b0e28c0a83fa0a96;
  desktop 510ae6187407f0efbf4b60d887bae722e97ac4a6db16e74661fd38ee12de9098.
  Fresh pacman -Qkk reports **1778 total files, zero altered**. All 1117 installed
  manifest entries, including symlink targets, matched; no administrator-path
  ownership/write-permission violation was found.
- Build/check/workspace tests passed on Arch: **199 passed, zero failed,
  15 ignored**. Ignored native tests are not counted as functional passes.
- Cached crypto inputs were verified and reused with their original envelope;
  the current Cryptomator Java SDK was reused with explicit Debian donor
  provenance and source/artifact checks. This was native Arch Rust/package
  delivery, not reuse of another distro's Rust package. No new Arch SDK build
  is claimed.

| Run | Observed outcome |
| --- | --- |
| 20261128T072229Z-83b7d121 | Workspace check/test/build passed |
| 20261128T072414Z-77525aba | Packaging failed: native artifact envelope identity differs |
| 20261128T072511Z-5ef4304c | Packaging failed: Cryptomator helper source inventory differs |
| 20261128T072627Z-d7b6bea0 | Corrected provenance-preserving packaging passed |
| 20261128T072755Z-4b74c321 | Installed privacy, preservation and namespace acceptance passed |

Both packaging failures remain preserved. Later successful packaging and actual
installed acceptance resolve those attempts; neither was an NTFS runtime failure.
Twenty named remote source/receipt/log hashes matched local committed or retained
inputs. Independently checked 200 command-log hashes and 260 archive members;
no mismatch was found. Raw receipt predicates were checked separately from the
agent's final summary.

## Current VM state, limits and evidence paths

Kernel7.3.6-arch1-1; boot03fb25c0-5cdb-451f-8cf7-46d15fb7cb0d, matching execution.
SSH and passwordless sudo work. No relevant worker/build process, test mount,
loop device, device-mapper mapping or active runner lock was found. The 16GiB
work disk is still attached with serial LURKER-UFS1-ARCH-WOR and ext4 UUID
e0c1fca1-e190-401f-ab92-a2e4ef0c8702, normally unmounted. Its retained private
fixtures/artifacts were not altered. Root has approximately2.2GiB free; /tmp
approximately1.7GiB free. Recorded maintenance checked no pending pacman upgrades
against the existing repository database; this read-only audit makes no new
claim about refreshed remote repositories.

The current committed final report is at the following canonical path:

/home/adjutant/workspace/engineering/adjutant/lurker/DIRECTIVES/PLAN/HOST_FINISH_20261128/results/archlinux.md

Its final checkpoint supersedes the initial pending-evidence table in progress.md.
At initial inspection it occupied archlinux/results.md in the dedicated worktree;
that old tracked path now points to the current report.
Original private evidence, including the failed attempts, is at:

/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/archlinux/

This audit's raw VM observations and independent evidence comparisons are at:

/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/archlinux-status-audit-20261128/

No new GUI callback, physical-device, alternate cipher, unprivileged VeraCrypt,
NTFS reboot or power-loss campaign was assigned or is implied. Historical
completed coverage retains its original identity. No late-stage deep-memory or
kernel-debug work is required here. The host result is committed on its isolated
branch; cross-host integration/merge/release remains separate later work.

## Subsequent integration and worktree closure

The host branch was subsequently merged into main as 1c3b6ba and pushed. The
current host report is at the canonical results/archlinux.md path shown above;
its later scope/identity-evidence notes supersede this earlier audit where they
differ. On the user's cleanup instruction, all 286 ignored evidence files were
moved into the canonical checkout and individually hash-verified before the
local branch/worktree were removed. No corresponding remote branch existed.
The evidence paths above now point to the preserved canonical copies. Original
raw receipt paths remain historical. The detailed relocation inventory is
target/goal-validation/archlinux-worktree-preservation-20261128/manifest.json.
