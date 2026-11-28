# Debian branch integration and evidence retention

The user authorized pushing the individual Debian commits, merging this branch
into `main` without squashing, pushing `main`, and retiring the local/remote
branch and dedicated worktree. Unrelated main-checkout edits remain outside
this change.

Before worktree removal, preserve all 70 ignored runner-evidence files
(458,653,878 bytes) at their same `target/remote-test/<run-id>/` paths beneath
`/home/adjutant/workspace/engineering/adjutant/lurker/`. Verify each file's
SHA-256 and mode before removing its worktree copy. These are logs, manifests,
results and source archives, not additional uncommitted implementation changes.
The main-checkout Debian evidence already contains the storage-test archives,
package, raw-analysis receipts, checkpoints and final inventories.

Retention manifest and completion receipt belong under the canonical checkout's
`target/goal-validation/host-finish-20261128/debian/retirement/` as
`untracked-evidence-manifest.json` and `completion.json`. They record exact file
hashes, original commit ancestry, merge/push identities, preservation of unrelated
main changes, and local/remote branch and worktree removal. This note records the
authorized procedure; the completion receipt records its verified outcome.

Existing Debian runtime evidence retains its original product/harness identities.
Branch integration is not a fresh whole-project runtime or release qualification.
