# Filesystem support qualification benchmark

Use this functional acceptance benchmark in every filesystem testing round.
The end goal is that a user can install Lurker and its documented host
prerequisites, create encrypted storage with the selected filesystem, use it
read/write, close it normally and reopen it with the data intact.

## Scope and prerequisites

- Assess each applicable OS, filesystem, encryption backend and source kind.
  Record whether the filesystem is an inner filesystem or directory-vault
  backing storage. One passing backend does not qualify every combination.
- The README filesystem table benchmarks VeraCrypt or native OS disk/container
  encryption. Assess directory-vault backings separately; their engine-specific
  restrictions do not lower a disk/container filesystem cell. Routine packages,
  drivers, configuration and matching kernel modules are prerequisites, not
  filesystem limitations by themselves.
- Use eligible OS-native facilities and established external tools/drivers.
  Filesystem drivers remain host prerequisites; independent encryption engines
  are packaged privately according to the product architecture.
- Document required packages, versions, configuration and established patches.
  Reproducible configured kernel builds are allowed under DEVELOPMENT.md's
  kernel integration boundary; Lurker-invented kernel code is excluded.
- Use the approved profiles and variations in ENCRYPTION.md. A round's brief
  defines its host inventory, device samples and resource limits; it does not
  weaken this acceptance benchmark.

## Functional acceptance

1. **Create:** Encrypt the container/device and format its filesystem using the
   eligible native route. For directory encryption, qualify the backing
   filesystem separately and initialize the encrypted vault normally.
2. **Open:** Authenticate and prove that the expected filesystem is genuinely
   mounted read/write, with the correct source and native mount identity.
   This is the writable qualification benchmark. The ordinary mount action has
   no access-mode selector: use an eligible writable route when available,
   otherwise select the available reader automatically and enforce its access
   restriction at every applicable layer, without an additional warning, prompt
   or special notice. Creation still requires a writable route. Keep reader-only
   support documented separately; inability to create/write does not justify
   disabling it.
3. **Use:** Exercise directory and file creation, writes, reads, rename and
   deletion. Use a pinned payload and compare its hashes; verify actual caller
   identity where caller permissions are part of the route.
4. **Persist:** Check file/directory synchronization, close normally, reopen and
   verify original hashes. Append data, create another file, close/reopen again
   and verify the updated hashes. Respect the backend's checked drain/exit
   contract before detaching outer encryption.
5. **Permissions and features:** Check caller access, ownership and unrelated-user
   denial where supported. Briefly check journaling, CoW and ACL capabilities
   where relevant; record supported, unsupported, unknown or not applicable
   with the observation. This is not exhaustive filesystem certification.
6. **Lifecycle:** Exercise ordinary VM reboot persistence and relevant busy-close,
   wrong-credential, duplicate/aliased-source, overwrite and failure/recovery
   cases. Scope SQLite WAL, full-storage, injected I/O errors and crash tests to
   the affected behavior. Do not equate an orderly reboot with abrupt failure.

Test containers before device routes. Use the round's verified disposable VM
disks and authorized physical samples. Follow DEVELOPMENT.md's persistence and
payload procedures. Buran must not reboot; use additional close/reopen checks
and the authorized limited USB sample instead, recording reboot as unexercised.

Run the actual CLI and desktop/helper paths required by the round. Keep native
tool controls, development binaries, staged artifacts and installed-package
qualification distinct. If a failure may be upstream, compare the unmodified
pinned upstream workflow under equivalent conditions before assigning cause.

## Evidence and availability labels

A qualification result must identify the source/artifact, host, prerequisite,
filesystem/backend/source-kind roles, expected/observed outcome, commands/raw
logs, payload hashes and cleanup. Retain failed and partial attempts concisely;
use DEVELOPMENT.md's remote execution and evidence rules.

| Availability | Meaning |
| --- | --- |
| Qualified | The actual Lurker workflow passed within its recorded scope. |
| Conditional | The workflow passed with a material filesystem-feature or disk-backend restriction. Routine host prerequisites alone do not make a cell conditional. |
| Incomplete | An eligible route exists, but implementation or qualification remains. |
| Unavailable | No eligible complete native Create + Read/Write route was identified in the recorded assessment. |
| Not applicable | The backend/source-kind combination does not apply; state why. |

An available formatter, compiled driver, successful mount, readable image or
imported filesystem seed alone does not qualify the full workflow. Read-only
access and inability to create/format remain capability limitations, not product
modes or full passes. Synthetic controls and primitive tests do not establish
real mounted-storage support. Manual repair, force, custom reconciliation and
test-only cleanup must not become ordinary-close or automatic-recovery passes.

## Two-axis status reports

Keep work completion and filesystem support separate. The user has confirmed
that **all filesystem support scores in
`DIRECTIVES/PLAN/LAST_STATUS_BEFORE_GOL_CRASH.md` are final and concrete**. They
record the carefully researched highest attainable capability for each pair.
They cannot progress or regress during this work. Only Completion changes.
Use the following English tags under each OS/filesystem pair; group pairs only
when their assessments match.

- **Completion:** `FINISHED` when all retained in-scope work is actually complete;
  `5/5` when only report/evidence consolidation or documentation remains;
  `4/5` for minor technical work or testing; `3/5` for substantial integration or
  qualification; `2/5` for major design/implementation or a first safe route;
  `1/5` for early actionable feasibility work; `0/5` when nothing has been done.
- **Completion note:** Explain only the remaining work, its size and why that
  justifies the completion score. Count deferred work; exclude cut work.
- **Filesystem support:** Copy the pair's finalized score from
  `LAST_STATUS_BEFORE_GOL_CRASH.md`; do not recalculate it from current code,
  unfinished integration, testing progress or audit coverage. `5/5` means all
  desired features are attainable. Lower scores record the researched capability
  ceiling and its settled limitations, not unfinished progress toward 5/5.
- **Support note:** Explain the finalized capability ceiling, its settled
  limitations, backend/source-kind scope and required driver/configuration.
  Report current implementation/test status separately; do not turn native
  controls or prototype evidence into a complete Lurker pass.
- **Status:** State the current practical capability concisely.
- **Completed:** State the work and evidence achieved.
- **In progress:** Name actual active work; distinguish queued work and say
  `None` when inactive.
- **Remaining:** Name actionable retained work or state that none remains.

## Final support assessments and subsequent audits

A final support assessment of 4/5 can stay 4/5 when the work reaches FINISHED.
The same separation applies at every support level. Explain the capability
limitation; do not create more implementation or testing work solely to raise
the support score. Actual retained development tasks affect Completion only.

Carry forward the finalized support scores unchanged, including when new code,
tests or audit findings arrive. Actual implementation failures, fixes and missing
verification concern the implementation and retained work, not a change to the
researched capability ceiling. Record their facts without changing that score.
Previously FINISHED work stays closed within its agreed scope; an incomplete
receipt search or missing supplemental observation does not establish a
functional regression or authorize reopening it.

An unlocated receipt, incomplete evidence index or different audit interpretation
is an evidence-review limitation. Record what was and was not independently
verified without inventing a pass. That alone does not lower finalized filesystem
support or automatically reopen FINISHED work. Keep any explicitly retained
review task separate from capability and report it under Completion/Remaining
only when it is actually part of the agreed work.

An unavailable capability can have **Completion: FINISHED** when its bounded
assessment, safe handling and documentation are complete, while its filesystem
support remains `0/5` or `1/5`. Do not describe that as a low-progress job,
deadlock or indefinite deferred kernel task. For example, macOS UFS1 with no
qualified native route can be a finished assessment without writable support.
Keep the limitation visible and reopen it only when a suitable established
solution or new concrete evidence warrants reassessment. A bounded unsuccessful
search does not prove support is impossible forever. This two-axis format
supersedes the earlier single-rank/N/A reporting convention.
