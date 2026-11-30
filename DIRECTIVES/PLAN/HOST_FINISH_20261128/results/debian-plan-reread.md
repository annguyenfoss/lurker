# Debian plan reread and requirement assessment — 2026-11-28

Assessed branch `host-finish-20261128-debian` at
`83ee6e4c643a4145934e72640b7841add08e77d7`. Read the entire assignment
`../debian.md` again from the beginning; its Git blob is
`dde10469730dcd48da9b03a28704fb24535827bb`, identical in the canonical checkout
and this worktree. Reviewed the qualification directive, original pair reports,
executed controllers, raw archived receipts/logs and a fresh read-only host
inventory. This is evidence analysis, not a new engineering test run.

The user's current instructions supersede the plan's frontend wording:
**GUI testing is out of scope**, and helper/native mounted-filesystem operations
are acceptable without requiring each test to invoke `lurker` specifically.
Accordingly, the existing nine helper-driven directory cases qualify their actual
storage operations. They are not relabelled as direct CLI tests. The separately
completed GUI follow-up is supplemental evidence, not a completion prerequisite
for this assessment. The earlier frontend-gap assessment retains its historical
context; it does not define an outstanding requirement under these instructions.

## Assessment of every assigned task

| Assigned tag | Evidence checked | Unfinished assigned work |
| --- | --- | --- |
| NTFS-DEPLOY | Debian package built from application source `6b58e2cb2f0ea7344f9ac101d691e39a7ca0ae02`, including `4cdd3e6`; package/install receipts and strict full-component provenance; final audit verifies 1,115 files. Fresh SSH confirms installed version, CLI/helper hashes and empty `dpkg -V lurker`. | None identified. |
| NTFS-PRIVACY | Fresh LUKS1/LUKS2/privileged VeraCrypt CLI containers and the helper LUKS2 route; three payload phases per route, owner access, root 1300:1300/0700 and 48 actual foreign-user denials. Foreign identity/capabilities and ancestor traversal are recorded. Two separate ordinary opens preserve deliberately permissive old-root metadata. | None identified. Old-root preservation is not described as a privacy pass. |
| NTFS-NAMESPACE | Native inner plus gocryptfs/CryFS/Cryptomator backing scopes: 44 passed actions, four zero-exit workers, five protected payloads/metadata unchanged, normal closes, namespace absence and payload hashes after both-layer reopen. | None identified. |
| HAMMER2-NAMESPACE | Same four-scope acceptance on official 7.3.4 and the matching pinned module. Receipt records alternate boot identity; current SSH verifies default 6.12 restored, no pending one-shot boot selection and preserved module bytes. | None identified. No replacement kernel/module development is needed. |
| UFS2-UNLINK-DIAGNOSIS | Raw strace identifies `unlinkat(child.bin)` returning EIO; daemon log identifies `balloc.rs:125` panic. Unmodified pinned upstream reproduces it with daemon exit 101. Minimal fragment-boundary correction passes 28 unit tests and the equivalent native workload: unlink succeeds, daemon and namespace worker exit zero. | None identified. Ordinary evidence sufficed; no required deep-memory/kernel-debug operation is queued. |
| UFS2-REQUALIFICATION | Repaired trusted external driver, installed product identities, native inner and three actual directory backings: 44 actions, four zero-exit workers, protected payloads/metadata, normal close/reopen and both-layer persistence. Fresh SSH confirms the corrected installed driver digest. | None identified. |

Decisive run identities, full product/harness commits, patch pins and binary
hashes remain in `debian.md` beside this report. In particular, UFS2 installed
requalification is `20261128T081832Z-afcfcd18`, harness
`5e07968b144284c3cdcfe9b9bfd0dd318b635d91`; the repaired userspace driver candidate
is `215c31b5af0c8f21a959dd56abb1c646d96a66f8`.

## Independent checks performed during this reread

Read raw members from the three original evidence archives and verified their
complete archive digests against the committed report. Twelve receipt digests
match the final audit, and **414 runtime stdout/stderr log digests** match their
command records. All those recorded runtime commands have zero exits and are
terminal. Checked the actual twelve namespace records, eleven actions each,
worker exit codes, five protected-file records, payload write/append/verify
digests and four both-layer reopens per filesystem. Checked the NTFS foreign
identities, zero capabilities, traversed ancestors, denials and the two old-root
metadata comparisons. This does not count these preserved results as new tests.

Read the actual old-driver, unmodified-upstream and corrected native strace and
daemon logs. Old and upstream controls panic at the same assertion; corrected
unlink returns zero with no panic and normal unmount. The first diagnostic's
cleanup-observer failure remains recorded, separately from its captured daemon
failure; its terminal reconciliation is retained. No failed control was counted
as a functional pass. The workspace raw log independently totals **199 passed,
0 failed, 15 ignored**; ignored tests are not storage acceptance evidence.

The final audits and retained preflight records account for maintenance,
toolchains, privileged-path trust, package/backend provenance, source identities,
cohort selection/restoration, failed fixtures, hooks/authorization and resource
cleanup. No new cipher/device matrix, crash/power-loss campaign or deferred kernel
work is assigned by this plan. Earlier completed coverage keeps its original
source and artifact identities; it is not a fresh pass of every combination at
the current branch HEAD.

Fresh read-only SSH observation at **2026-11-28T14:26:59Z** confirms:

- Installed package `0.1.0+hostfinish20261128.6b58e2cb2f0e`; CLI, helper, corrected
  UFS2 driver and retained HAMMER2 module hashes match the reported candidates.
  `dpkg -V lurker` exits zero with empty output.
- Kernel `6.12.118+deb13-cloud-amd64`, boot
  `4445b401-a9b1-4b58-876d-7c96a95b5172`, GRUB `next_entry=`.
- No named storage/build/display workers, loop devices, device mappings,
  plaintext filesystem mounts or active runner lock. Folder runtime contains
  only the inert lock file.
- Historical failed encrypted UFS2 snapshot and both native diagnostic images
  retain their exact recorded hashes. Evidence-disk and closed scratch UUIDs and
  serials match the final inventory; only the evidence disk is mounted.

New private analysis receipts, relative to the canonical evidence root
`target/goal-validation/host-finish-20261128/debian/`, are
`validation/plan-reread-evidence-review.json` and
`validation/plan-reread-live-inventory.json`. The initial local evidence reader
looked for an absent `mount_remaining` field in the first failed diagnostic and
stopped after its successful main checks; the corrected reader records absent
fields explicitly and completed. This was an analysis-script error, not a host
test failure. No build, storage operation, cleanup or host mutation was performed
for this reread.

## Boundaries and remaining work

**No unfinished assigned implementation, delivery, qualification or late-stage
diagnostic task was identified under the user's clarified scope.** This conclusion
rests on the named acceptance evidence above, not on the prior completion label.

Historical failed UFS2 plaintext integrity remains unproven. The assignment
requires preserving those originals and diagnosing/requalifying disposable
equivalents; it does not require repairing or recovering their plaintext. That
limit remains explicit. External UFS2 experimental-write/no-ACL restrictions and
HAMMER2's matching-cohort prerequisite also remain unchanged.

Cross-host reconciliation, main merge, external push and integrated release are
explicitly later work in this assignment. No new full matrix, device/cipher
permutation, reboot or fault campaign is created by this reassessment. The real
cybersecurity interruption and the detached UFS2 job's subsequent terminal pass
remain documented in `debian-interruption-audit.md`; the interruption is not
denied or treated as evidence that completed remote work is still unexecuted.
