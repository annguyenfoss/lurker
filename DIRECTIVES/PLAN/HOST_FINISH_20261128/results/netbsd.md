# NetBSD host-finish results — 2026-11-28

Assignment remains incomplete. The original live ZFS session was lost in an
intervening host reboot before this run. Its retained source is preserved; a
disposable byte-identical clone cannot reopen normally. The exact same-fixture
continuation and its dependent configured reboot are therefore stopped pending
the user's fixture decision. Namespace supplements have not run.

Branch: `host-finish-20261128-netbsd`, dedicated worktree
`/home/adjutant/workspace/engineering/adjutant/lurker-host-finish-20261128-netbsd`.
Handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae` (contains all eleven host
plans). The canonical shared checkout and its unrelated WIP were preserved.
Diagnostic controller: `b926e7d883ae888a3aabd11ddf66210d87956885`, with its full source commit and script hashes
in `manifests/diagnostic-source.json` below. No product code changed.

## Evidence and frozen artifacts

New evidence root (all relative names below resolve here):
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/netbsd/20261128-netbsd-finish-01/`.
Historical receipts remain under the canonical checkout's
`target/goal-validation/native-fresh-20261127/hosts/netbsd/`.

Installed product source: `8e09ac8779bfd022bff05a8753d351db5611a552`.
Prefix: `/opt/lurker-native-fresh-20261127-netbsd/installed-8e09ac8`.
Current SHA-256 identities were reread from the host:

| Artifact | SHA-256 |
| --- | --- |
| Native package | `b5b886763cdd8edcc44e20db0332963e6c9be3e3568a9899da6f3ef8cb8803c0` |
| CLI | `29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7` |
| Helper | `6b95679559a70cc9accab82adaa3db5c98e441a66331ac438e1f6fefd1f3d8f2` |
| Desktop | `6b9832cd907889d8c51e6c6cf313ed5c7eb6b87d19d3b6d517aa69a6edda12d4` |
| CryFS | `e1b3f3c9663acdf3c933e0d40dbb352ccd279ac28b7b8cd135ee2413a8b5c7e8` |

`preflight/artifact-identity.json`, `preflight/prerequisites-receipts.json`
and `preflight/cryfs-inner-receipts.json` record actual files, native libraries,
provider hashes, receipt hashes and source/role distinctions. The three
corrected puffs/perfuse/ReFUSE libraries, filesystem tools and installed artifact
identities match their prior cohort. `kern.sbmax=4194304` remains set.
Prior `updates/candidates.txt` reports no pending package upgrades; this run
does not replace the already-qualified kernel/module or native-library cohort.
The current NetBSD-specific adapter/access files have no diff from installed8e.

Host: NetBSD 11.1 GENERIC/amd64, two CPUs, 4 GiB RAM, no configured swap.
Login-user Python is 3.14.7; Rust/Cargo are 1.100.0 via the existing stable
rustup toolchain (`preflight/login-toolchain.txt`). The earlier root-context
Rust probe could not select a default; it is not evidence of a missing login
toolchain. Root and Cargo cache have about 1.87 GiB free; the work FFS has about
3.04 GiB after retaining the 512 MiB diagnostic clone. No build was needed.
Any next allocation must retain the controller's free-space reserve.

## Changed live state and bounded investigation

Initial SSH inventory found boot `2026-11-28 06:24:07 UTC`, only base mounts,
all eight CGD/four vnode units idle, no pools and no core registry. No matching
controller/build/crypto job or runner lock was present. Both shutdown hooks
were absent. This contradicts the historical retained ONLINE session; it does
not establish how the intervening reboot was requested.

The existing work disk was still attached but unmounted. Hypervisor domain
UUID `2dc04238-8d49-48d4-b569-b7c48b802e35`, disk serial
`lurker-netbsd-lkl-20261127`, source
`/srv/build/lurker-native-fresh-20261127/netbsd/lkl-work-20261127.qcow2`, GPT disk
`b704b412-4c7a-4af9-a6ee-c2a6c25296a6`, partition
`866861f7-c850-4cd7-9b3e-5468c5a5db97` and FFS mount history were reconciled
before a read-only mount. It was then remounted writable solely for the owned
clone diagnostic. No disk was formatted or repartitioned.

The original `vault.img` remains device 43011/inode 203920/536870912 bytes;
the parameters remain inode 203921/197 bytes. The original phase-A receipt hash
is still `1d2f9601b3e178f36e633812f98f9ab6d5bcfb9959061fb37325ade1720519e2`.
The reviewed v4 controller/worker remain unexecuted. No original image, pool
labels, parameters or identity record was rewritten to make their guards pass.

Committed controller `recipes/netbsd/inspect-retained-reopen.py` copied the
image and parameters to a new root-protected work directory and used the exact
installed CLI with its existing PTY credential harness. Code and the pinned
private harness were copied to `/opt/lurker-host-finish-20261128-netbsd/`,
hashed and syntax-checked by NetBSD Python before execution. The first local
dispatch stopped before host mutation because the tracked historical harness
was not the reviewed private harness; that attempt is retained separately.

The actual clone reopen returned exit 1, one password prompt, no timeout:
`cannot import ... pool may be in use from other system`. The suggested native
force option was not used. The CLI left all CGD/vnd units idle and no pool
mounted. This is a failed recovery observation, not an alias-continuation pass.
Raw evidence: `cases/retained-reopen-result.json` and
`cases/retained-reopen-mount.log`. The controller process exited normally;
its zero process exit means the diagnosis was recorded, not that mount passed.

The original encrypted image SHA-256 before/after is
`8190f3dd10d3e5bf7f14fffd685c604c02259aa779eef6b54d0926921057a690`;
parameters before/after are
`c9f50d67a748c4c53815caf723fe63cbb4b277e7241ca168eb0e7feeaefad8b8`.
Both original and failed clone remain private. The old alias harness failure,
old mounted-reboot failure and this new import refusal remain distinct.

## Task-to-case ledger

All assigned namespace cases use the installed CLI, actual UID/EUID/GID 1300,
file containers and real native mount identities. CGD is the inner-filesystem
role; CryFS is the directory-encryption role over the named CGD backing.
The eleven frozen cases are six CGD cases and five CryFS cases; exFAT CryFS
remains excluded. No new device or per-filesystem GUI campaign is assigned.

`results/netbsd-ledger-corrections.json` carries twelve explicit before/after
cell corrections with receipt hashes. Its corrected complete 130-cell copy is
`cases/applicability-final.json` in the new evidence root. The historical ledger
is preserved byte-for-byte. Changes correct source, package, CLI, CryFS engine,
container/device selectors and continuation pointers, while retaining old
failures and every cell's existing disposition. Eventual namespace integration
is still pending, so the six ledger tasks are not yet wholly done.

| Filesystem | Already done (carried under original installed8e identity) | Work completed in this run | Still remaining |
| --- | --- | --- | --- |
| ext4 | CGD and CryFS payload/permissions/normal persistence; representative frontend/reboot evidence | Corrected both ledger cells and verified installed/provider/receipt identity | `NETBSD-EXT4-DELETE`: two namespace cases; `NETBSD-EXT4-LEDGER`: consolidate their outcome |
| UFS1 | CGD and CryFS payload/permissions/normal persistence; representative frontend/reboot evidence | Corrected both ledger cells and verified installed/provider/receipt identity | `UFS1-NAMESPACE`: two namespace cases; `UFS1-LEDGER`: consolidate their outcome |
| UFS2 | Native CGD and CryFS payload/permissions/normal persistence; representative frontend/reboot evidence | Corrected both ledger cells and verified installed/provider/receipt identity | `UFS2-DELETE`: two namespace cases; `UFS2-LEDGER`: consolidate their outcome |
| HAMMER2 | Existing `HAMMER2_WRITE=1` cohort; CGD and CryFS persistence/permissions | Corrected both ledger cells and verified installed/provider/receipt identity | `HAMMER2-NAMESPACE`: two namespace cases on minimal 1.25 GiB fixture; `HAMMER2-LEDGER`: consolidate outcome |
| NTFS | CGD continuation and CryFS persistence; caller privacy; existing socket-limit prerequisite | Corrected both cells, preserving initial busy-close failure and distinguishing later CGD continuation | `NTFS-DELETE`: two namespace cases; `NTFS-LEDGER`: consolidate outcome |
| exFAT | CGD container continuation/device persistence; settled CryFS hardlink publication restriction | Corrected both cells, distinguishing passing CGD fields from failed CryFS aggregate | `NETBSD-EXFAT-NAMESPACE`: one CGD clone case; `NETBSD-EXFAT-LEDGER`: consolidate outcome |
| ZFS | Installed create/payload/normal reopen; standalone unencrypted hook; ten no-storage controls | Reconciled lost session and retained identities; normal clone reopen failed with unchanged original | `ZFS-ALIAS-CONTINUATION`: real payload, core flock, busy export and fourteen identity controls; `ZFS-CGD-REBOOT`: configured encrypted reboot and pre-import labels; fixture decision pending |

## Limits, decision and next action

The assignment expressly requires stopping on a changed retained identity and
prohibits replacing that fixture silently. The user's decision is pending on
preserving the original failed fixture and substituting one new 512 MiB
CGD/ZFS fixture for the same reviewed real controls/configured reboot. A fresh
fixture would need a separate source/identity freeze and a reviewed adaptation
of the existing controller; it is not authorized merely by this report.
No force import, host-ID kernel repair, experimental LKL work or wider campaign
is proposed. Namespace dispatch remains behind the specified phase-A gate.

The settled ReFUSE writable-mmap/SQLite WAL and CryFS/exFAT publication limits
are unchanged. Existing support findings/ratings are unchanged. No deep-memory
inspection or kernel injection/debugging was performed or queued.

The diagnostic and twelve-cell ledger corrections were committed separately:
`b926e7d883ae888a3aabd11ddf66210d87956885` and
`456a41ad6bf5f9ee83671d49e9ca28ac92389a25`. This final cleanup note is a later
atomic documentation commit; the coordination checkpoint records its full SHA.
Checks for these changes were source/diff/reference review, NetBSD Python
syntax compilation, exact installed-source/provider/receipt identity checks,
the actual failed clone reopen and native terminal inventory. No changed Rust
or product behavior requires repeating workspace/package/frontend qualification;
the earlier results retain their original artifact identities.

Final inventory (`validation/release-inventory.json` and
`validation/runner-lock-release.txt`) restores the work disk's initial unmounted
state and records only the three base mounts. The original failed image and
failed diagnostic clone remain on that identified work disk with this report
as custodian; administrator-controlled diagnostic code remains under its
recorded `/opt` prefix for reproducibility. Both hooks are absent, all eight
CGD/four vnode units are idle, no pool/controller is active, and usermount/putter
settings are unchanged. The empty failed-mount target and newly created empty
core registry were removed after native inventory and exclusive lock checks.
The owned runner lock and local host claim were released after reconciliation.
No temporary sudoers or product-package change was made. The host window is
terminal; the goal and its pending fixture decision remain open.

## Continuation audit: namespace validation coverage

Read-only revalidation found the same November 28 boot, base mounts, idle
CGD/vnd units, no pools/controllers, absent hooks and no runner lock. Receipt:
`checkpoints/continuation-02-readonly.json`. The fixture decision has not arrived;
this automated goal continuation does not authorize replacing the exact fixture.

Section 4 of the assignment explicitly requires file, directory and cross-parent
rename in the assigned namespace tests. The frozen namespace helper only creates
and deletes a tree. The carried-forward matrix's `native_features` code renames
a file within one parent and does not prove directory/cross-parent rename.
Accordingly, the new host-local `recipes/netbsd/namespace_ops.py` retains the
reviewed `check`/`remove_unique` interface and adds four real renames (file and
nonempty directory, each within and between parents) before synced unlink/rmdir.
It records each operation and content hash, checks actual UID/EUID/GID/groups,
and preserves the protected-hash and absence-after-reopen checks. It changes
neither mount-root metadata nor storage setup/teardown.

This helper is committed as `b774a8ea9246d28dcc1269b6b9fdeaf6896f2f12` and passed
syntax compilation on NetBSD's existing Python 3.14.7
(`validation/namespace-helper-syntax.json`, including file hash). It has not
executed or qualified any filesystem. Before the existing assigned eleven
scopes run, the controller must be frozen with this helper hash and retain its
real child-exit/native-mount checks. The same requirement applies to ZFS's
namespace checks if a continuation is released. No additional
filesystem/backend/fault campaign is introduced. The exact fixture and
configured-reboot tasks, eleven namespace outcomes and eventual ledger
consolidation remain incomplete.

The host-local `recipes/netbsd/namespace-round.py` now freezes that helper with
the existing installed CLI, historical private PTY harness and native mount
probe hashes. It checks root-controlled executable ancestors and requires the
original fixture's successful phase-A receipt, fourteen distinct mismatch
controls and real core-flock proof before idle-gated storage work. Thus the
intervening reboot's idle devices alone cannot release the supplement.
This is commit `2d0d6fe`; `validation/namespace-controller-syntax.json` records
its full SHA and successful NetBSD syntax-only compilation. The controller has
not been deployed or run. Any user-approved replacement-fixture adaptation
would need a new explicit identity freeze rather than weakening this gate.
