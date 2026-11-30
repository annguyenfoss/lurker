# Independent unfinished-pair progress assessment — 2026-11-28

User request: independently reassess each unfinished OS/filesystem pair from
current code, commit history, relevant raw local/remote test logs and actual SSH
host state; one subagent per pair. Write individual assessments here and produce
an OS → filesystem report with Completion, Completion judgement, Remaining works
and Complexity. This is an assessment, not implementation or new engineering tests.

Starting scope: 48 unfinished pairs across ten hosts, recorded in the private
`target/goal-validation/pair-progress-20261128/input-manifest.json`. The 62 already
FINISHED pairs stay closed. Starting scores and previous audits locate evidence;
they do not determine the new independent progress judgement.

## Mandatory distinctions

- Read repository AGENTS.md, CODEBASE.md and DEVELOPMENT.md under DIRECTIVES/LLM,
  plus FILESYSTEM_QUALIFICATION.md and the pair-relevant kernel-scope note
  `DIRECTIVES/PLAN/KERNEL_SCOPE_RECONCILIATION_20261128.md`. Read relevant profiles
  in ENCRYPTION.md without editing them.
- All filesystem support scores in LAST_STATUS_BEFORE_GOL_CRASH.md are FINAL
  researched capability ceilings. Never raise/lower them with progress, missing
  evidence or new implementation findings. They are not targets to chase to5/5.
- Completion FINISHED means all retained engineering and reporting are complete.
  Completion5/5 means ONLY documentation/evidence/report consolidation remains:
  no code change or live encryption/engineering case may remain, be queued or
  be running.4/5 means minor technical/testing work;3/5 substantial integration/
  qualification;2/5 major implementation/first safe route; lower values as defined.
- Preserve prior FINISHED work and settled limitations. Do not invent tasks from
  an unlocated old receipt or a stricter personal interpretation. Actual retained
  work and scoped failures require evidence; distinguish them from final capability
  limits. Read corrected STATUS_AUDIT_20261128.md, not superseded agent score tables.
- Established upstream/mainstream patches and documented settings only. Lurker-
  invented kernel code, ABI, hooks and cut experimental ports stay cut, including
  kernels embedded in userspace libraries. Ordinary application integration is
  separate. A scoped native control/compile does not establish a product pass.

## Independent investigation

Work ONLY on the assigned pair. Read the matching host report(s), latest relevant
notes, executed harness/source, individual results/failures/normal-close/reboot/
frontend/package records and their provenance. Inspect current relevant core,
native and build code plus git log/show history. Compare deployed/candidate and
current source identities, including relevant dirty WIP. Previous rounds supply
paths, not proof. Inspect representative actual raw logs plus all material latest
gates/failures; record search and historical retention limits honestly.

SSH to the assigned inventory destination and freshly inspect actual pair-relevant
retained receipts/logs/artifacts, OS/kernel/boot and any known process/session/mount
handles. Check actual outcomes, not just running labels. Each pair must perform
its own SSH observation. Use an exclusive local
`/tmp/lurker-pair-assessment-HOST-ssh.lock` around each bounded SSH command, replacing
HOST with the key, to avoid many agents querying the same guest simultaneously.
Keep the lock only for the remote command; local work can run concurrently.

Use BatchMode=yes, ConnectTimeout=10, subprocess timeouts, safe argv/quoting and
explicit /bin/sh for remote scripts. Existing authorized root-key SSH can read
scoped root metadata where required; do not change sudo/SSH policy or print
credentials. No raw keys, payload secrets, saved RAM or raw device contents in
reports. Never recurse through entire caches or flood output. Return concise
findings and exact evidence paths. Keep full read-only output private.

NO tests/builds, backend capability probes that launch work, mounts/unmounts,
host updates, reboots, service changes, cleanup, source fixes or job signals.
Do not touch installed Lurker sessions on the coordinator. Buran never reboots.
Do not delegate further. No network research is needed merely to restate old
eligibility; record unresolved provenance honestly rather than inventing it.

## Outputs and atomic commit

Write only your assigned `HOST/FS.md` tracked report and your private evidence
directory. No shared report/directive/code edits. Private assessment.json must
contain host, filesystem, observed_utc, source_head, fixed_support, completion,
completion_judgement, remaining_works, complexity, evidence, ssh_verified,
active_jobs, limits and report_path. Each remaining_works entry has tag and
description. Each complexity entry uses the EXACT SAME tag, a level and an
explanation. Use an empty array if no work remains. Evidence identifies actual
path/source/hash/pointer or raw observation, not only another status report.

The tracked report starts with the requested nested assessment, then concise
evidence, completed scope, active/stopped state, and limitations. Use stable,
specific tags such as NTFS-CANDIDATE or ZFS-REBOOT, not vague to-do labels.
Explain straightforward versus complex work concretely. Do not infer elapsed
time estimates without evidence.

Commit the individual report when ready. All agents share one worktree:
use exclusive `flock /tmp/lurker-native-fresh-20261127-git.lock` around index
inspection/staging/commit; verify no unrelated staged paths first. Review your
diff and run `git diff --cached --check`; stage ONLY your report. Do not amend,
squash, push, include another path or overwrite user changes. Documentation-only
assessment needs no product tests. If another staged change blocks your commit,
leave it untouched and report the concrete issue. Avoid whole-worktree whitespace
checks, which include unrelated pre-existing patch whitespace.

Final agent response: pair, Completion, concise judgement, remaining tags,
actual job state, report path, private JSON path and commit. Keep context small;
do not dump raw logs or entire histories back to the coordinator.

## Completed assessment round

All 48 independent reports and SSH observations are recorded. See [INDEX.md](INDEX.md)
for the individual report commits and [REPORT.md](REPORT.md) for every remaining
pair in the requested nested format. macOS NTFS, UFS2 and ZFS completed their
retained scope; 45 pairs remain unfinished. No pair is documentation-only 5/5.
The global view now has 65 FINISHED pairs, with all filesystem support scores
unchanged. Assessment did not execute new engineering tests or change hosts.
