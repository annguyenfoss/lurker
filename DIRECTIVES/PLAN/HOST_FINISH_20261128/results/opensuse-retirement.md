# openSUSE evidence preservation before worktree retirement

The user requested preserving the existing small commits, pushing the host branch,
merging and pushing main, then removing the host worktree and local/remote branch.
This note records evidence custody before those integration and retirement steps.

All 50 ignored files in the openSUSE worktree (327,648,143 bytes) were moved to
the canonical checkout at their original relative `target/remote-test/` paths.
They include ten runs' dispatcher logs, manifests, results, source manifests and
frozen source archives. Every destination size and SHA-256 was verified. No
untracked or ignored files remain in the worktree. No existing destination was
overwritten, and unrelated canonical working-tree changes were preserved.

Canonical checkout:
`/home/adjutant/workspace/engineering/adjutant/lurker`.
Private custody inventory:
`target/goal-validation/host-finish-20261128/opensuse/worktree-retirement-files.json`.
Qualification evidence already resides under the same canonical host evidence
directory; remote fixtures and installed artifacts retain their documented paths.

The qualified branch head before this documentation change was
`3dd97d865bac3271acdb46cfebd8c8a1ed8b2293`. The completion report is
`DIRECTIVES/PLAN/HOST_FINISH_20261128/results/opensuse.md`.
This documentation-only custody change requires diff/reference review; existing
native validation results remain attached to their original source/artifact IDs.
