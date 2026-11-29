# Audit of host plans and executed filesystem work — 2026-11-29

## Conclusion

The plans and execution contain real scope/design and test-harness problems.
They should not receive blanket approval merely because their reports say
complete. The strongest problems are the DragonFly custom CryFS allocator and
authority framework, the insufficiently specified failure-test scope, and the
storage-test timeout policy. My original handoff helped permit those problems;
the statement that the agent alone chose the fixture was an incomplete account
of responsibility.

The ordinary Linux permission/namespace qualifications have substantially better
bounded scope. Their failures, corrected comparisons and later evidence supplements
must remain distinguishable. FreeBSD/macOS guardian integration was explicitly
assigned, but represents substantial custom userspace infrastructure, not just
calling an OS command. NetBSD still has an unfixed native NTFS close limitation.
None of these observations changes a finalized filesystem-support score.

This audit changes no product, plan, test, driver, kernel, mount or VM state.
It does not authorize another test campaign, reopen completed pairs, or declare
that a missing recorded field is a product regression. The separately active
DragonFly incident investigation belongs to its existing owner.

## Scope, snapshots and method

- Reviewed all eleven host handoffs: six Linux distributions, four BSDs and
  macOS. They assign 45 OS/filesystem pairs and 108 named tasks on ten hosts.
  OpenBSD is explicitly a no-work placeholder. All eleven plan hashes and task
  sets match the manifest. Windows remains excluded.
- Main source snapshot: `b37c30ea0ac20b5d83fd85c9906d22debcc1e30d`.
  DragonFly began at `1e64063`; its incident-documentation commit
  `36fbfe372f2306235dfdd86c50b7920ef3c521de` arrived during this audit. The latter
  changes documentation, not the installed candidate. Uncommitted DragonFly
  harness repairs were inventoried separately and are not validated fixes.
- Compared the original handoff, later independence/debug-order revisions,
  filesystem task lists, qualification benchmark, kernel-scope reconciliation,
  execution reports, follow-up plans, retained failures and integration records.
  Included the NetBSD close-investigation plan, DragonFly remaining-work plan,
  invention archive and incident report, and deferred macOS interoperability notes.
- Indexed 346 changed source/document files across main and the DragonFly
  branch, including 171 Python files. Reviewed the execution/acceptance paths
  for each test family, stacking, ordinary/failed close, resource guards,
  privilege controls, upstream attribution and package/frontend claims.
- The evidence census read 7,186 regular files and all regular members of 149
  retained archives: 80,549 archive members. It parsed 1,820 standalone JSON
  documents and 3,867 archived JSON documents, recording 23,219 structured
  status/exit observations. These figures include repeated copies, package
  metadata and source snapshots; they are **not counts of distinct tests**.
  Two JSON-suffixed historical observations are not valid single JSON documents:
  Ubuntu's `preflight/ufs2-inputs.json` contains trailing output, and openSUSE's
  `validation/ufs2-held-harness-checks.json` is a retained traceback. They were
  preserved as raw observations, not counted as passing structured acceptance.
- Independently matched 133,426 source-manifest file-hash entries to their
  named Git commits. These include duplicates across runs. There was no source
  mismatch in that correlation. Matching source is not proof that a particular
  executable was compiled from it; Fedora's invalid comparator demonstrates why.
- Rehashed archive contents and checked named receipt/log hashes. The private
  record distinguishes direct path matches, bytes found after relocation, and
  remote-only evidence. Read-only SSH additionally checked 220 remote paths on
  Debian, openSUSE and macOS, closing 381 unresolved hash references; all matched.
  Two DragonFly bulkfree-log references could not be checked remotely during
  its incident. Coordination bookkeeping is separate from runtime acceptance.
- Obtained read-only host/process/mount/resource observations from all nine
  reachable assigned hosts. OpenBSD was not accessed. DragonFly's configured
  hostname failed DNS resolution; libvirt still reported the domain running and
  no interface lease. This is not evidence that it powered off or recovered.
  Its incident report independently records direct-IP access and stalled commands.
- Fresh read-only file hashing also verified all 27 named CLI/helper/desktop
  binaries against their recorded qualified candidates on those nine hosts.
  This includes NetBSD's isolated close candidate, not an assertion that its
  global package was upgraded. It does not requalify runtime behavior at main HEAD.
- A final rehash at 2026-11-29 03:19:50 UTC found all 7,186 inventoried files
  still present and unchanged. Later additions by the ongoing incident owner
  are outside that frozen census; this is not a continuously updated incident report.

Private, Git-ignored audit data and scripts:

`target/goal-validation/all-host-plan-test-audit-20261129/`

Important files: `inventory.json`, `plan-task-coverage.json`,
`source-inventory.json`, `evidence-census.json`, `case-observations.json`,
`source-correlations.json`, `receipt-log-correlations-final.json`, per-host
archive/hash inventories, host observations and live-product hash checks.
All 108 task names and all 45 assigned pairs are enumerated in the coverage file.

This is a comprehensive scope/evidence audit, not a claim that every line of
every compiler log received manual semantic review, an independent rerun of every
case, or a formal security review of every native adapter. Successful archived
tests remain scoped to their actual package, host, provider and workload.

## Findings across plans and tests

### A. The original DragonFly plan explicitly permitted an inappropriate custom design

`dragonflybsd.md`, execution step 4, names a proposed prelocked-key
arena/bootstrap and says, “If selected, prove key memory locking/wipe/lifetime/
exhaustion and no-fork assumptions”. Its other steps call for a trusted broker,
FUSE-FD handoff and missing Cryptomator provider implementation. Those are
specific implementation directions, despite the same file's general prohibition
on overengineering or a large bespoke replacement system.

The archived design actually replaced CryFS's allocator with a Lurker-written
locked pool and privileged bootstrap. It also introduced custom close authority,
broker/provider machinery and substantial integration tests. Ordinary public
syscalls and unchanged cipher algorithms do not make that a proven upstream
integration. The plan should have required an eligible established route or a
bounded limitation disposition instead of inviting this invention.

This was not merely hypothetical. See the DragonFly branch's
`DIRECTIVES/INVENTIONS/20261128-dragonfly-directory/DESIGN.md`, source samples,
withdrawal patch and verification receipts. The user explicitly ordered archival
and withdrawal. The later user instruction retained the block-publication fix and
startup allowance while excluding the custom allocator from this session.
The corresponding old prototype passes cannot qualify the current release route.

The retained project session directly records those user instructions at
2026-11-28 15:57:53, 16:02:23 and 17:33:43 UTC. The archive is evidence of work
performed, not an instruction to reactivate it.

### B. Failure coverage was broad enough to expand without a concrete experiment contract

The common handoffs say relevant lifecycle failures apply, while also prohibiting
unrelated stress/fault campaigns. They do not consistently specify the precise
failure, layer, technique, fixture topology, termination behavior and stopping rule.
That leaves a material interpretation gap. Merely being inside an assigned
OS/filesystem pair does not justify every imaginable fault test.

The original DragonFly host plan does not explicitly name an ENOSPC experiment.
However, the later agent-authored `DRAGONFLY_REMAINING_20261129.md`, introduced in
`ba98ec7`, **does explicitly list relevant backing I/O/full-storage failures**.
It also describes reusing the already-qualified outer encrypted backing and
verifying outer close/reopen. My earlier response checked only the original
handoff and therefore omitted an important part of the plan history.

The user had requested a detailed remaining-work plan and continuation. That
context must be retained; the evidence does not justify categorically declaring
every later failure check unauthorized. It also does not turn this particular
two-encryption fixture into a user requirement.

### C. Stacked encryption is widespread fixture machinery, not a required user workflow

The directory-backing tests commonly use:

`directory engine -> selected backing filesystem -> outer block encryption`

This can establish genuine backing-filesystem operation through an existing
container fixture. It does not prove that users need double encryption, qualify
all combinations, or justify adding the outer layer to every diagnostic.

| Host | Recorded stacking in this completion work | Assessment |
| --- | --- | --- |
| Arch Linux | Three NTFS-backed directory vaults inside a LUKS2 container | Reuses a retained backing fixture; no full-storage campaign assigned or found |
| Debian | Directory vaults inside LUKS2 NTFS/HAMMER2/UFS2 backings | Exact four-scope supplements; outer reopen checks add fixture-dependent work |
| Ubuntu | NTFS-backed vaults; UFS2 vaults on a LUKS2 backing | Targeted permission/driver qualification, not a double-encryption feature |
| Fedora | NTFS/LUKS2 vault backing; UFS2 directory scopes reuse a VeraCrypt container | Actual backing/provider identities distinguish the methods |
| openSUSE | Three directory engines inside LUKS1 backings across ten filesystems | Broadest Linux supplement: 40 namespace scopes; later hierarchy checks followed from this fixture choice |
| Gentoo | Three NTFS-backed directory vaults inside LUKS2 | Retained NTFS-only scope |
| FreeBSD | Cryptomator inside GELI file/device backings; layered configured-shutdown cohorts | Explicitly assigned layer/shutdown integration; not a universal requirement to combine encryption engines |
| NetBSD | CryFS inside CGD-backed filesystems | Retained native-plus-directory scopes; ZFS CGD reboot is a separate explicit task |
| macOS | gocryptfs/ext4 and CryFS/exFAT on encrypted Apple image backing | Targeted native-backing controls; no power-loss test on Buran |
| DragonFly | Directory engines inside LUKS1 backing containers; later full-storage UFS1 case | Unnecessary outer encryption for isolating this capacity test; additional diagnostic variables |

Native filesystem selection must remain distinct from an encryption method.
UFS1 is not the second encryption layer. Plaintext I/O through gocryptfs and
block encryption through LUKS1 are the two encryption operations in the incident.

Requiring a stacked fixture to reopen coherently is reasonable once it is used.
It also creates work that a plain backing fixture would avoid. Those extra
checks should not silently become a product feature or a new universal benchmark.

### D. The DragonFly capacity adapter bypassed the harness's normal entry validation

At `b9841ea83ad17d16402fa6df4da8e18a95ebbe65`, `backing.py` parses gocryptfs
options without forwarding the shared `--full-storage` flag, then directly calls
`Suite.run_full_storage()` based on its own flag. The shared
`validate_full_storage()` explicitly rejects directory backends when that flag is
set. Thus the wrapper did not run the command-line validation that normally
excludes this combination. This is an entry-path/design problem, not a claim of
malicious intent or proof that the bypass caused the guest stall.

The mounted-capacity guard did run. It first caught a real fragment/page-unit
conversion error; the native adapter correction was then tested. The later
stalled case passed that guard. Capacity checking and safe experiment lifecycle
are separate requirements.

The original shared suite also locates its reports/logs under its `--root`.
The adapter supplied the backing mount as that root, placing evidence on the
filesystem deliberately being filled. That can impair observations at the exact
failure boundary. The prepared relocation fix is untested, not an incident fix.

### E. Timeout handling is a shared hazard, not only a DragonFly issue

Main `scripts/remote-test/runner.py::terminate_group` sends process-group TERM,
waits five seconds, sends KILL, then calls `process.wait()` with no timeout.
A storage syscall blocked in the guest kernel may not exit in response. The
claimed bounded stage can therefore leave an indefinitely blocked controller.

Some storage controllers correctly retain uncertain workers/mounts rather than
force cleanup. An outer runner can still undermine that policy by signaling the
whole group. The distinction between cancelling a compiler and observing a stuck
storage operation is not consistently represented in the shared execution model.
The incident records the real manifestation of this behavior on DragonFly.

This audit did not exercise timeout or signal behavior on any host. It found no
equivalent full-storage stall in the other completion recipe families. Older
project rounds contain their own ENOSPC tests; that statement is not “other
hosts have never run full-storage tests”.

### F. Small capacity does not isolate a guest-kernel failure

The 384 MiB fixture bounds filesystem capacity, not shared guest buffers, FUSE
workers, memory pressure, filesystem locks or shutdown progress. Earlier retained
failed mounts/workers further confound the DragonFly workload. A bounded image
on the system filesystem is not an independent failure domain.

The confirmed incident observations are FUSE unlink waiting for a buffer lock
and HAMMER2 syslog writes waiting for buffer pressure to drain. ENOSPC/recovery,
normal close and cause remain unproved. There is no basis to name double
encryption, gocryptfs, UFS1 or HAMMER2 as the sole cause.

The later DDB work is separately user-directed incident diagnosis. The retained
session records “debug deeply, document ... then fix it” at
2026-11-29 02:58:43 UTC. It should not be misrepresented as an original mandatory
test, forbidden new kernel patch, or successful recovery. The incident owner is
still investigating; this audit neither duplicates nor interrupts that work.

### G. Passing primitives and aggregate jobs have repeatedly supported overly broad claims

Confirmed examples in the retained record:

- Fedora's first two “unmodified upstream” controls compiled into one Cargo
  target and copied a different retained binary. They are invalid comparators.
  The later explicit target-bound comparison supersedes them; it does not make
  the earlier attempts valid.
- Debian's original final audit omitted desktop storage acceptance. Later
  frontend work and a stronger audit were recorded. Subsequent user GUI-scope
  clarification is also recorded; it must not be silently reversed by this audit.
- NetBSD initially qualified replacement ZFS fixtures before completing the
  specifically assigned original-fixture continuation. The claim was retracted;
  original recovery/continuation and ordered supplements followed.
- Arch's actual foreign primary GID was omitted from its worker receipt.
  The denials passed; the documentation cannot claim that missing field was
  captured. This is not evidence of a new NTFS privacy defect.
- macOS's ext4 comparator ultimately uses pristine upstream with native macFUSE,
  while the product uses FSKit. It is not a pristine same-FSKit comparison.
  The report records the user's acceptance of that bounded difference.
- Fedora's unsigned development RPM was extracted into a protected prefix after
  signature-policy rejection. That validates the prepared prefix, not a successful
  system RPM install, signing policy or public release.
- NetBSD's close candidate is a stripped development-profile package installed
  in an isolated prefix, not a fresh optimized-release/global-package install.

No result of a helper call, unit test, window launch, direct engine, ABI probe,
or diagnostic collection should be relabeled as another category of test.

### H. Custom userspace integration needs an architecture judgment too

The FreeBSD and macOS plans explicitly require guardian/bootstrap/worker/core
integration. Their large source additions are not tests invented spontaneously
by the executing agents. The plans themselves accepted that engineering burden.

Reviewed new FreeBSD patches affect host userspace tools/lifecycle and VeraCrypt
flush handling. The macOS adapter changes use existing library syscalls and host
integration. Linux UFS2's correction is in a userspace Rust driver. The new diffs
do not establish a new boot-kernel or embedded-kernel ABI patch in this round.
Preserved dirty NetBSD/OpenBSD kernel experiments remain excluded WIP and were
not adopted by this audit.

Nevertheless, “uses public syscalls” does not automatically mean “minimal OS
wrapper”. FreeBSD's new core guardian module alone exceeds 1,400 lines, with
additional native services/workers/protocol tests. macOS also adds substantial
guardian/service integration. Those routes need to be judged against the user's
proven-techniques/maintenance boundary, separately from whether their recorded
tests pass. This audit identifies that architectural concern; it does not assert
that all such code is forbidden, upstream-provided, or equivalent to the withdrawn
CryFS allocator. Their established driver/library provenance and actual scope
must remain explicit.

### I. Execution plans and chronological reports are no longer fresh launch prompts

Many original handoffs still tell a new instance to execute tasks subsequently
completed. The manifest's `execution_started: false` describes plan preparation,
not current execution. Reports mix old blockers and later closeout; several
integration notes supersede “no merge performed” statements in older sections.

The DragonFly remaining-work plan additionally accumulated extensive duplicated
report history. A reader must reconcile the original goal, follow-up plan,
withdrawal/resume decisions and current incident. Repeating an old task list is
not a safe way to determine current work.

Future execution should receive an explicit remaining-only assignment based on
the current results and user decisions. This is a documentation/design finding,
not authorization to relaunch completed matrices or rewrite plans during this audit.

## Host-by-host review of actual test families

### Arch Linux — NTFS

Assigned: `NTFS-CANDIDATE`, `NTFS-NAMESPACE`.
Recorded tests: native package/build; LUKS1/LUKS2/privileged VeraCrypt CLI plus
LUKS2 helper fresh-create flows; 48 foreign denials; separate old-metadata opens;
native NTFS and three directory-backend namespace scopes, 44 actions; normal
reopens, protected hashes, installed provenance and resource inventory.

Assessment: appropriately targeted. No new NTFS kernel, full-storage, power-loss,
device/cipher expansion or GUI-callback campaign was required/claimed. The exact
primary-GID evidence omission remains explicit. The outer encrypted backing is
fixture reuse. See `results/archlinux.md` and `archlinux/{privacy,namespace}.py`.

### Debian — NTFS, UFS2, HAMMER2

NTFS: the same four fresh routes, old-metadata preservation and four namespace
scopes. HAMMER2: four scopes on the existing official 7.3.4/matching module cohort,
then restored default 6.12. UFS2: installed/upstream panic reproduction, syscall
and actual daemon-exit capture, a minimal fragment-bound correction, native
regression and four installed product/backing scopes. Twelve scopes/132 namespace
actions span the three filesystems. Later frontend closeout is recorded separately.

Assessment: reproductions and userspace repair are directly tied to assigned
failures; no novel kernel repair. Reusing the existing alternate cohort was
explicitly assigned, not a new custom-kernel campaign. Initial completion and
frontend-audit omissions are documented corrections, not reasons to rerun the
entire matrix. The report records later GUI exclusion and acceptance of
helper/native operations. See `results/debian.md`, `debian-plan-reread.md`,
`debian-frontend-closeout.md` and the diagnosis/candidate controllers.

### Ubuntu — NTFS, UFS2

NTFS: four fresh routes, 48 denials, old-root preservation, four namespace scopes,
helper/package/window checks; a narrow explicit UID/GID supplement followed.
UFS2: installed and unmodified-upstream controls, an allocation-equivalent bounded
prefill, driver panic attribution, userspace repair and four installed namespace/
payload/backing scopes. Diagnostic cleanup after failure is separately labeled.

Assessment: targeted repair/requalification. The 32 MiB allocation prefill
reproduces a concrete address-range assertion, not an ENOSPC or new kernel
stress campaign. An initial small case passed, then its harness wrongly waited
for an expected crash; the failed expectation remains preserved. The equivalent
upstream control, not every incomplete Cryptomator attempt, supports attribution.
See `results/ubuntu.md` and `scripts/host-finish-20261128/ubuntu/`.

### Fedora — NTFS, UFS2

NTFS: four fresh workflows, old metadata, four namespace scopes, layered reopens,
installed window/package and explicit identity supplement. UFS2: installed panic,
corrected upstream comparison, empty/prefilled native regression, three native
crypto payload routes, three directory payload routes and four namespace scopes.

Assessment: relevant work, with the important invalid-comparator and extracted-RPM
limitations above. The fragment-unit correction is a local **userspace driver**
patch, not an upstream release or invented kernel behavior. The 7.3.6 kernel was
installed, but qualification stayed on 7.3.4. Do not claim new-kernel qualification.
The external FUSE-UFS writer retains its upstream experimental-write/data-loss
warning. Passing these cases is functional evidence, not a production-reliability
or maturity certification. This audit does not revise its finalized capability
rating or independently establish its present upstream maintenance status.
See `results/fedora.md` and the `fedora-*` controllers.

### openSUSE — ext4, Btrfs, XFS, APFS, UFS1, UFS2, HAMMER2, NTFS, exFAT, ZFS

Each filesystem has native-plus-three-directory namespace scope: ten groups,
40 scopes and 440 actions. NTFS also has four fresh privacy routes and old-root
preservation. XFS/APFS/UFS1/HAMMER2 have targeted foreign-access checks. UFS2
has local applicability failure, native repaired-driver controls and the prepared
representative permission sample. Later hierarchy/identity checks close the
earlier supplement's missing whole-backing reopen and GID evidence.

Assessment: the large namespace count follows the explicit ten-filesystem
assignment, not a newly invented all-cipher matrix. The later 40-scope hierarchy
reopens are a concrete cost of the stacked fixture design. No new full-storage,
device/cipher, reboot or kernel-debugging campaign was found in these completion
recipes. Earlier peer-owner blocking text was superseded by independent authority.
See `results/opensuse.md`, `recipes/opensuse-*` and the final acceptance/audit.

### Gentoo — NTFS

Four fresh routes/48 denials, two old-metadata opens, four namespace scopes/44
actions, native Portage package verification, strict helper path and real desktop
window. Native build/unit checks and the temporary-path/package-cache guard
failures are recorded separately.

Assessment: targeted NTFS-only work. The verified work-disk expansion is build
resource management, not a new filesystem test. No new driver/kernel, ENOSPC,
reboot or extra cipher/device campaign. Window rendering is not GUI storage
interaction. See `results/gentoo.md`, `gentoo-audit.md` and `gentoo-recipes/`.

### FreeBSD — ext4, Btrfs, XFS, UFS1, UFS2, HAMMER2, NTFS, exFAT, ZFS

Btrfs/XFS: service/dummy primitives, real worker/transport/provider controls,
core encrypted file/device Create/read-write/namespace/privacy/close/recovery,
installed package/helper/desktop and configured reboot. The other seven
filesystems: genuine Cryptomator pilot followed by individual GELI file/device
backing tests, package/frontend qualification and shutdown coverage.
ext4 additionally has preserved-image native/product refusal diagnosis.

The two configured ordinary-shutdown cohorts contain 43 and 18 mounts. These
are **not power-loss or kernel-injection tests**. The broad shutdown requirement
was explicit in the plan. The measured shutdown watchdog/service dependency
configuration is part of the qualified route; stock shutdown is not implied.
Damaged historical ext4 was never silently repaired into a pass; its later purge
is recorded as user-directed. Package/watchdog documentation omissions were
subsequently closed.

Assessment: materially larger custom integration, but assigned rather than
agent-invented test scope. No new full-storage campaign found here. The source
and test burden merits the architecture review described in H. The configured
reboot proofs do not establish abrupt-power-loss durability. See
`results/freebsd.md`, `AUDIT_FREEBSD_20261128.md`, and
`scripts/host-finish/freebsd/`.

### NetBSD — ext4, UFS1, UFS2, HAMMER2, NTFS, exFAT, ZFS

ext4/UFS1/UFS2/HAMMER2/NTFS: native CGD plus CryFS backing deletion/reopen
scopes. exFAT: CGD only, preserving the settled CryFS exclusion. ZFS: original
fixture identity/alias continuation and configured encrypted-CGD ordinary reboot.
Replacement-fixture evidence was not allowed to close the original task.

The later explicit close investigation compares immediate/delayed native NTFS,
stock versus access-corrected libraries, and CLI behavior. NTFS first-close EBUSY
remains **unfixed**, with explicit ordinary cleanup retries kept distinct.
Twelve baseline UFS1/CryFS closes did not reproduce the prior process-identity
refusal; a small existing-wait interpretation correction was then built and
validated without proving the historical incident's exact cause.

Assessment: the revised follow-up correctly cut mandatory 30-cycle/100-child
campaigns and new monitor/retry machinery from its earlier direction. Existing
`pstat -vn` inspection was explicitly last-stage; it is kernel-state reading,
not a new injected kernel fix. Recovery import of original ZFS used an explicitly
labeled forced **recovery**, never a normal-import pass. The report/code records
user authorization for it; that host's original approval transcript was not
independently available in this audit. Global test-host authority alone should
not be mistaken for a normal-workflow success criterion.

The current root observation has about 1.06 GiB available. That is below the
plan's usual 2 GiB build reserve and requires remeasurement before another build;
this audit does not attribute the present usage to a particular agent or alter it.
See `results/netbsd.md`, `NETBSD_CLOSE_INVESTIGATION.md`,
`results/netbsd-close-investigation.md` and `recipes/netbsd/`.

### macOS — ext4, Btrfs, XFS, APFS, exFAT

APFS: native owners policy and actual foreign-user checks. ext4: gocryptfs rmdir/
AppleDouble boundary, configured versus pristine native control, normal-close/
reopen and namespace results. exFAT: CryFS chmod-boundary reproduction, userspace
correction and pristine/corrected comparisons. Btrfs/XFS: native guardian/worker
controls, VeraCrypt decrypted-file product integration, payload/namespace/privacy/
busy/failed-close and installed CLI/package qualification.

Later native-only policy qualification records 80 CLI checks across VeraCrypt,
gocryptfs, CryFS and Cryptomator; targeted ext4/exFAT closing checks followed.
The final batch explicitly excludes desktop interaction per the report's user
clarification. Earlier callback/window work remains historical evidence, not a
reason to restore a GUI gate. Six negative-test guardians intentionally remain
without owned plaintext mounts/crypto; they are retained failure custody, not
successful normal closes or an entirely process-free host.

Assessment: real passing local workflows, with important limits: no Buran reboot,
new USB campaign, actual power-loss proof or full macOS/Linux round trip.
Physical Btrfs/XFS and VeraCrypt flush forwarding remain explicitly deferred
future investigations. Source review found an unregistered fsync callback in the
reviewed VeraCrypt macOS pin; it did not establish a runtime data-loss failure.
The pristine ext4 comparator's transport differs, as described above.
See `results/macos.md`, `results/macos-integration-20261129.md`, native controls,
and `DIRECTIVES/FUTURE_WORK/MACOS_LINUX_INTEROPERABILITY/`.

### DragonFly BSD — ext4, UFS1, HAMMER2, NTFS, exFAT

Separate historical withdrawn prototypes from the resumed ordinary integration.
The former include allocator/key-owner controls, custom broker/close/provider
tests and staged backing pilots. Their success does not qualify the resumed
product. The current Go product records five encrypted-backing batches with
24 checks each, helper/recovery/package controls and native capacity controls.
CryFS still has its upstream caller mlock constraint without the excluded
allocator. Cryptomator's eligible provider/product route remains unfinished.
Device, reboot and broader installed qualification remain incomplete.

The UFS1 full-storage attempt is **unfinished**, not a confirmed ENOSPC/recovery
pass. Its page-unit guard first exposed a separate real adapter error; the
later corrected run stalled in native filesystem waits. Reports/evidence on the
filled backing and the runner timeout are confirmed harness defects, not proven
root causes. Current diagnosis is separately authorized and ongoing.

Assessment: this host contains the clearest plan-design failure and actual
unnecessary test-fixture complexity. It also contains useful, bounded native
observations that should not be discarded. Keep the native LUKS1/VeraCrypt
filesystem qualification closed under its original scope; do not infer that the
unfinished directory engines or the later incident requalify or invalidate
every native pair. See its branch's result report, remaining-work plan, invention
archive and `DIRECTIVES/INCIDENTS/20261129-dragonflybsd-full-storage/README.md`.

### OpenBSD — no assigned work

The plan assigns no filesystem, maintenance, test or new diagnostic campaign.
No new OpenBSD completion case was identified in this handoff's evidence root.
Preserved local experimental files are not evidence of an executed assigned job.
This audit did not access the host or reopen its finished assessments.

## What the evidence supports, and what it does not

The evidence supports the named ordinary workflows and the documented repairs
within their actual artifact/cohort/source-kind scopes. It does not support a
blanket claim that every OS/filesystem/encryption combination, latest main build,
desktop interaction, new kernel, power-loss behavior or physical device has been
qualified. Source integration tests and installed storage tests remain different.

Later user scope decisions are reported where recorded. The DragonFly decisions
were additionally checked against retained user messages. Several other host
scope exceptions are supported here by their committed reports and receipts,
not independently recovered original chats; this is an authorization-evidence
limit, not proof that authorization was absent.

The useful next change to execution practice is an explicit experiment contract
for each remaining failure case: the product behavior under test, why ordinary
tests are insufficient, simplest fixture, actual layer being faulted, evidence
storage outside that layer, bounded observation/retention policy, and a stopping
rule. Reuse the reviewed harness through its supported validation path. Avoid
adding a new framework to satisfy the contract. Any architecture or scope
expansion remains a user decision. This audit itself implements none of those
changes and launches no new live test.
