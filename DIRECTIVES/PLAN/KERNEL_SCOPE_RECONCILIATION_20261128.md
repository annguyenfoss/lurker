# Kernel/configuration scope reconciliation — 2026-11-28

The user reaffirmed: only established upstream/mainstream patches and documented
configuration or parameter procedures may supply kernel/filesystem capabilities.
Lurker must not invent kernel code, patches, ABI changes, lifecycle hooks or a
boutique kernel/driver port to make a pair work. This applies equally to boot
kernels, modules and embedded kernels such as LKL. A customized build using
established inputs is allowed; local invention is not.

This note reconciles existing source and records. It does not start builds,
tests, host changes or previously cut work, and does not change any finalized
filesystem support score or reopen any FINISHED pair. The authoritative general
boundary remains `DIRECTIVES/LLM/DEVELOPMENT.md`.

## Existing work and disposition

| Work | Recorded provenance / actual change | Disposition |
| --- | --- | --- |
| Arch UFS1 | Exact official matching Arch source/headers; unchanged UFS C/header files; existing `CONFIG_UFS_FS_WRITE` selected through documented module build flags. | Eligible configured route; completed. |
| Ubuntu UFS1 | Authenticated exact Ubuntu source and matching headers; unchanged UFS source; same existing write option. | Eligible configured route; completed. |
| Gentoo current-kernel UFS1 | Manifest-verified upstream/Gentoo source; unchanged selected stable UFS patch hunks; existing write option and matching prepared headers. | Eligible configured route; completed. Upstream's experimental-writer label remains documented. |
| NetBSD HAMMER2 | Established external driver's existing `HAMMER2_WRITE=1` build option. | Existing configuration, not a locally invented writer. Preserve its recorded qualification. |
| Linux unprivileged FS5 kernel configuration | Existing upstream FILE_LOCKING, EXFAT_FS and NTFS3 options; documented Kbuild generic-header selection using the existing upstream header. | Prior source review classified these as established configuration/build integration. Userspace transport changes and native functional evidence are separate. |
| FreeBSD LKL prerequisite | Seven official Ports patches; documented CPython fork-context selection affects the header-generation build process. No local kernel host-operations slot/shutdown hook in this admitted source route. | Prior source review found eligible established inputs/build integration. Userspace lifecycle and actual product admission remain separate unfinished work. |
| macOS linker visibility | Apple's documented export-list procedure preserves existing APIs; pre-existing released Darwin vendor source is distinct from inventing a port here. | Linker procedure is established. Vendor maturity/suitability and product lifecycle qualification remain separate; this is not blanket approval of arbitrary vendor/local kernel patches. |
| NetBSD ZFS graceful shutdown | Existing documented `/etc/rc.shutdown.final` facility with scoped normal pool export. | Host configuration/userspace integration, not a kernel repair. Standalone proof and uncompleted encrypted-CGD proof remain distinct. |
| NetBSD/OpenBSD/DragonFly experimental LKL routes | Locally added `timer_quiesce` host-operations ABI field and kernel shutdown call; no qualifying upstream/mainstream patch provenance established. | CUT. Preserve historical code/evidence; do not rebuild, execute or resume dependent filesystem admission. |
| NetBSD LKL syscall-bounds repair | Locally authored change checks the syscall number before indexing the handler table. Current dirty patch still contains it. | CUT. A conventional correctness fix is still an invented kernel patch without established qualifying provenance. |
| Proposed NetBSD ZFS host-ID kernel repair / FreeBSD FUSE RENAME2 kernel invention | Local kernel behavior would have been needed; no established replacement was demonstrated in the retained assessment. | Cut/unstarted proposals are not actionable work. Existing documented configuration alternatives are assessed independently. |

Ordinary Lurker application/helper code and native userspace integration are
judged separately by their actual effect. Calling a component a userspace library
does not exempt an embedded kernel change, and placing code under a kernel-source
directory does not alone prove it changes kernel behavior. The established
capability must come from the eligible OS/driver inputs.

## Sources checked

- `DIRECTIVES/LLM/DEVELOPMENT.md`, Kernel integration boundary.
- `DIRECTIVES/PLAN/NATIVE_FRESH_20261127/KERNEL_SCOPE_AUDIT.md`, including its
  established-integration review and cut-route provenance.
- `ARCHLINUX_UFS1.md`, `UBUNTU_UFS1_CONFIG.md` and `GENTOO_UFS1_CURRENT.md` under
  that round: exact sources, effective configuration, build steps and completion.
- `NETBSD_RESULTS.md`: HAMMER2 write option, documented ZFS shutdown configuration
  and retained experimental-route cut.
- `native/openbsd/lkl/KERNEL_PROVENANCE_AUDIT.md` and
  `native/dragonfly-filesystems/lkl/SCOPE_CUT.md`.
- Current patch contents: Linux FS5 configuration/header changes, FreeBSD host
  integration, macOS symbol visibility and the BSD timer-hook/syscall changes.
- Private prior provenance review:
  `target/goal-validation/native-fresh-20261127/audits/established-integration-10fbc99/root-scope-reassessment.json`.

This is reconciliation of recorded provenance and current source, not a new
upstream release search or a fresh native qualification run.

## Stale wording and future pair agents

The older `KERNEL_SCOPE_AUDIT.md` contains chronological statements that Arch/
Ubuntu configured-UFS1 work had not started and that some host work was active.
Later UFS1 reports and the 2026-11-28 status audit supersede those execution-state
statements. Its policy and cut classifications remain applicable. Do not repeat
completed UFS1 jobs, interpret preserved experimental sources as queued work or
describe an old running label as a currently verified process.

Each pair handoff must name the established source/version, published patch or
documented procedure, hash/configuration diff and source domain before any such
prerequisite work. Reuse exact valid prior reviews. If an eligible route does
not exist, retain the finalized capability limitation and continue the agreed
in-scope work; do not invent missing kernel functionality or start an upstream
acceptance project to turn local invention into an eligible prerequisite.
