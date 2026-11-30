# macOS branch integration — 2026-11-29

## Source and scope

Main baseline: `35ae6687c3533abb61d752764bc1ec6c22ee2b6d`.
macOS branch tip before integration: `9be42841bc9fb81c987dacff2556e4b7af257916`.
The merge `bbcd0b3d439201199319ca2d207bebbca781d42e` retains all 96 branch
commits absent from that main baseline; no squash or history rewrite was used.

Five shared files required conflict resolution: core capability exports, helper
capability JSON, desktop helper negotiation, desktop request construction, and
create-form Slint markup. The merge retains both FreeBSD and macOS capability
checks, filesystem selectors, request payloads, and their existing tests.

Validated merged source: `d0cd16bf25dbf569e42fd9b3a3a66e87e30d4479`. This is source integration validation on
Buran, not qualification of a newly built installer or a desktop interaction test.
The prior installed CLI/artifact qualification and exact frozen DMG identity
remain in [macos.md](macos.md). Deferred interoperability work remains in
[the future-work index](../../../FUTURE_WORK/MACOS_LINUX_INTEROPERABILITY/README.md).

## Validation and retained failures

- `20261128T172409Z-1cb7ae5e`: deployment stopped locally with
  `Argument list too long: ssh`, before any remote job or mount. The expanded
  source manifest exceeded the SSH argument-size limit. Commit `59b7f3b` sends
  metadata over stdin before the archive and adds a large-manifest regression.
- `20261128T172527Z-b5fee0ad`: runner tests and workspace check passed; workspace
  tests had 165 passes, one failure, and 12 ignored. The fence unit test failed
  during temporary-directory removal with `ENOTEMPTY`. Its timestamp-only fixture
  names could collide between parallel tests; the precise race was not traced.
  Commit `d0cd16b` uses exclusive directory creation with PID, timestamp, and an
  atomic counter. This changes test fixtures only. No fence fixture directory
  remained in the subsequent inventory.
- `20261128T172802Z-2fc87f1c`: all stages passed: `cargo check --workspace`;
  `cargo test --workspace --no-fail-fast` (166 passed, zero failed, 12 ignored);
  17 remote-runner tests; 18 macOS backend tests; one package test; and 11 native
  filesystem-builder tests. Ignored tests were not newly exercised.

The final resource audit records an idle remote runner, unchanged boot identity,
no owned test mount or active session, and the six intentionally retained failed
guardian fixtures. Those failure-evidence guardians were preserved. No reboot,
security setting, unrelated storage, or desktop privacy authorization changed.

## Preserved evidence

Paths below are relative to the canonical main checkout:

- `target/goal-validation/host-finish-20261128/macos/main-integration-evidence.tgz`
  contains 18 remote JSON/log files from the failed test run and final passing
  run. SHA-256:
  `ced47be5549613944f1c15e2ff059a099f9bf2672de535a61ceeb32e0e69cefc`.
- `main-integration-evidence-manifest.json` in the same directory records each
  archived file's SHA-256; all were checked after collection.
- `main-integration-resources.json` records the final remote resource inventory.
- `worktree-evidence-transfer.json` records 312 files (1,825,752,205 bytes)
  transferred from the original macOS worktree and research cache to canonical
  main, with content hashes checked and no destination overwritten.
- Local integration-run receipts, including the deployment failure, are preserved
  under canonical `target/remote-test/` before the integration worktree is removed;
  `integration-worktree-evidence-transfer.json` records that transfer.

These raw logs and artifacts remain Git-ignored. Tracked source, reports, and
future-work documents are included in the merge. Unrelated uncommitted changes
in canonical main were inventoried before integration and must remain intact.
