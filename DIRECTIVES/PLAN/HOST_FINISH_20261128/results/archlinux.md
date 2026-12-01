# Arch Linux NTFS finish result — 2026-11-28

## Already done

Earlier native NTFS container/device payload and normal close/reopen workflows
were qualified under their original recorded scopes. The shared fresh-root
permissions correction was already committed as 4cdd3e6.

## Work completed in this run

The corrected native Arch package was built, installed and validated on Arch.
All four retained fresh-root CLI/helper routes passed, including 48 actual
foreign-user access denials. Existing metadata survived two normal reopens.
All four namespace scopes passed 44 actions, protected-data checks, real worker
exit0 and normal-close/reopen verification. Package provenance, integrity and
resource closeout passed. Exact identities and receipts follow below.

## Still remaining

A narrow identity-evidence supplement remains: the foreign-user permission
worker recorded UID/EUID, supplementary groups and zero effective capabilities,
but omitted its actual primary GID. The existing denials are successful tests;
this omission must not be described as a recorded primary-GID proof or as a
known NTFS defect. No product repair or package rebuild is currently indicated.

The user accepted the existing evidence storage location provided no content is
lost. The archive and extracted receipts remain preserved at the paths below.
This report now occupies the plan's specified results/archlinux.md path; the old
report path is retained as a pointer. No assigned operation required deep-memory
inspection or kernel injection/debugging, and no final-stage campaign was added.
Finalized filesystem capability findings remain unchanged.

## Frozen identities and delivery

Handoff/worktree baseline: c8148ab2010aad831da7984e3ccf965fa08d32ae.
Product source: **682c8fa39b4c9a14a00bed94572cd47e90eed339**.
Installed-acceptance harness: **aa351b3e5938e0b90a8e5347aafb472a15047280**.
Branch: `host-finish-20261128-archlinux`. All changes are confined to this host's
recipes under `DIRECTIVES/PLAN/HOST_FINISH_20261128/archlinux/` and this report
under `DIRECTIVES/PLAN/HOST_FINISH_20261128/results/`.
No new product correction was needed: the existing 4cdd3e6 fresh-format-only
NTFS initialization is present. Ordinary open preserves pre-existing metadata.
The worktree was created at the last committed handoff revision, which contained
all eleven host plans; the canonical checkout/index was left untouched.

Package: `lurker 0.1.0.finish20261128.682c8fa-1`, built on Arch using
`scripts/build-linux-package.py`, installed through pacman into `/usr/lib/lurker`.
All executable ancestors and package files were checked for administrator ownership
and absence of group/other writability. Final `pacman -Qkk lurker`:
**1778 files, 0 altered files**.

| Artifact | SHA-256 |
| --- | --- |
| Native Arch package | `1ae54e7fabfa6c7ca23a0fe5e0f99e3062ea405a3c05257df11617b8d2fc99f2` |
| CLI | `b98dbc8bf27fe6955bcb2763be939319fb209944f9921a1f7c31a6a052dd779c` |
| Helper | `cfc395a00302db94d82c253c8fd96c02753a98a3b4970539b0e28c0a83fa0a96` |
| Desktop | `510ae6187407f0efbf4b60d887bae722e97ac4a6db16e74661fd38ee12de9098` |
| Installed manifest | `a6f637700a8756017ce61fdb517d96447654ba62d29f1eacc30e35a1b0d55031` |

Rust1.100.0/Cargo1.100.0; dev/test debug information and incremental compilation
disabled, one Cargo worker. The existing native crypto artifact was reused only
after verifying unchanged build inputs and every original envelope payload hash;
its original envelope remains preserved. A copied envelope records the candidate
identity plus the original revision, with an explicit reuse receipt. Directory
engines retain pinned dependency/patch/source validation. The original Cryptomator
cache was stale: the retained Debian-built e71 SDK has byte-identical current Java
sources and was imported with its original host/revision/archive/manifest identity.
This is Java SDK reuse, not a donor Rust package or an Arch Java build claim.
The exact-source stager verified the SDK source inventory, locked JARs, patches,
private runtime, dependency closure and notices before native Arch packaging.
Runtime used the actual installed engines, including the packaged Cryptomator JVM.

## Task-to-evidence ledger

| Task | Acceptance and observed result | Decisive receipt |
| --- | --- | --- |
| NTFS-CANDIDATE | Native Arch workspace check/test/build passed: **199 passed, 0 failed, 15 ignored**. Ignored native tests are not runtime passes. | `runs/20261128T072229Z-83b7d121/result.json` |
| NTFS-CANDIDATE | Native package staged, built, installed and matched exact product hashes; integrity passed. | `package-v3/receipt.json`, `installed/result.json`, `final-integrity.txt` |
| NTFS-CANDIDATE | AES LUKS1, LUKS2 and privileged VeraCrypt CLI file containers; AES LUKS2 helper file container. Each completed seven product operations: create, mount/write, normal close, mount/append, normal close, mount/verify, normal close. Actual NTFS3 writable mount and independent blkid identities recorded. Four original and five final payload hashes verified. | `installed/privacy/result.json` |
| NTFS-CANDIDATE | UID/GID1300 root0700 at all twelve mount phases; caller list/read/write/create succeeded. UID/EUID65534, no effective capabilities, traversable ancestors/control read: list/read/write/create denied at all twelve phases (**48 denials**). No root chmod manufactures a fresh-root pass. | Same privacy receipt, per-command foreign stdout/stderr |
| NTFS-CANDIDATE | Separate disposable clone with deliberately established root0777 and probe0640; two ordinary helper open/close cycles preserved ownership, modes and all five payload hashes plus probe. This deliberately permissive fixture is **not a privacy pass**. Metadata setup is explicit and isolated from fresh-root tests. | `installed/result.json`, `old_metadata_setup` and `old_reopens` |
| NTFS-NAMESPACE | Native inner NTFS and actual gocryptfs, CryFS and Cryptomator plaintext over that NTFS backing: eleven caller actions per scope, **44 total**, four real workers exit0, protected data unchanged, no namespace test directory remaining. Each scope closed normally, reopened and verified absence plus protected hashes, then closed normally. | `installed/namespace/result.json` and four `*-namespace.json` receipts |

Payload pins from the retained Arch payload manifest were independently compared
to the actual input bytes. They cover bitcoin.pdf, ethereum.pdf, transformer.pdf
and page.txt; append/new-file persistence yields the five-file final set.
The exact shared namespace harness is
0071bd80c7e9d45e37a163630836b78f6a0d8cf9, SHA-256
`9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6`.
The current payload harness matches the retained reviewed reference byte-for-byte.
The Arch controller adds explicit normal-reopen checks to the retained namespace
controller; it does not change the eleven-action worker.

Scope is precisely the retained four file-container fresh-root routes and four
namespace scopes. Historical device and other cipher/profile results remain under
their original identities; they are not requalified with this package. No new
unprivileged VeraCrypt, additional cipher permutations, physical-disk, GUI callback,
NTFS reboot or power-loss campaign was assigned or claimed. The installed helper
route validates the desktop's shared helper path; desktop binary provenance/build
is recorded separately from GUI interaction. Earlier feature/ACL/journal/reflink
observations remain in the original pair report and were not unnecessarily repeated.

## Evidence, failures and closeout

All commands, native identities, binary/engine hashes, strict helper replies,
worker wait statuses and payload digests are retained under the private evidence
root (paths in the ledger are relative to its extracted archive):

`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/archlinux/`

Archive `evidence.tar.gz` SHA-256:
`dbd27d5d9f9c5f1f01511e05aba428b5ef22a46b8947ec0f561ee8a26198aa5b`.
`final-audit.json` checks the recorded runtime acceptance predicates; it does
not fill the missing primary-GID identity field described above.
The remote retained root is
`/srv/build/lurker-ufs1-archlinux/workspace/host-finish-20261128/` on the identified
ext4 work disk (normally unmounted again after collection, as at preflight).
The package and encrypted disposable fixtures/credentials are retained privately
there for reproducibility; no active session or fixture mount remains.

Runs:

- Workspace: `20261128T072229Z-83b7d121`, passed.
- First packaging: `20261128T072414Z-77525aba`, stopped on stale native artifact envelope.
- Second packaging: `20261128T072511Z-5ef4304c`, stopped on stale Cryptomator helper source inventory.
- Corrected packaging: `20261128T072627Z-d7b6bea0`, passed.
- Installed acceptance: `20261128T072755Z-4b74c321`, passed.

Both failed attempts and exact logs remain retained. No product test failure was
hidden or relabeled, and no source/artifact check was bypassed.

Host Linux/x86_64, kernel7.3.6-arch1-1, boot
03fb25c0-5cdb-451f-8cf7-46d15fb7cb0d throughout this execution. Prerequisite,
maintenance, physical work-volume identity and storage preflight are in
`DIRECTIVES/PLAN/HOST_FINISH_20261128/archlinux/progress.md`.
No kernel/module change or reboot was needed. Peak build storage stayed on the
owned work disk, leaving `/` above2GiB; original caches and historical failed GUI
fixtures remained intact. Final inspection found no loop devices, device-mapper
maps, Lurker/backend workers or test mounts; the runner lock was released. The
work disk was unmounted normally, preserving all receipts/artifacts on disk.
Installed package is the intentional host change. Temporary shared coordination
ownership is released only after this accounting. The user subsequently authorized merging this Arch branch into main and pushing.
That integration does not relabel the historical package as a test of later main
changes, resolve other hosts, or claim a public release.

## Worktree closure and evidence relocation — 2026-11-28

After merge to main and push, the user authorized closing the Arch branch and
worktree. All 286 ignored files (165,960,759 bytes), including raw evidence and
five runner source snapshots, were moved to the canonical checkout under their
original relative target/ paths and verified individually by size and SHA-256.
The local branch and worktree were removed; no corresponding remote branch was
present. Historical absolute paths inside raw receipts remain unchanged.
Preservation inventory: target/goal-validation/archlinux-worktree-preservation-20261128/manifest.json.
This relocation does not change the outstanding identity-evidence note above.
