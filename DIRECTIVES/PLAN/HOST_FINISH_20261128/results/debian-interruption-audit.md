# Debian interruption and completion reassessment

Assessed 2026-11-28 13:53 UTC at branch head
`67bc7033cb0b0172b60f477417a4dd00cc139d49`, against the full current
`DIRECTIVES/PLAN/HOST_FINISH_20261128/debian.md`, blob
`dde10469730dcd48da9b03a28704fb24535827bb`.

The previous unconditional host-completion claim is not supported for the
desktop/frontend acceptance gate. Recorded runtime passes remain valid. This
assessment does not add another filesystem, backend, cipher/device matrix,
kernel-debugging campaign, cross-host integration or release requirement.

## Follow-up disposition

The two remaining requirements below were subsequently executed and closed by
runs `20261128T140939Z-fc9ae842` and `20261128T141303Z-9ee3059a`.
See `debian-frontend-closeout.md` and the current `debian.md` for actual results,
failed setup attempts, candidate equivalence, stricter audit and final inventory.
This document retains the 13:53 assessment and interruption timeline as history.

## Actual cybersecurity interruption

The session JSONL has an explicit `event_msg/task_complete` error at
**2026-11-28T08:19:10.918Z**, with `codex_error_info: cyber_policy` and message
`This content was flagged for possible cybersecurity risk.` Earlier replies
incorrectly said no such rejection had been found; they had not inspected this
event type. The event identifies a stopped agent turn, not a rejected SSH
command, the exact content selected by the safeguard, or a terminated remote job.

The interrupted turn had already committed and dispatched installed UFS2
requalification run `20261128T081832Z-afcfcd18`, harness
`5e07968b144284c3cdcfe9b9bfd0dd318b635d91`. At the interruption, completing and
collecting this requalification and the final inventory/report audit remained.

The detached remote job continued:

| UTC | Accounted event |
| --- | --- |
| 08:18:33.638 | Installed UFS2 runner starts |
| 08:19:10.918 | Cybersecurity error ends agent turn |
| 08:20:08.376 | Four installed UFS2 namespace/payload scopes finish |
| 08:20:19.740 | Runner finishes layered reopens; all three execution stages exit 0 |
| 12:49:53 | Resumed session collects this terminal run and reads actual receipts |
| 12:55:09.519 | Final receipt/artifact/resource audit finishes |

Thus the interruption did leave substantial qualification work unfinished at
that moment. Later raw receipts account for the four UFS2 scopes and both-layer
reopens; the flag alone is not evidence that those tests are still unexecuted.
The prior final report omitted the interruption and this reconciliation.

Private source: session
`/home/adjutant/.codex/sessions/2026/11/28/rollout-2026-11-28T14-20-33-01a22106-f393-7753-8f3f-a040f547af60.jsonl`,
event line 1100 and response/tool records around lines 1088–1133.
Run manifest/result: this worktree's ignored
`target/remote-test/20261128T081832Z-afcfcd18/`.

## Unclosed requirement: affected desktop/frontend acceptance

The plan requires affected installed helper/frontend/package validation in the
NTFS execution sequence, step 7, and required affected CLI/helper/desktop/package
validation in its definition of done (lines 361–364). Carrying forward earlier
results requires unchanged input/source/artifact identities (lines 308–310).

Current candidate: application source
`6b58e2cb2f0ea7344f9ac101d691e39a7ca0ae02`; installed helper SHA-256
`42247efaa6db594c12f67ff8f2e9d9cb19daba18688d3812033b812eae4981a7`.
The actual current `desktop-window/result.json` explicitly records
`storage_operations: false` and `server_note: system Xvfb; renderer qualification only`.
The new controllers exercise the helper directly; they do not execute the
desktop's storage callbacks.

The inherited callback receipt is
`target/goal-validation/native-fresh-20261127/hosts/debian/validation/gui-callbacks-67894f6.json`
in the canonical evidence checkout. It identifies source
`67894f68525c55d5cbb48c743e1a98a308bd970f`, workspace test binary SHA-256
`fe37f11ab0b97519f5956b5984369c0ceb642c0e87d0309f4f948e2f543ef6c8`
and installed helper SHA-256
`0c6f1f5bfced7c29d7a61a07c27d0a2fdf7c4ada3f296fd7f79a484f6659c6ed`.
It proves historical default-filesystem callback coverage, not a current
candidate callback pass.

A Git comparison from that source to the current candidate changes
`apps/lurker-desktop/src/helper.rs`, `logic.rs`, `main.rs`, several UI files and
`crates/lurker-helper/src/main.rs`, as well as core sources. No recorded
route-specific equivalence demonstration closes that difference. The retained
report's statement that earlier default-filesystem callbacks apply is insufficient
for an unconditional affected-frontend acceptance claim.

The final auditor verifies the renderer-only window receipt and cleanup, then
marks every task complete. It does not require a current storage-callback receipt
or a demonstrated equivalence mapping. Its passing result cannot close that gate.

**Remaining work:**

1. Close the affected desktop storage/frontend gate with the identified candidate
   and actual installed helper/prerequisites, using the existing callback harness
   and directly affected NTFS/UFS2 route scope. Alternatively, establish and
   document a valid route-specific carry-forward argument from the earlier
   receipts; source identity alone currently differs. No blanket rerun of already
   passed namespace scopes or unrelated combinations is warranted.
2. Make the completion audit require that acceptance evidence (fresh or justified
   carry-forward), then reconcile the report/checkpoint. Do not let a window-only
   receipt silently count as storage frontend acceptance.

This is a concrete unclosed acceptance requirement. It is not a demonstrated
desktop bug, and the available event does not establish that the cybersecurity
flag caused this particular omission. No new frontend test was executed by this
assessment.

## Evidence retained and independently checked in this assessment

Read the raw JSON members from `normal-stage-evidence.tar.gz`,
`ufs2-upstream-evidence.tar.gz` and
`ufs2-correction-and-final-evidence.tar.gz`, without executing their code.
All twelve referenced relative receipt hashes match the final auditor's recorded
digests. For each filesystem, all four namespace scopes have eleven passed
actions, actual caller IDs 1300, worker exit 0, five protected files with unchanged
metadata/hashes, three payload phases and namespace absence after reopen.
The workspace receipt records 199 passed, 0 failed, **15 ignored**. Corrected
external driver tests record 28 passed. Original failed fixtures remain separate.

| Assignment component | Reassessment |
| --- | --- |
| NTFS deployment/package | Installed package and direct helper checks pass; desktop/frontend acceptance unclosed |
| NTFS privacy | Four native routes and old-metadata preservation have decisive receipts |
| NTFS namespace | Four scopes and layered reopens have decisive receipts |
| HAMMER2 namespace | Four scopes on matching 7.3 cohort have decisive receipts; default restored |
| UFS2 diagnosis/repair | Old and unmodified controls fail; corrected native regression passes with actual daemon/worker exits |
| UFS2 requalification | Four CLI/helper scopes and layered reopens pass; affected host frontend gate remains unclosed |

No remote host mutation, engineering test, new build, cleanup or cross-host work
was performed by this assessment. Existing final inventories describe their
recorded time; this assessment is not a fresh claim about live host state.
