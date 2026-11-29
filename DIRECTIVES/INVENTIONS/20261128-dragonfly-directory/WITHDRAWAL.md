# Withdrawal record

Archive commit: `f8fe0b5` on future-review branch
`archive/dragonfly-directory-inventions-20261128`.

Active-code rollback commit:
`deef414c935d9510bd18cd7c4d2b55f52fd6ba7f`.

The affected core, trust, builder and native source trees match the handoff
`c8148ab2010aad831da7984e3ccf965fa08d32ae` exactly, including absence of the six
new core source files and all added engine/provider/broker recipes. Public
DragonFly directory model/helper/desktop admission was never completed. The
canonical shared checkout was inspected read-only: the experimental entry-point
files are absent there too; unrelated work was preserved.

The archive is deliberately outside runtime source and uses `.sample` extensions
and non-executable modes. Existing native ABI-only context files from the handoff
are not engine integration and remain unchanged. There is no test/build/staging
activation of archived samples. No experiment is queued or authorized to resume.

Native verification: `20261128T161134Z-3efd387d`, frozen rollback source `deef414`.
Its archive/source isolation check passed: 136 sample contents/hashes/modes,
both saved patches, active core/builder hashes and native tree membership matched.
The 19 shared folder-builder regression tests passed. The exact worker-free exFAT
backing normally closed while both older failed backing sessions remained
unchanged. Workspace check passed. Workspace tests passed134 with zero failures and five
existing native tests ignored (including the explicitly configured GUI/native
fixture gate). No archived code was used in those stages. The runner is terminal
passed and its host lock is absent. `withdrawal-evidence-index.json` retains the
final native results/log/cleanup hashes.

Historical pilots and source implementations are not release support claims.
Correction after user clarification: archive/revert was side work; the original
directory-engine campaign remains active. The earlier "superseded" disposition
was an interpretation error. Continue eligible proven integration while keeping
these unproven inventions inactive, under `DIRECTIVES/INVENTIONS/README.md`.

For later integration: a checkout that never consumed the experimental series
needs the archive/documentation commits only. Do not blindly apply the rollback
commit over another owner's qualified changes. The canonical checkout was not
modified by this withdrawal; changes were made in the dedicated DragonFly worktree.
The frozen future-review branch preserves the pre-withdrawal experiment and notes;
use this directory's latest withdrawal/recovery record for subsequent disposition.

Final validation source was the rollback commit `deef414c935d9510bd18cd7c4d2b55f52fd6ba7f`;
subsequent commits change documentation/evidence indexes only. Final disposition:
archive and rollback complete; no further experimental engine, provider, memory
allocator or lifecycle work is active or queued. Retained failed host fixtures
remain isolated and accounted in `RECOVERY.md`; this is not a claim of a clean host.

The user's subsequent resume instruction restores the original goal, not blanket
permission to reactivate this archive. Ordinary native API/ABI wrappers are to be
assessed on their actual effect and upstream provenance, separately from the
custom security allocator and replacement lifecycle protocol. Source samples here
remain historical reference, including ordinary adapter context preserved with
the connected experiment; archive membership alone is not a technical verdict.
