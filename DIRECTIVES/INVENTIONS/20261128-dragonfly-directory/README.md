# DragonFly directory-engine inventions — withdrawn for the first release

Status: **DORMANT / NOT A PRODUCT ROUTE**. Archived at the user's instruction on
2026-11-28. The user requested preservation of the rationale, implementation and
sample code for potential future value, followed by reversion of active product
logic and workflows. Unproven Lurker inventions must not affect the first release.

This archive deliberately includes the connected experiment, rather than leaving
its broker, provider, builder or unfinished core pieces active elsewhere.

## Provenance and contents

- Experimental branch: `host-finish-20261128-dragonflybsd`.
- Last committed experimental snapshot:
  `6282aecd2ee84f1657249a167e710ba3959783f7`.
- Preserved future-review branch:
  `archive/dragonfly-directory-inventions-20261128` (created at the archive commit,
  before reverting the active integration; never merge wholesale into a release).
- Pre-experiment integration baseline:
  `c8148ab2010aad831da7984e3ccf965fa08d32ae`.
- `source/`: 136 complete source/context samples, retaining original repository
  path names with an additional `.sample` suffix. All are non-executable.
- `snapshot.json`: original paths, sample paths, byte counts and SHA-256 values;
  also identifies active product paths and their expected baseline hashes/absence.
- `patches/integration.patch.sample`: the committed experiment's exact change set
  against that baseline, including native sources and active integration changes.
- `patches/withdrawal-draft.patch.sample`: the uncommitted exclusion draft written
  immediately after the no-boutique reminder. It records intent and chronology;
  it is not a second implemented or tested candidate.
- `DESIGN.md`, `VALIDATION.md`, `RECOVERY.md`: reasons, mechanisms, observed limits,
  evidence and retained native resources.

The samples preserve what was attempted, including flaws and incomplete work.
Nothing here is approved for installation or execution. Restoring a sample would
also require its exact reviewed upstream sources and native environment; moving
it into a build path is not an approved resumption procedure.

## Why it was attempted

The assigned retained work asked for gocryptfs, CryFS and Cryptomator directory
workflows on five DragonFly backing filesystems. Native FUSE operations needed
root, ordinary ciphertext I/O needed the login account, CryFS's `mlock` failed
for that account, and released upstream platform bindings/lifecycle behavior
were insufficient for the attempted route. The experiment tried to bridge those
constraints while preserving encryption formats, caller ownership and normal-close
proof. It expanded into a custom security/lifecycle integration. That expansion
is precisely why it is withdrawn under the user's clarified release policy.

An experiment that works in selected fixtures is not equivalent to a mature,
upstream-supported product technique. There is no first-release exception here.

## Withdrawal boundary

Restore the branch's shared core/trust/builder edits to the named baseline and
remove its added native engine/provider/broker recipes from active paths. Keep
historical reports and evidence. DragonFly public directory admission was never
completed; it remains unavailable in this release source. The already qualified
native LUKS1/VeraCrypt disk/container routes are outside this withdrawal.

No kernel patch or deep-memory inspection was installed or performed in this
experiment. That fact does not qualify the custom userspace mechanisms for release.


## User clarification, 2026-11-29

The user explicitly retained CryFS block-publication fix 1 and measured startup
allowance 2 in code, and excluded custom allocator/bootstrap 3 from this session.
Commit `9fdaf7e56f88347ab407f9c7460edc566e89c988` copies only the ordinary
exclusive-create blockstore patch into active source and supplies the startup
allowance in the existing shared core. It restores no allocator, root bootstrap,
custom broker/provider bridge or six-module experimental core integration.
The upstream key allocator is unchanged. The allocator experiment stays dormant.

The original samples, snapshot hashes and baseline rollback receipts are historical
and remain unchanged. They do not describe the post-clarification product source
as byte-identical to the rollback baseline. See
`DIRECTIVES/PLAN/HOST_FINISH_20261128/DRAGONFLY_REMAINING_20261129.md` for the retained
fixes, validation scope and all remaining tasks. Historical full-engine passes
that depended on allocator 3 are not current release qualification. Existing old
failed native workers remain a separately accounted cleanup obligation.
