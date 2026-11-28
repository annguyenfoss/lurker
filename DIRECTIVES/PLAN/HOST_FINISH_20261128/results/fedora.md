# Fedora host finish — assigned scope complete

Branch: `host-finish-20261128-fedora`. Handoff and initial product source:
`c8148ab2010aad831da7984e3ccf965fa08d32ae` (all ten host plans verified present).
Canonical unrelated WIP is preserved; all editing and dispatch uses the dedicated
Fedora worktree. No agents were spawned.

## Post-closeout reassessment and resolved evidence supplement

A subsequent requirement-by-requirement review confirms the implementation,
native driver diagnosis/remedy, retained payload/namespace cases and host cleanup.
It identified one small missing validation detail under section 4 of the
Fedora plan: the permissions benchmark requires actual UID/EUID/GID, but the
initial foreign-user worker recorded UID, EUID, supplementary groups and CapEff
without recording primary GID or effective GID. All twelve original receipts
have UID/EUID 65534, groups `[65534]`, zero effective capabilities, traversable
ancestors and four actual denials. Those facts support the denial result; they
do not directly measure primary GID/EGID. Filesystem metadata's `root_gid` is
not the worker's process GID. The original controller is preserved at
`ee21f22a67f753257f7c9dd6cf29a44ed3a4d176`.

**Resolved:** run `20261128T140035Z-3695db8a`, using committed harness
`3ecd28dd758a9d56702d1f501db9d28739514906`, supplemented all four retained
NTFS fixtures through their original CLI/helper routes. Each completed two normal
opens/closes with owner and foreign access checks. The 16 owner processes record
UID/EUID/GID/EGID 1300; the eight foreign processes record all four IDs as 65534.
Every worker records supplementary groups and zero effective capabilities in the
same process performing its access operations. All **32 foreign attempts**
(list/read/write/create, four cases, before/after reopen) were denied; owner
operations and all five protected payload hashes passed. Mounted roots remain
UID/GID 1300 and mode 0700. No mounted-root chmod or new volume creation was used.

The installed product remains `7417abca0266c2e7fd84a4bf48d5fa223b9fb775`;
there was no product rebuild. Original receipts were preserved unchanged rather
than retroactively adding missing fields. No functional regression was found.
The prior unconditional completion statement was too strong at reassessment;
the identified evidence requirement is now fulfilled. **Nothing remains in the
assigned scope.**

New private evidence is under the Fedora evidence root's `identity-supplement/`:
`collected/result.json`, `collected/final-verification.json`, original command
stdout/stderr and a per-file index. Archive SHA256 is
`a59a3063c95574e7bd3ac3132737c7cc111aa767d40e6b3d7850084096e83995`.
Final verification again checks all 1,117 installed manifest entries and exact
binary hashes, original first-four receipt identity, zero loops/mappers/vault
mounts/backend processes, and absence of the runner lock. No hooks,
authorization, package or kernel configuration were changed by the supplement.

The other four named tags remain supported by their decisive receipts. All 492
previously indexed evidence files match their recorded sizes and hashes. Fresh
read-only SSH also reverified all 1,117 installed manifest entries, exact
CLI/helper/desktop/driver hashes, prerequisite RPM integrity, unchanged boot and
original failed-image hash, and absence of vault mounts, loops, mappers, backend
processes and runner lock.

The desktop probe explicitly records `storage_operations: false`; it proves
packaged-window launch. Direct installed-helper storage operations are proved
separately. No fresh GUI encryption-callback matrix is claimed. The desktop
sources are unchanged between the historical e927 qualification and this
candidate. Likewise unsigned-system-RPM acceptance, a 7.3.6 kernel boot, new
device/reboot matrices, cross-host integration and public release remain stated
scope limits or later work, not newly discovered missing assigned campaigns.

## Final task disposition

All five assigned tags are complete on Fedora within the retained file-container
and prepared-host package scope, including the identity-evidence supplement above.
No source changes affect Rust since the frozen product below. No capability
rating was changed.

| Tag | Decisive Fedora evidence |
| --- | --- |
| UFS2-UNLINK-CAUSE | Installed failure and valid unmodified-upstream control capture `unlinkat` EIO, the fragment-boundary panic and actual daemon exit 101; original failed source unchanged |
| UFS2-ROUTE-RESOLUTION | Public-pin reconstruction, retained prerequisite patches and minimal fragment-unit correction; 28 driver unit tests, two mounted native regression cases, administrator-installed external driver |
| UFS2-NAMESPACE-REQUALIFICATION | Three native LUKS2/LUKS1/VeraCrypt payload cycles, all three directory-engine payload cycles and four namespace scopes/44 actions; both-layer reopen, protected hashes, ordinary closes |
| NTFS-CANDIDATE | Trusted Fedora RPM payload, four fresh-create CLI/helper cases, 48 original foreign denials, private-root persistence, old-metadata preservation and packaged window. The subsequent four-fixture supplement adds 32 actual denials with explicit owner/foreign UID/EUID/GID/EGID proof. |
| NTFS-NAMESPACE | LUKS2/NTFS3 inner plus gocryptfs/CryFS/Cryptomator on NTFS3: four scopes/44 actions, worker exits zero, protected bytes, normal close/reopen of both layers |

### Per-filesystem handback

**NTFS — Already done:** Earlier native file/device payload and ordinary reboot
coverage remains at its original artifact identity; see
`PAIR_PROGRESS_20261128/fedora/ntfs.md` and `NATIVE_FRESH_20261127/FEDORA_RESULTS.md`.
**Work completed here:** identified Fedora candidate, actual caller/foreign
access checks at write/append/final-verify mounts for all four retained fresh
workflows, old-root preservation on two candidate opens, four namespace scopes,
layered persistence, native packaged window and final package/resource audit.
**Still remaining:** none; the process-GID permission-evidence supplement passed.

**UFS2 — Already done:** Earlier payload/device/reboot qualification and the
failed original namespace/custody receipts retain their original identities;
see `PAIR_PROGRESS_20261128/fedora/ufs2.md` and
`NATIVE_FRESH_20261127/FEDORA_NAMESPACE.md`.
**Work completed here:** causal syscall/daemon evidence, unmodified upstream
comparison, eligible userspace correction with public build inputs/license,
native regression, installed prerequisite, six product payload routes, four
namespace scopes and both-layer persistence. **Still remaining:** none in the
assigned scope. The old fixture was not repaired or converted into a pass.

## Candidate, checks and final custody

Product: `7417abca0266c2e7fd84a4bf48d5fa223b9fb775`.
Its `linux_workflow.rs` exactly matches the committed `4cdd3e6` correction:
SHA256 `7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35`.
Driver build/source recipe: `ee21f22a67f753257f7c9dd6cf29a44ed3a4d176`.
Product-requalification harness: `b7c672ba3159291b20b38f43a364f4d0246d2fed`.
Final-audit harness: `bcecac4567d962f0cef638e00eb443ce7ed00faf`.
The namespace probe remains exact
`0071bd80c7e9d45e37a163630836b78f6a0d8cf9`, SHA256
`9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6`.
Rust 1.100.0, managed Python 3.15.2, one Cargo worker, locked/offline builds;
dev/test debug information and incremental output disabled, warm Fedora caches.
The external driver uses the release Linux feature, its retained native cache,
and an explicit output target matching the copied executable.

| Artifact | SHA256 |
| --- | --- |
| Native Fedora RPM | `ef30c5c848166140ce91b3ac18153dda95395f4293fd1ce0083ebe047f1c6fce` |
| Staging archive | `cf5b80999a0d6ac323f697564e10870000c146dcb6f707bebe43f7e8fdeb21fc` |
| Installed CLI | `0b49d446431c9d3505b397c0714f7938749b0f61fad48a2be0cc3522daf893e1` |
| Installed helper | `d7615131a3c648f68a935ad908e3d440481d3dc0aa2e615cf30d77cf8951606a` |
| Installed desktop | `f3970ed6c500955034dfb87ef7bb9a10aa2434ed8c2e01d14e8e8df111891d66` |
| Corrected external FUSE-UFS | `7e5751d3f883117b25e9a79622fe57d0c0710ab3e5d100bac1a9865951db8055` |
| Retained prerequisite patch | `77aa05e6e9f1cec64eb9e7338fbc4c5969a74a0bf296fd2ace0267a97bd3b22b` |
| Fragment correction patch | `5692b2eb0e691e4615bb5ce8c091f163f525ad8369c744bf3aa01de803d5f887` |

Trusted product prefix: `/usr/local/lib/lurker-host-finish-20261128-fedora`.
Native RPM and source/backend manifests remain under remote
`/home/adjutant/.cache/lurker/host-finish-20261128-fedora/package-v2/`.
The old external driver remains at
`/usr/local/libexec/lurker-ufs2-fedora-20261128/driver-before`; public build
instructions, patches and license are installed separately under
`/usr/local/share/lurker-ufs2-fedora-20261128/`. No filesystem driver or FUSE
runtime is bundled in the application package.

Completed runs:

- `20261128T072927Z-5625b883`: workspace build/check/tests **199 passed,
  zero failed, 15 ignored**; retained initial packaging failure.
- `20261128T125332Z-527e9c34`: valid upstream failure comparison and corrected
  native package build, using unchanged Rust binaries.
- `20261128T125803Z-d2f1a9d9`: verified RPM extraction/administrator prefix;
  NTFS first-four/old-metadata/namespace/window; external driver check/build,
  **28 passed/zero failed/zero ignored** unit tests; empty/prefilled native
  regressions with probe/daemon exits zero; trusted driver installation.
- `20261128T130243Z-26a23117`: NTFS layered reopen; three UFS2 native
  downloaded-payload lifecycles plus three directory-engine lifecycles; UFS2
  **44 namespace actions** and layered reopen. All normal closes pass.
- `20261128T130546Z-977d2ad7`: final receipt/content/resource audit passes and
  installs external-prerequisite notices. **1,117** package file/link entries
  reverified. Subsequent native observation verifies the runner lock is absent.
- `20261128T140035Z-3695db8a`: the process-identity supplement passes for all
  four retained NTFS fixtures before/after normal reopen: 16 owner workers,
  eight foreign workers and 32 denied operations. Current installed files and
  terminal resources were reverified after collection.

Final runtime remains kernel `7.3.4-300.fc45.x86_64`, boot
`f1a15c68-1685-4409-bfad-ffcf46c3c48f`, with SELinux Enforcing. Native NTFS3
module SHA256 is `c8774b51506e855f43f88167999670389a5b15f2539ead43645e741e12298d24`.
Actual creator loader resolution and prerequisite RPM integrity were checked.
No active vault mounts, mappings, loops, backends, authorization changes or new
shutdown hooks remain. Old 678/e927 CLI hashes are unchanged. The original
failed UFS2 backing still hashes to
`b260bb141c8e7438e868d6c82c56bff5311dcb8ebb4f4f41e73c18c423f7bfde`.
Closed new/failed fixtures, test factors and build caches remain deliberately
retained under the remote host-specific evidence root; future cleanup must
preserve failure evidence. Root has about 17.0 GB free; `/tmp` about 1.7 GB.
No engineering job remains active. No late-stage diagnostic was required.

### Evidence and scope limits

Authoritative collected evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/fedora/`.
`collected/final-audit.json`, per-case receipts, full source/package manifests,
runner records, `terminal-host-identities.json` and `evidence-index.json` map
each requirement to actual inputs/results. The public receipt/log archive has
432 entries and SHA256 `c540edfd9c1980fb48748bf40214e4194fb0d27feef012484a5661fafa87d116`.
It excludes raw images and generated credential bytes.

New permission/namespace acceptance is for file containers and the named
frontends/profiles: AES binary-keyfile native CLI routes, the retained LUKS2
helper create route, and fixed-profile password directory engines. Additional
cipher/password permutations, new physical-device cases and reboot campaigns
were not added. Earlier device/reboot results remain under their old artifact
identities; no fresh device or reboot pass is inferred. The corrected driver
was exercised through actual mapped block devices for the native encrypted
file routes as well as raw-file native controls. Some reused namespace receipt
names still contain `ntfs`; their recorded backing type, mapped source,
superblock version and daemon hash prove the UFS2 cases explicitly.

Fedora signature policy still rejects the unsigned development RPM; this is
the established extracted-RPM prepared-host qualification, not a system RPM
installation, signature-policy pass or public release. Kernel 7.3.6 is installed
but not boot-qualified; the retained 7.3.4 cohort was deliberately preserved.
FUSE-UFS remains an experimental external userspace prerequisite with a
documented local correction, not an upstream release or kernel patch. These
bounded results do not certify every filesystem feature or another host.
The identity-evidence supplement is closed; no user decision, peer approval or
unresolved required check remains in this assignment.
Main merge, cross-host integration, signing/public release and any later kernel
cohort migration are separate work.

### Evidence preservation before branch retirement

At the user's subsequent merge-and-close instruction, all 65 ignored worktree
files (360,167,918 bytes), including runner logs, recipes, manifests and frozen
source archives, were moved into the canonical checkout at their same relative
`target/host-finish-fedora/` and `target/remote-test/` paths. Every destination
file's size and SHA256 was verified. The private custody inventory is
`target/goal-validation/host-finish-20261128/fedora/worktree-retirement-files.json`.
The existing qualification evidence and its original indexes remain unchanged.

## Initial task-to-case ledger (historical preflight)

| Tag | Required case and admission gate | Initial state |
| --- | --- | --- |
| UFS2-UNLINK-CAUSE | Existing host FUSE-UFS source/pins; disposable raw 512 MiB 32768/4096 UFS2, unchanged namespace probe as UID 1300; syscall trace and foreground daemon wait/log | Pending ordinary reproduction |
| UFS2-ROUTE-RESOLUTION | Compare equivalent unmodified pinned upstream; confirmed userspace remedy with provenance, or evidenced limitation requiring scope agreement | Pending cause |
| UFS2-NAMESPACE-REQUALIFICATION | Native VeraCrypt inner plus gocryptfs/CryFS/Cryptomator backing, protected data and normal close; input-affected lifecycle/package gates | Held behind remedy |
| NTFS-CANDIDATE | Native Fedora RPM from frozen source; AES binary-keyfile LUKS1/LUKS2/privileged VeraCrypt CLI file creates and LUKS2 helper file create; UID 1300 private-root persistence and actual unrelated-user denials; independent old-root preservation | Pending build and runtime |
| NTFS-NAMESPACE | LUKS2/NTFS inner plus gocryptfs/CryFS/Cryptomator on NTFS3; eleven actions each, worker exit zero, protected bytes, normal close and reopen | Pending candidate |

These retained NTFS permission/namespace cases cover file containers. Historical
physical-device, other cipher, password/frontend and reboot receipts retain their
original artifacts; they do not establish execution of the new NTFS candidate.
No new cipher permutations or physical-device campaign is added.

## Observed preflight (historical)

SSH `adjutant@fedora-core-01` works; `sudo -n` succeeds. Kernel remains
`7.3.4-300.fc45.x86_64`; current boot is `f1a15c68-1685-4409-bfad-ffcf46c3c48f`.
No vault mounts, loop devices, mappings, relevant compiler/backend processes or
runner lock were found in the initial bounded inventory. The retained ext4 disk
serial `lrkf-fedora-store` and its round bind remain mounted. Failed originals
are preserved. RAM is 4,088,737,792 bytes with 4,088,393,728 bytes zram swap;
root has about 19.8 GB free, fixture storage about 10.2 GB. `/tmp` is a separate
2 GB tmpfs and will hold runner source/logs, not images or Cargo products.
Use one Cargo worker and the inspected warm cache; serialize host jobs.

The installed FUSE-UFS driver still hashes to
`237e0467fa4da053c721dd171b71243aee4c7e056a9b66054d6e4ed938c70f30`;
formatter SHA256 is `34ceb4eb7d6c91d74f3e345c63bb718c51b20a89184daabd0664cdc33b894bc3`.
No existing daemon coredump/journal entry establishes the historical exit cause.
The allocator assertion remains a hypothesis until actual daemon evidence.
Source review confirms `linux_workflow.rs` is identical to commit `4cdd3e6`.
The openSUSE reference is a base-plus-overlay reference, not a Fedora pass.

`dnf check-upgrade --refresh` found pending updates, including kernel 7.3.6;
maintenance is required before candidate freeze while preserving the qualified
7.3.4 module cohort. No maintenance has yet been applied in this checkpoint.

Private evidence:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/fedora/`.
Initial partial preflight stopped at absent `/srv/build`; the subsequent complete
bounded inventory and maintenance query are retained beside it. This was an
observation correction, with no fixture mutation or test result.

## Initial remaining work and custody (historical)

All five tags remain open. Only ordinary logs/source review, supported syscall
tracing and disposable reproduction are scheduled now. No deep-memory inspection
or kernel injection/debugging is currently needed or scheduled. Original failed
UFS2 fixture hashes/protected-after state remain historical and unproven as
documented in `NATIVE_FRESH_20261127/FEDORA_NAMESPACE.md`.

## Intermediate execution checkpoint (historical)

The current Fedora plan's independent repair authority was consumed from
`661ef6ccbd20f85629e6fbf6dd486ff66528ede3` as `834d6ba`. There is no peer
approval/ownership dependency. No deep-memory inspection or kernel debugging
was needed for the causal evidence below.

Maintenance run `20261128T072552Z-b8d6c95b` passed. All 21 offered package
updates were applied, retaining both installed old kernels and setting 7.3.4
as the default to preserve the qualified external-module cohort. New kernel
7.3.6 is installed but not boot-qualified; `needs-restarting` reports that its
utilization needs a reboot. Current runtime qualification remains explicitly
on 7.3.4. No fixture/storage migration or manual security-policy relaxation was made.

Installed-driver reproduction `20261128T072751Z-50e19858` captures the exact
failing `unlinkat(5, "child.bin", 0) = -1 EIO` before parent fsync. The actual
foreground FUSE-UFS process panics in `rufs/src/ufs/balloc.rs:125` and exits
101; the distinct namespace worker exits 1. Trace records fragment address
4176, release size 32768, block size 32768 and fragment size 4096. The old
assertion computes 1+8 <= 8 for a valid aligned full block. This confirms
the mixed-unit assertion cause in a new equivalent disposable layout; it
does not reconstruct the missing original daemon exit retrospectively.
The daemon automatically unmounted its owned endpoint; failed image and logs
remain retained, with no forced cleanup or original-fixture mutation.

Unmodified public upstream pin `ee5c4a447da98220a11edb69a225d51379afc4fb`
was rebuilt and compared in `20261128T125332Z-527e9c34`. The actual control
binary SHA256 is `49741d1b11fc49337d24ea508563f0bdab655903d248732d51c47f8a53cb47fc`;
it reproduces the same assertion/EIO and actual daemon exit 101. Two prior
comparison attempts (`20261128T073210Z-eafb50c2`,
`20261128T125159Z-181f24b8`) are **invalid upstream comparisons**: Cargo built
upstream into the runner target, while Make copied the retained patched
driver from a different target. Their raw receipts remain preserved. Explicit
`CARGO_TARGET_DIR` now binds the compiled and copied binary. Merely unchanged
source manifests did not establish executable provenance for those attempts.

The ready userspace correction was reviewed and consumed from Ubuntu commits
`b8e449b79fe76e3cf5c1b17f27f545bcd894c910`,
`02715713e1ec4b0aee894fcc6f8247d313e84b6c`, and
`100405a34c1632bcb7e313a513b169db18c34537` as
`e737d04`, `79fb5a8`, and `91a9de6`. It changes only the fragment-offset bound,
retaining the invariant and bitmap/counter logic. Public upstream inputs,
the three retained prerequisites, correction and BSD license are tracked in
`native/linux-ufs2/`. Fedora's native build/control/install remains required;
another distro's receipts are not Fedora acceptance.

Frozen Fedora product source `7417abca0266c2e7fd84a4bf48d5fa223b9fb775`
passes workspace build, check and tests in `20261128T072927Z-5625b883`:
199 passed, zero failed, 15 ignored. Packaging initially rejected the old
crypto envelope and old Cryptomator helper inventory. The corrected package
reuses the exact native crypto payload under a newly verified source envelope,
and the identified Debian e71 Cryptomator SDK whose Java sources are identical
to the frozen product. Gocryptfs/CryFS identities remain unchanged. No donor
Rust package or source overlay is consumed. Repackaging passes in
`20261128T125332Z-527e9c34` with no Rust rebuild:

- RPM SHA256: `ef30c5c848166140ce91b3ac18153dda95395f4293fd1ce0083ebe047f1c6fce`.
- Staging archive SHA256: `cf5b80999a0d6ac323f697564e10870000c146dcb6f707bebe43f7e8fdeb21fc`.
- Backend source/export identities: remote `package-v2/result.json` and its
  exact per-file binary manifests; collected private receipts archive.

Initial installed run `20261128T125719Z-924b88cb` stopped before extraction
because Fedora rejects the unsigned development RPM (`digests SIGNATURES NOT
OK`). This policy failure is retained. The established scope remains actual
RPM extraction plus verified administrator-controlled prefix, not a system
RPM installation/signature-policy pass. No `--nosignature`, policy exception,
signature fabrication or global package replacement is used. The corrected
controller records policy observations separately and verifies the exact
archive plus every extracted/installed payload manifest entry. Installed
runtime continuation: `20261128T125803Z-d2f1a9d9`.
