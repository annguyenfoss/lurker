# NetBSD close failures: bounded investigation and possible fixes

Date: 2026-11-28. Branch: `host-finish-20261128-netbsd`.
Original planning commit: `c4d7c638277ddb0b0828aa2601e45f176fbbcf31`.
Historical execution/report baseline:
`7cc2077154eb7bd8a83f2dc77c42c6d3944698b4`.

This plan follows the user's scope clarification: Lurker provides the best
available filesystem support using established facilities. It does not invent
kernel behavior, boutique techniques or replacement subsystems to overcome a
native limitation. Investigation should inform a practical eligible fix or a
truthful limitation assessment. Fixability is not promised.

Upstream supplies the filesystem behavior and supported lifecycle. Every
proposed native remedy must identify the upstream implementation or documented
procedure it uses. Correcting Lurker's misuse of an existing upstream interface
is in scope; devising a new recovery/retry technique to overcome upstream's
limitation is not, even if the change is small or uses ordinary syscalls.

**Status:** bounded investigation and candidate validation executed in run 04.
NTFS remains an assessed native limitation, unfixed. The CryFS exit-wait
interpretation was corrected and validated, but the historical intermittent
refusal was not reproduced and its precise cause remains unconfirmed; it is not
claimed fully fixed. See `results/netbsd-close-investigation.md` for execution,
claim limits and cleanup. Run 03 evidence stays frozen.

## 1. Scope review and resulting limits

The previous plan had useful source leads but allowed more investigation and
implementation machinery than these two failures justify. The following changes
replace those parts of the plan, rather than adding another investigation stage.

| Previous direction | Revised disposition |
| --- | --- |
| Mandatory 30-cycle baselines, 100 native-child trials and a broad depth/timing/load matrix | Removed as default requirements. Start with a few reproductions; add only a test that distinguishes a concrete cause or validates the selected change. |
| Possible supervisor/session-format/capability changes and alternative process monitoring | Removed from the repair plan. Reuse the existing supervisor, native queries and exit receipt. No kqueue migration, new protocol or monitor service. |
| Pursue the exact kernel branch/reference holder until established | Not a completion requirement. Separate demonstrated facts from hypotheses; stop when further detail cannot change an eligible remedy or the support assessment. |
| Automatic native retry as a possible answer to EBUSY | No locally devised retry workaround. Consider only an applicable upstream-provided or documented procedure, retaining ownership checks and disclosing any mitigation. |
| Broad diagnostic escalation | Existing logs, native tools and source first. One targeted late read-only inspection is conditional on a specific useful question; no new kernel instrumentation or debugger campaign. |

A small Lurker userspace bug fix, documented native configuration, maintained
upstream release or established applicable patch can qualify. An invented kernel
patch, custom filesystem/driver stack, new lifecycle framework, or weakening of
ownership/exit checks cannot. Existing global kernel/provenance rules still apply.

## 2. Open issues and evidence to reuse

| Task | Established observation | Remaining investigation |
| --- | --- | --- |
| NETBSD-CRYFS-EXIT-IDENTITY | UFS1/CryFS detached, but the CLI returned an incomplete-process-birth-identity error. A later normal close and reopen checks succeeded. | Identify which process/query fails; determine whether a small correction to the existing NetBSD exit wait is safe and sufficient. |
| NETBSD-NTFS-CLOSE | Installed CLI and equivalent direct-native unmount both return initial EBUSY after the workload; a later ordinary attempt succeeds. | Determine whether Lurker misuses upstream interfaces or a matching upstream remedy exists. Otherwise retain the native limitation. |

Evidence root `E`:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/netbsd/20261128-netbsd-finish-03`.

Reuse `results/netbsd.md`, `E/cases/namespace/result.json`, the original CryFS
failure log `E/cases/namespace-user/cli-1795878777125681486.log`,
`E/cases/ntfs/{cli,native,native-vnodes}.json`, and
`E/validation/ntfs-close-assessment.json`. Source and evidence hashes are in
`E/manifests/{source,official-source,evidence-files}.json`.

The prior native control already establishes that NTFS EBUSY is not exclusive to
Lurker. The 42-vnode to root-only snapshot supports reclamation as a lead; it
does not prove the precise failing kernel branch. Reuse these observations under
their actual identities instead of repeating them for volume of evidence.

The qualified installed product is source
`8e09ac8779bfd022bff05a8753d351db5611a552`; shared code at branch HEAD differs.
Compare the relevant source before selecting a candidate. Historical results do
not qualify an unbuilt HEAD. Do not rerun the completed original ZFS/reboot work
or expand this investigation into a full filesystem campaign.

## 3. Host window and experiment discipline

Use inventory key `netbsd`, SSH `adjutant@netbsd-core-01`, and this dedicated
worktree. No subagents or other-host work. Test-host administration and disposable
fixture/rebuild authority are already granted; routine work needs no renewed
permission request. This scope review itself performs no host tests or mutations.

Before execution, reconcile current boot/jobs/runner ownership, mounts, pools,
CGD/vnd mappings, providers, sessions and hooks; obtain the existing host lock.
Recheck actual installed artifact/prerequisite identities and resources. Preserve
original fixtures, recovery parameters and existing failure receipts. Use small
owned fixtures/clones and a new uniquely named evidence run; keep independent
CryFS clone integrity state separate without disabling its checks.

Reuse existing runner, payload and namespace harnesses. Commit source before
remote dispatch; build/test only on NetBSD. Use existing caches, at most two
Cargo workers and one storage controller. Budget actual root/tmp/cache/fixture
space before builds; provision owned storage rather than lower safety floors.
Elevated executables and ancestors must be administrator controlled. Keep
credentials out of argv and diagnostics.

Record inputs, expected/observed result, commands, exit statuses and timings.
Distinguish native unmount, backend exit, supervisor completion and final mapping
cleanup. A successful retry does not erase the initial failure. Keep diagnostic
artifacts distinct from the unchanged baseline and final installed candidate.

## 4. CryFS identity refusal: first investigation and possible fix

Source lead: `folder/netbsd_process.rs` rejects incomplete birth fields, while
`folder.rs` propagates that error immediately from the existing backend or
supervisor exit wait. The native test already acknowledges transient incomplete
queries. This suggests a small application wait issue, not a need for new
process-monitoring facilities. It is not yet the demonstrated incident cause.

1. Reproduce the original UFS1/CryFS close a few times on the unchanged artifact.
   Record whether the failing query concerns CryFS or its supervisor. Add only
   temporary userspace diagnostics needed to capture PID/birth, returned length/
   errno, `p_stat`, `p_realstat`, `p_uvalid` and birth fields, ordered against
   unmount and the existing exit receipt. NetBSD exposes process and LWP state
   separately; do not classify an invalid birth field as proof of death.
2. If necessary, use the existing native-process test or a small direct CryFS
   control to distinguish native query timing from backend failure. Check another
   already-supported backing filesystem only if UFS1 dependence would change the
   fix. An ABI probe is warranted only if the observations suggest a layout or
   interpretation mismatch.
3. Compare the observed states with upstream's process-query and exit semantics.
   Correct a demonstrated application interpretation/wait error using those
   existing semantics, not an invented death/recovery rule. Any re-query must
   follow the established upstream handling and existing close deadline. Keep
   incomplete identity unknown. Reuse the supervisor's real child wait and exit
   receipt; do not replace them with result-file-only success.
4. Validate the observed transition plus persistent unknown/query failure,
   changed identity, delayed/nonzero exit and missing/invalid receipt. None may
   authorize acting on a replacement process/mount or premature outer detach.
   Timeout must preserve recoverable state. A small interpretation correction is
   also eligible if supported by native source and observation.

Stop this repair branch if safe handling would require a new monitoring service,
protocol, session architecture or weaker ownership/exit guarantees. Record the
remaining limitation and why the small existing-mechanism approach was inadequate.

## 5. NTFS EBUSY: targeted assessment and possible remedies

1. Confirm a short reproduction using the retained workload and actual unchanged
   inputs. Reuse the matched direct-native result; repeat that control only if
   new observations or changed inputs make it necessary. Verify inner natural
   exit and no retained application FD/cwd/descendant mount before outer close.
   A header-only fstat listing does not prove absence of kernel references.
2. Make the smallest useful contrasts: NTFS without CryFS versus the failing
   CryFS workload; then waiting before the first unmount versus an immediate
   attempt followed by another ordinary attempt at comparable elapsed time.
   This tests application ordering and time-versus-attempt effects. Reduce
   operations or directory nesting only if the result affects a remedy. Do not
   execute an exhaustive parameter/depth/load matrix.
3. Check maintained upstream history for an applicable documented remedy in the
   actual NTFS-3G/perfuse/puffs/NetBSD cohort. Pin source/patch/configuration and
   applicability before testing it. No verified matching repair was established
   by the preliminary review. No blind upgrades, unrelated patch bundles, local
   kernel inventions or effort to develop an upstream kernel fix.
4. If Lurker retains a consumer or closes too early, fix that demonstrated small
   userspace ownership/order error. If an established upstream remedy matches,
   test its coherent prerequisite cohort on an isolated candidate.
5. If the native limitation persists, adopt a mitigation only if upstream itself
   provides or documents that applicable procedure. Record its exact provenance
   before testing. Do not invent automatic retries from the observation that a
   second attempt succeeds. Preserve ownership checks and require actual native
   success before CGD/vnd detach. No new recovery subsystem or errno transport.

An internal retry is **mitigation**, not a native fix. Persistent busy/unknown,
I/O failure or identity change must remain a failure with resources retained.
No force, repair, provider killing or success-by-mount-disappearance workaround.
If no applicable upstream remedy exists, document the observed native condition
and successful manual retry accurately as observations; leave it explicitly
unfixed. That is an acceptable support assessment, not an instruction to invent
missing native capability.

## 6. Diagnostics and stopping rule

Use existing logs, bounded syscall metadata traces, native inventory and source
review first. Add observations only to answer a named question relevant to a
permitted fix or an unresolved safety/data-integrity concern. Avoid observation
that changes the workload; compare traced/untraced behavior when relevant.

Only if ordinary evidence is insufficient, queue a targeted repeat of existing
read-only `pstat -vn` inspection after the independent ordinary work/checkpoint.
State what result would change the decision before running it. No kernel writes,
custom hooks/instrumentation, novel kernel patch or new debugger campaign.
Only deep-memory/kernel debugging belongs in this late stage; ordinary userspace
and syscall diagnostics do not. Run any dependent candidate validation afterward.

Stop when the practical cause boundary and eligible remedy/limitation are clear.
Exact kernel reference ownership is not necessary merely to provide a more
complete narrative. If an important safety question remains unknown, name it as
unresolved and preserve safe refusal; do not substitute inference for proof.

## 7. Validation and truthful outcome

For a selected change, reproduce the failure on the old artifact and run the
same workload on the candidate. Start with focused trials, then repeat enough to
challenge the actual observed race/condition under representative use. Record
counts and limits; extend testing only when new failures or uncertainty justify
it. Finite clean repetitions do not establish universal reliability.

Changed Rust requires remote `cargo check --workspace`, `cargo test --workspace`
and meaningful affected native tests. Validate actual installed CLI and affected
desktop-to-helper close/reopen paths, pinned payload/append hashes, namespace
absence and safe busy/identity/exit refusal. Reuse unchanged qualifications under
their exact identities. Compatibility checks are needed only for inputs actually
changed. Desktop must not invoke the CLI. A broader architecture change is not
part of this plan.

| Outcome | Required claim boundary |
| --- | --- |
| Fixed in tested scope | Demonstrated failure corrected with required persistence and safety checks. An NTFS native fix requires the first native unmount to succeed. CryFS close still requires natural successful exit. |
| Mitigated using upstream procedure | Applicable upstream-provided/documented mitigation passes validation; disclose remaining native failure and exact procedure. |
| Assessed limitation, unfixed | Existing native control/remedy review supports the limitation; record exact behavior, safe handling and external dependency without promising an upstream solution. |
| Inconclusive/blocked | Name the missing observation, safety question or resource dependency; retain safe refusal and do not claim a fix. |

Report investigation completion, causal confidence, repair status and validation
separately for each issue. Preserve failures; do not change settled support
ratings or relabel earlier retries as first-attempt passes.

Commit each ready atomic change and checkpoint actual jobs/fixtures/next action.
At handback reconcile mounts, CGD/vnd units, pools, providers, supervisors,
sessions, hooks, authorization, putter policy, scratch and host locks. Name any
intentional retained fixture and its next action. Never force cleanup to hide a
failure. No merge, push or release is part of this work.

## References already reviewed

Local code: `crates/lurker-core/src/folder/netbsd_process.rs`, `folder.rs`,
`folder_supervisor.rs` and `bsd.rs`. Prior source hashes and native diagnostics
are in the run 03 manifests and receipts above. Branch URLs are mutable; pin the
actual host/candidate revision before relying on a prospective remedy.

https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/sys/sysctl.h
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/kern/kern_proc.c
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/kern/kern_exit.c
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/kern/vfs_mount.c
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/fs/puffs/puffs_vfsops.c
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/sys/fs/puffs/puffs_vnops.c
https://raw.githubusercontent.com/NetBSD/src/netbsd-11/lib/libperfuse/perfuse.c
https://man.netbsd.org/wait.2
https://man.netbsd.org/ktrace.1
https://man.netbsd.org/pstat.8
