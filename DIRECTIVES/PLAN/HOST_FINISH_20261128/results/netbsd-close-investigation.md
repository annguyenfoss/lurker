# NetBSD close investigation: execution and remaining limitations

Date: 2026-11-28. Host: `adjutant@netbsd-core-01`, NetBSD 11.1 GENERIC amd64.
Plan: `../NETBSD_CLOSE_INVESTIGATION.md`. Evidence run: `20261128-netbsd-close-04`.
Product correction: `438b88e21d3fa00dde6c8671f7ccf5b75def60ec`.
Harness revisions through `09c17cc` contain no additional product changes.

| Issue | Investigation outcome | Repair status / still unresolved |
| --- | --- | --- |
| NETBSD-NTFS-CLOSE | First EBUSY reproduced outside Lurker with both the installed access-corrected libraries and pristine upstream outer-stack libraries. No applicable upstream remedy qualified in the bounded review. | **Unfixed native limitation.** Candidate CLI also fails the first outer close. Ordinary explicit cleanup retry succeeded. Exact kernel reference/branch remains unproved. |
| NETBSD-CRYFS-EXIT-IDENTITY | Twelve baseline UFS1/CryFS closes did not reproduce the historical refusal. Upstream source establishes an exiting process state with omitted birth fields which the existing Lurker close wait rejected immediately. | **Partial: application interpretation corrected and candidate validated.** The original incident's process/state was not captured; this correction is not proof that its precise cause is fixed. |

The bounded investigation is finished under the plan's stopping rule. That does
not mean both defects are repaired. No new kernel work, automatic retry,
replacement process monitor or recovery protocol was introduced. The prior run
03 report, original ZFS/reboot qualifications and support ratings are unchanged.

No further eligible repair is currently identified within Lurker's upstream-based
scope. Reopen the CryFS investigation if the original refusal recurs with useful
process/query diagnostics; reconsider NTFS when an applicable upstream remedy
becomes available. These are conditions for new work, not queued implementation
tasks or promises that either remaining uncertainty can be resolved by Lurker.

## Evidence and fixed inputs

Private local evidence root `E4`:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/netbsd/20261128-netbsd-close-04`.
Collected native receipts are under `E4/cases`; dispatch outputs are under
`E4/logs`. `manifests/collected.json` authenticates 153 collected files. All
153 hashes and the copied native package hash were verified. The terminal
cleanup receipt is separately in `validation/terminal-cleanup.json` and
`logs/terminal-cleanup.json`, because it was produced after normal work-disk
unmount. `validation/task-results.json` records the two separate outcomes.

Baseline installed source was `8e09ac8779bfd022bff05a8753d351db5611a552` at
`/opt/lurker-native-fresh-20261127-netbsd/installed-8e09ac8`. The boot stayed
`1795878234`, with two CPUs, 4 GiB RAM and no swap. One storage controller ran
at a time. Tests used owned clones/new fixtures, retaining original NTFS,
exFAT and ZFS images and parameters byte-identical to the run 03 final hashes.

NTFS-3G was pkgsrc `fuse-ntfs-3g-2026.2.25`, executable SHA256
`a9a90658baa6cd9d4e06269c1064cab91b7393a888097682507e379b34ce78ab`.
CryFS stayed SHA256
`e1b3f3c9663acdf3c933e0d40dbb352ccd279ac28b7b8cd135ee2413a8b5c7e8`.
The installed perfuse/puffs/refuse cohort already includes the previously
qualified access patch. It was not replaced or changed during this investigation.
Exact source, library and original-fixture hashes are in
`cases/final-inventory.json`; upstream review downloads and hashes are in
`build/upstream` and `manifests/upstream-{review,options}.json`.

## NTFS assessment

All full-workload trials exercised namespace deletion, protected content hashes,
three CryFS mount/close/reopen cycles, and outer namespace absence/content checks.
Namespace operations ran as UID/EUID/GID/EGID 1300, supplementary groups `[1300]`.
Direct-native trials required CryFS's actual natural successful child exit before
outer unmount. First failures and successful later closes remain separate results.

| Run 04 trial | First outer close | Later explicit close | Evidence under `E4/cases` |
| --- | --- | --- | --- |
| Native NTFS, no CryFS workload | 0 | Not needed | `ntfs-idle/native.json` |
| Native full workload, five seconds before first unmount | 0 | Not needed | `ntfs-delay/native.json` |
| Native full workload, immediate unmount | 1, EBUSY | 0 | `ntfs-immediate/native.json` |
| Native full workload, pristine upstream outer-stack libraries | 1, EBUSY | 0 | `ntfs-stock/native.json` |
| Installed candidate CLI, full workload | 1, EBUSY | 0 | `ntfs-candidate/cli.json` |

The stock control uses authenticated original library backups in a private,
root-controlled loader directory. Actual provider/perfused process maps confirm
the stock libraries loaded; this is stronger than an `ldd` prediction. Stock
puffs SHA256 is `081148a2fbcd930eed29154075bc33765e3565312f63c7ac9fc13c72fb8a8fe7`,
perfuse `73eec93836de5cdda2bc51c7d8c3f5b692c1cdee4c866cbb62cdfca2592fee0e`,
refuse `2ece90a2452a6a7dc5516925efe13dbdb47cb62197d50a24ad8302eaf5017b14`.
No global library installation was performed. Syscall traces for the immediate
and stock failures show ordinary `unmount(path, 0)` returning errno 16.

This establishes that Lurker and its access patch are not necessary to produce
the NTFS first-close failure. The delay result supports a timing-related lead;
it does not establish a reliable delay or isolate elapsed time from effects of a
failed unmount. The quick explicit retries were not a matched five-second timing
experiment. Existing run 03 vnode observations remain supporting evidence, not
proof of the exact kernel cause. An empty application FD listing cannot exclude
kernel references.

Review covered NetBSD stable/trunk unmount, puffs and perfuse history, current
pkgsrc packaging, NTFS option handling and documented libfuse cache options.
The relevant perfuse reclaim2 change is already present; no matching repair was
identified. The inspected pkgsrc recipe selects the installed 2026.2.25 version;
this is not a claim that no newer upstream release exists. Generic libfuse cache
options did not establish an applicable remedy for this NTFS front end, so no
blind flags or upgrades were applied. A similar historical upstream report is
context, not proof of the same cause or an applicable repair:
https://mail-index.netbsd.org/current-users/2014/08/03/msg025512.html

No demonstrated retained Lurker consumer or eligible upstream repair was found.
Further kernel reference hunting would not change the current permitted action.
NTFS therefore remains explicitly unfixed. The harness's recorded explicit
cleanup retry is an observation, not a new supported automatic retry procedure.

## CryFS assessment and application correction

Four baseline UFS1 fixtures completed three CryFS close/reopen cycles each:
`ufs1-a`, `ufs1-b`, `ufs1-c`, `ufs1-d`. The first two and last were sampled through
public `KERN_PROC2`; `ufs1-c` was an uninstrumented control. The first three used
a smaller protected body; `ufs1-d` restored the original-sized protected body and
outer-plus-inner namespace workload. All twelve normal closes passed without
retry. Nine sampled closes captured no incomplete native birth fields. Neither
these passes nor the sampler establish that the old race is gone.

Upstream `sys/sys/proc.h`, `kern_proc.c` and `kern_exit.c`, byte-matched to the
host's source, distinguish process `p_realstat` from LWP `p_stat`. `SDYING=3`
and `SDEAD=6` belong to `P_ZOMBIE`; `fill_kproc2()` omits the user/birth fields
in those states. Lurker's old query rejected that incomplete identity immediately
even inside its existing backend/supervisor exit wait. Relevant upstream inputs:
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/sys/proc.h
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/kern/kern_proc.c
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/kern/kern_exit.c

Commit `438b88e` corrects this interpretation only inside the existing close wait.
An incomplete query with those documented process states remains pending within
the unchanged 15-second deadline. It does not prove death or authorize recovery,
signaling or outer detach. General identity snapshots remain strict; other
incomplete identities/query failures remain errors. Birth mismatch handling,
mount ownership checks and successful backend/supervisor exit requirements remain
in place. This uses upstream's existing fields, without a native/kernel change.

The new native unit test covers the documented exiting states, strict-snapshot
refusal, invalid live birth fields, terminal absence and changed birth. The
existing real-child native test covers live/zombie/reaped observation. Existing
tests also check query errors versus definite absence and missing/failed exit
receipts. The unchanged deadline was reviewed; persistent exiting state was not
held for 15 seconds in a live fault-injection test. No failing historical
process/query was captured, so incident causality and universal reliability
remain unproved.

## Candidate build and installed validation

All builds/tests ran on NetBSD from frozen product source `438b88e`. Native
`cargo check --workspace` and `cargo test --workspace --no-fail-fast` passed:
**139 passed, zero failed, five ignored**. The ignored desktop callback test was
then explicitly executed against the installed candidate helper and passed.

| Candidate validation | Actual result |
| --- | --- |
| Installed CLI, UFS1 outer/inner namespace and protected-body workload | Three normal CryFS closes, successful reopen/hash/absence checks, no unexpected retry |
| Real busy negative control | Owned login-user child held inner cwd; close refused, mount identity stayed unchanged; child released/reaped, subsequent normal close/reopen passed |
| Slint create/mount/close/reopen/close callbacks through installed helper | One explicit native test passed, with synced 1 MiB content; callback test backend, no CLI invocation by desktop |
| Installed desktop, real X11/winit software renderer | Passed as UID 1300 using system Xvfb; 1280×860, 1084 sampled colors; children, auth file and private X resources cleaned |
| Installed CLI with NTFS backing | Three normal inner closes/reopens passed; first outer close still EBUSY, explicit cleanup retry succeeded |

The candidate's sampled UFS1 closes also captured no incomplete birth fields.
Thus native unit coverage exercises the corrected interpretation; successful
storage runs validate integration, not a reproduced before/after historical race.

Runner `20261128T161410Z-2a40f697` passed workspace checks/tests but its release
package build was cooperatively cancelled at the root-disk reserve boundary.
Its overall job result remains failed/cancelled. Runner
`20261128T162041Z-0d8b6990` passed the warm development build, native `strip -g`,
provenance recording and package staging. The candidate is a **development
profile with debug symbols stripped**, not an optimized release qualification.
The native package wrapper passed for 861 payload files. Its archive payload
was installed into an isolated administrator-controlled prefix; no fresh global
`pkg_add`/package-database installation is claimed. Unchanged installer behavior
reuses the earlier qualification.

Native package SHA256:
`f8a16b96d04fe861b449e8d8b562fdafdd780bfac8ce260c6b01babb2a4586a2`.
Copied package: `E4/build/lurker-0.1.0-netbsd-438b88e.tgz`.
Installed prefix: `/opt/lurker-close-candidate-438b88e/lurker`.

| Installed candidate file | SHA256 |
| --- | --- |
| `bin/lurker` | `662baf67685cb1d4cbca7e7d6ea91e725d173ecf9fe2f09631ed2e3d4056f16c` |
| `bin/lurker-helper` | `39bc7f17cbdee244a01bded7bbed8f43490219b3cd6d9cfb90fdb92bcd7dabb1` |
| `bin/lurker-desktop` | `07d951a12878192d89cbc9f5f7fb9c282eab317b3446b677b6b4fdeb8fb4e751` |

## Preserved failures and handback

Harness/setup failures remain in the raw evidence: compiling below an unreadable
root-only ancestor; native NTFS mount readiness race; the UFS1 idle guard refusing
that still-mapped trial; initial runner-directory ownership refusal; wrong native
package output filename; and candidate archive-layout/deployment guards. No
storage operation began after the deployment guards. The native readiness
harness was corrected, the exact failed clone was normally reconciled, and its
earlier receipt was archived before reuse. Cancelled release output remains
historical partial cache, not a passing artifact. A collection attempt also
correctly failed for a blocked runner that never created a remote job directory;
its local blocked receipt was retained separately.

Final audit verified eight idle CGD and four idle vnd units, no pools or test
providers/supervisors/controllers/builders, no sessions beyond empty lock files,
both shutdown hooks absent, usermount=0, sbmax=4194304 and the original putter
inode/rdev/root:wheel/0600 policy. Installed baseline binaries, native libraries,
NTFS-3G and original fixtures match their starting identities. Sudoers was not
edited; final hashes/old mtimes are recorded. Empty owned mountpoint directories
were removed, `/dev/dk2` unmounted normally, and the exact host lock released.
The persistent terminal receipt is `/var/tmp/lurker-close-04-terminal.json`.

Intentional retained state: six closed run 04 images, their private credentials/
parameters and receipts under `/srv/lurker-lkl-native-20261127/netbsd-close-04`;
root-controlled probes/stock libraries under `/opt/lurker-close-investigate-20261128`;
the isolated candidate prefix; native package and completed runner jobs; the
cancelled release cache; and the private X11 frame/logs under
`/tmp/lurker-close-window-04` (authentication removed). Four passed baseline UFS1
images and the idle NTFS clone were hash/identity verified and reclaimed to keep
the fixture reserve. Runner parent `/tmp/lurker-matrix-1300` was changed from an
empty root-owned 0700 directory to the expected login-user-owned 0700 directory;
that intentional correction is retained and recorded, not silently restored to
the state that prevented runner use. No queued jobs remain. Future evidence
review can normally remount the authenticated work wedge; no live fixture is
required. No merge, push, release or support-rating change was performed.

## Subsequent integration validation

The small branch commits were preserved in main merge
`700bddefe61a8383c103be7004c446d660bbeb81`. Native NetBSD workspace check/tests
passed on that merged source: **144 passed, zero failed, five ignored**, runner
`20261128T164322Z-90783887`. This is build/test validation; the installed storage
qualification above remains pinned to `438b88e`. Before worktree removal, all 15
untracked/ignored files (98,761,363 bytes) were moved into the main checkout with
hash verification; `E4/handoff/worktree-transfer.json` records their destinations.
