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
