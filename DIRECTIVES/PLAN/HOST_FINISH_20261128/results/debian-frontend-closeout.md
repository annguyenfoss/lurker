# Debian affected frontend acceptance — completed follow-up

This closes the two remaining requirements identified in
`debian-interruption-audit.md`: current affected desktop storage acceptance and
an audit that requires it. All six tags in `../debian.md` are now accounted for
within their assigned scope. No production behavior or finalized filesystem
support score changed. Cross-host merge/release and unrelated matrix expansion
are outside this host assignment.

## Actual validation and acceptance boundaries

Run `20261128T140939Z-fc9ae842`, frozen harness
`807efa8c8a1db5ec527a720ef95ec159881fe415`, passed:

- Desktop unit suite: **48 passed, 0 failed, 1 ignored**. The ignored native test
  was then explicitly selected for the three cases below; it was not silently
  counted by the unit suite.
- Current native-default LUKS2 desktop create, mount, synced write, normal close,
  reopen/byte verification and final normal close: **1 passed**.
- Helper-prepared LUKS2/NTFS file fixture: real desktop Auto-open/mount callbacks,
  1 MiB deterministic payload write/sync, normal close/reopen, byte comparison,
  synced append and new file, normal close/reopen, both byte comparisons and final
  normal close: **1 passed**. All three native mount observations are `ntfs3`.
- The equivalent UFS2 flow using the repaired installed external driver:
  **1 passed**. All three mount observations are `fuse.ufs`.

The actual caller/effective UID is 1300. Fresh mounted roots are checked for
caller ownership and mode 0700. Both explicit-filesystem cases log the complete
ordered lifecycle and six successful normal closes in total. Their successful
fixture trees were removed after normal teardown. The current native-default
case has two additional normal closes.

Linux desktop creation uses its native default filesystem; it does not expose
an NTFS/UFS2 selector. Explicit-filesystem preparation uses the installed helper's
JSON API with credentials on stdin. Actual desktop open/close callbacks use the
ordinary desktop helper client and retain all capability checks. This is not a
claim of desktop-selected NTFS/UFS2 creation. The test invokes real callbacks with
Slint MinimalSoftwareWindow/software rendering; the installed winit/X11 window
has its separate existing receipt. No manual GUI clicking is claimed.

## Exact candidate and test provenance

Installed application source remains
`6b58e2cb2f0ea7344f9ac101d691e39a7ca0ae02`, package
`0.1.0+hostfinish20261128.6b58e2cb2f0e`. Installed application binaries were reused; a fresh desktop test executable
was built. Only the existing opt-in desktop test module changed. The controller
verified **140** application/Cargo input hashes against the candidate, using the
unchanged production prefix before `#[cfg(test)] mod tests` for `main.rs`.
`../debian-frontend-inputs.json` records that explicit normalization rule and every
expected input hash. Production code and all other application/build inputs match.

The freshly built desktop test executable SHA-256 is
`f671232b2d9a12224db8e7690bedba331cfca57be6f8eee22794426f36f77d5c`.
The installed helper remains
`42247efaa6db594c12f67ff8f2e9d9cb19daba18688d3812033b812eae4981a7`;
installed desktop remains
`51cd50080880faf49568b3d7f810e8ce397d533a712048cd2750663238801c6c`.
External UFS2 driver remains
`0526e98913c851c8c8781f174f295e57dcdae082c8c1889dbd6c22337e6ec65c`.
The full installed 1,115-file manifest, trusted ancestors, all three product
hashes and empty `dpkg -V lurker` output pass again in the final audit.

## Stronger completion gate

Run `20261128T141303Z-9ee3059a`, frozen harness
`721ca88156c399cf3ffe9e8211a2243d079b2795`, passed retention,
frontend-gate regression and final audit. `../debian-final-audit.py` now requires
the actual current frontend storage receipt, source/product identities, matching
raw-log hashes/events, expected mounted filesystem types, zero exits, complete
persistence lifecycle and normal teardown. A window-only receipt cannot satisfy it.

`../debian-frontend-gate-check.py` accepted the actual receipt and rejected all
six variants: window-only, storage disabled, missing UFS2, wrong helper bytes,
incomplete lifecycle events and wrong product source. These are six rejection
checks, not six new storage tests. The complete previous namespace/privacy,
package, payload, repaired-driver, boot and historical failure-preservation gates
also pass. The original final-audit-1 result remains preserved and is superseded.
The earlier 199 workspace tests, 28 repaired-driver tests and 12 namespace scopes
covering 132 actions were reused under their original identities, not rerun or
relabelled as new frontend tests.

## Failed attempts and retained evidence

- `20261128T140443Z-aa0a41bc`, harness
  `0284ac7e43a0ba3f4c512f0225b749497905e439`: desktop unit suite passed 48/0/1;
  the first native case failed its mount-type assertion because setting the
  DragonFly-only UI property on Linux still created default Btrfs. The exact
  observed mount was rejected; normal fixture close passed. This was a test
  setup error, not an NTFS functional failure or successful NTFS acceptance.
- `20261128T140709Z-697c7cbc`, harness
  `6bd10d002c608f5788578387a87b99604c65ab40`: unit suite again passed 48/0/1 and
  the native-default callback case passed. Explicit-filesystem fixture setup via
  the desktop client was rejected by its DragonFly filesystem capability check
  before creation. Setup was corrected to the installed helper's direct API;
  no production check was weakened.

Both failed receipts/logs and source snapshots are preserved. The terminal
retention stage copied both failed fixture trees off tmpfs, compared every file's
bytes, size and mode, then removed only their verified original temporary paths.
The first closed Btrfs ciphertext and private synthetic recovery credential remain
under `desktop-storage-1/retained-fixture`; the second failed setup tree remains
under `desktop-storage-2/retained-fixture`. Successful fixtures were not substituted
for these failures. All three frontend jobs and the final audit job have retained
source/results/logs under `retained-frontend-jobs-1`. The exact test executable is
retained as `desktop-storage-3/test-binary`.

Local evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/debian/`.
Remote evidence root:
`/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128/`.
Runner manifests and collected results are in this worktree's
`target/remote-test/<run-id>/`. Archive SHA-256 was compared after collection;
seven decisive archive members, including raw callback logs and test executable,
were independently compared with their recorded hashes. This collection check is
local evidence analysis, not an engineering test on the workstation.

| Collected evidence | SHA-256 |
| --- | --- |
| `validation/frontend-storage.json` | `440737d6feb32564822b0f2a11cf92eebd7e365120c82bd77ea1519be8cc56cd` |
| `validation/frontend-retention.json` | `c024b8bc891f745ebe35f1a9d481e43c211a6a912d3c3905753c161873519d1a` |
| `validation/final-audit-2.json` | `4a20627307282d10c9cac5b41b3980eadcb4ae147d4eae35bff1750c79dce92a` |
| `validation/frontend-final-inventory.json` | `0ce92f8f64ac678107725da76817c697bbbd51f930ab99eba847fb7a3687d9bd` |
| `validation/frontend-closeout-evidence.tar.gz` | `3b72fa4f1a4d9844ab53c6522d82bb93765f0217fa2fc0a2e62a8ee14e9060b0` |

Post-run inventory at **2026-11-28T14:14:09Z**: no active test workers,
loop devices, mappings, plaintext mounts, loop-lease directories, frontend
fixture roots or runner lock; only the inert folder lock remains. Default
`6.12.118+deb13-cloud-amd64` and boot
`4445b401-a9b1-4b58-876d-7c96a95b5172` are unchanged. Root has 2,800,836,608
bytes free; evidence disk has 10,649,755,648 after the 391,352,311-byte archive.
Evidence/scratch UUIDs and serials are unchanged; scratch remains closed and
untouched. No authorization, boot hook, package or kernel change was introduced.
The host claim is released after this closeout. No assigned actionable work
remains; historical failed UFS2 plaintext integrity remains unproven and the
external driver's experimental-write/no-ACL limitations remain explicit.
