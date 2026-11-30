# Future macOS and Linux interoperability work

Lurker's cross-platform value is that the same encrypted data can be used on
macOS and Linux. Two improvements remain worth investigating with established
facilities: better gocryptfs metadata handling on ext4 backing storage, and
VeraCrypt Btrfs/XFS on identified physical partitions. Neither current limitation
establishes an unavoidable upstream ceiling.

The user deferred these improvements on 2026-11-29. This directory also records
two related follow-ups: a macOS VeraCrypt flush-forwarding question and explicit
round-trip qualification between the two operating systems. No job is active
for these items. Desktop interaction testing remains outside the agreed scope.

## Work items

| Item | Current fact | Future work | Status |
| --- | --- | --- | --- |
| [gocryptfs on ext4](GOCRYPTFS_EXT4_METADATA.md) | The recorded fresh backing configuration with `noapplexattr` passes namespace and persistence checks | Evaluate an established driver with complete native attribute handling; preserve existing vaults | Deferred improvement |
| [Physical Btrfs and XFS](BTRFS_XFS_PHYSICAL.md) | The macOS native guardian route is qualified for writable VeraCrypt file containers; the physical route accepts exFAT | Assess reuse of VeraCrypt's existing decrypted-file interface for an external GPT partition | Deferred integration and qualification |
| [VeraCrypt flush forwarding](VERACRYPT_MACOS_FLUSH.md) | The reviewed pinned source registers its FUSE `fsync` callback only for Linux | Establish actual macOS forwarding, native synchronization and error propagation | Open source-review question; no runtime failure established |
| [Round-trip qualification](CROSS_PLATFORM_QUALIFICATION.md) | The completed Mac tests demonstrate the recorded local workflows | Exercise the same encrypted storage on both OSes, including ownership, attributes and filesystem features | Proposed qualification, not executed in this future-work batch |

The flush question also concerns existing VeraCrypt file containers. It should
not be treated solely as an optional physical-device feature. Investigate it
before strengthening durability claims or admitting a new physical route.

## Proposed order

1. Resolve the flush-forwarding question using an owned file fixture and ordinary
   userspace diagnostics. Preserve the current normal-close/reopen results under
   their actual scope.
2. Establish round-trip baselines for the existing gocryptfs/ext4 and VeraCrypt
   Btrfs/XFS file-container routes before introducing another driver or source
   kind. Identify ordinary ownership or format-compatibility constraints.
3. Evaluate one native-attribute ext4 backing candidate. Keep the current working
   configuration unless a candidate provides a demonstrated benefit without
   weakening lifecycle, privacy or interoperability.
4. Assess and implement the physical partition route only if the existing
   decrypted-file interface and native device lifecycle are sufficient. Use
   disposable virtual partitions before an explicitly assigned physical sample.

These are bounded investigations and ordinary integration changes. Stop a branch
that requires new encryption, kernel behavior, a new filesystem implementation,
a replacement FUSE/FSKit framework, or a large custom device-emulation system.
Do not introduce network mounts or VM transport as fallback.

## Relationship to completed work

The agreed macOS CLI closing batch is complete. These notes do not revise its
support scores or relabel its successful tests as failures. The broader questions
here have their own evidence boundaries and must receive their own results.

Reference source: documentation baseline
`6c57298166f67b68b47585febef2d351ac7d9bd7`, originally reviewed on branch
`host-finish-20261128-macos`. Use the commits and completed results to identify
that implementation even after branch retirement. Before future work, compare
against current main and review any subsequent integration changes.

| Identity | Recorded value |
| --- | --- |
| Latest qualified product source | `52e62497647e238cb0cb52af97fa753c3e6e5c87` |
| Latest developer DMG SHA-256 | `3c8c28a15af59add84dc492e7d0eb186bba66f7b095701a011b455575b365193` |
| Latest CLI SHA-256 | `a0f882f015e754bb39ac6dc3fae36530ac4bcf7891a1beb29ae1c2a386064bb5` |
| Targeted ext4/exFAT closing run | `20261128T163746Z-029af34e` |
| General native-only CLI run | `20261128T155805Z-ca3c8ba3`, followed by successful audit `20261128T160129Z-5990c5f1` |
| Original filesystem qualification product | `b1219d28fd90bbc26c0c20378fe27fc66efd34df` |

The latest targeted checks passed 15 CLI operations for each backing combination,
plus 15 operations through each direct packaged-engine control. The earlier
general suite passed 80 CLI checks. These counts describe distinct workloads,
not a combined filesystem certification or an inter-OS round trip.

The ext4 investigation's literal pristine-upstream FSKit comparison remains
unavailable with its pinned upstream inputs. The user accepted the explicitly
different native macFUSE control as the bounded disposition. Future metadata work
does not authorize inventing another transport to manufacture that comparison.

Detailed completed results:
[macOS host finish](../../PLAN/HOST_FINISH_20261128/results/macos.md).

Private historical evidence resolves relative to the canonical checkout:
`target/goal-validation/host-finish-20261128/macos/`. Its absence in another
worktree does not imply missing historical execution. Source snapshots downloaded
for the subsequent review are preserved under the canonical evidence directory's
`interoperability-source-review/`, with transfer hashes in
`worktree-evidence-transfer.json`. The upstream URLs in the topic notes remain
the primary references. Refresh versions and pins before work.

## Boundaries for a future execution phase

- Read `DIRECTIVES/LLM/CODEBASE.md`, `DEVELOPMENT.md`, `ENCRYPTION.md` and
  `FILESYSTEM_QUALIFICATION.md`, and the current kernel-scope reconciliation.
- Use the existing remote runner and test harnesses. Keep Mac execution on Buran
  and Linux execution on the assigned Linux host; the workstation remains the
  editor and coordinator.
- Never reboot or shut down Buran. Ordinary extra close/reopen remains its
  persistence check. Do not turn this proposal into a power-cut campaign.
- Reconcile current locks, process birth/boot identities, mounts and retained
  failures before mutation. Historical PID or device names are not authority.
- The retained Toshiba/LFBACKING storage and negative guardian fixtures are not
  disposable resources assigned by these notes. No USB mutation is authorized.
- FUSE and filesystem prerequisites remain separately installed and controlled
  by administrators. Never elevate a user-writable executable or driver.
- Preserve network implementation code for legacy purposes without selecting it
  for new supported mounts. Preserve old close/recovery behavior where required.
- No new backend/OS pair, public release, main merge or desktop test is implied.
