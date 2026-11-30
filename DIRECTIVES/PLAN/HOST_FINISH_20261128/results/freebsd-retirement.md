# FreeBSD branch evidence retention

The user authorized preserving the existing small commits, pushing the FreeBSD
branch, merging/pushing main, and removing the FreeBSD branch and worktree after
moving all untracked evidence into the main worktree. No squash is requested.

Before retirement, the clean FreeBSD worktree's entire ignored `target/` was
moved intact into the canonical main worktree at:

`target/goal-validation/host-finish-20261128/freebsd/retirement-20261128/worktree-target/`

All 393 regular files, totaling 2,577,766,265 bytes, were verified before and after
the move by SHA256, type, mode, owner, group and modification time. This includes
all 78 runner source archives/manifests/results and the guardian authoring notes.
No other untracked or ignored path remained in the FreeBSD worktree.
`retirement-20261128/untracked-transfer.json` records the full inventory and path
mapping. Historical worktree-relative `target/remote-test/` references now resolve
under `worktree-target/remote-test/`; the existing canonical qualification evidence
and package artifacts remain at their original paths.

The canonical checkout's pre-existing WIP is independently preserved in
`retirement-20261128/main-wip-files/`, with the original status, binary diff and
per-file hashes beside it. The old untracked FreeBSD service/control inputs
exactly match the reviewed inputs committed in `7492674`; their later qualified
implementations are already in the FreeBSD branch. Other hosts' WIP is excluded
from the FreeBSD commits. Integration validation and final retirement state are
recorded in the same private evidence directory.

## Merge validation

The merge retains all 118 FreeBSD branch commits. The shared desktop native-test
fixture conflict preserves Linux's helper-prepared filesystem cases, FreeBSD's
actual Create selector, and conditional fixture retention. The only merged
product-source difference from the qualified branch is inside `cfg(test)`;
production bytes are unchanged. Small follow-up commits scope the FreeBSD test
selection and reconcile the retained GELI geometry/prerequisite documentation.

Frozen integration source `bde374cbb3934e9ac24ad4658b6fa9802e22c242` passes native
workspace check/test in run `20261128T160004Z-e971d333`: 181 passed, zero failed,
19 ignored. Run `20261128T160143Z-44a4c636` explicitly runs the affected real
Slint GUI callback with the installed canonical helper on a fresh GELI/XFS file:
create, caller write/sync, normal close, reopen/verify and final normal close
pass as UID1300. The actual test reports one passed, zero failed; its outer
runner counter is0/0/0 because the controller retains the raw test output.
The successful encrypted fixture remains closed at
`/tmp/lurker-host-finish-desktop-storage-20261128/fixtures03/gui-3844`.

Private `integration-workspace-receipts.tar` SHA256:
`928f77550d1146497a250a3ab142586daa87263cb2e794f6407a581b478f4725`.
Private `integration-gui-receipts.tar` SHA256:
`f41ef987b4943bc6d232cfd9ca92a6fa85892f7580ef14a57e9e4e10c7397a13`.
The runner sources/results, command recipe and production comparison are retained
alongside them. Final host inventory has no MD/GELI/native session, live test
worker or runner lock. The temporary protected mountpoint is removed; boot and
original rc.conf are unchanged. No package reinstall or reboot was required.
