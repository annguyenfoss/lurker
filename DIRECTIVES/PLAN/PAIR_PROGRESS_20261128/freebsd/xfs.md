- FreeBSD
  - XFS
    - Completion: 3/5
    - Completion judgement: The native formatter, writable external driver and substantial guardian primitives exist, but the service candidate is uncompiled and the real worker, privileged provider custody and core session lifecycle are not integrated. Completing and qualifying that retained userspace work is substantial; this is neither a documentation closeout nor a small final test.
    - Filesystem support: 2/5 (finalized and unchanged).
    - Support note: Native formatter and writable driver controls passed; product write admission remains disabled. The fixed capability score is independent of the unfinished product integration.
    - Remaining works:
      - XFS-GUARDIAN: Finish and natively qualify the service composition, standalone bootstrap and finalization/ACK policy, actual worker progress integration, and native READY/global mount-absence callbacks. Preserve failed or ambiguous custody and correlate successful worker exit with completion.
      - XFS-CORE-CUSTODY: Integrate trusted external-driver discovery, live completion negotiation and persisted source/status/guardian/mount identities into the BSD session/create/open/close/recovery paths. Implement and qualify the root-to-caller and GEOM character-provider boundary; only then replace the current create/write guards.
      - XFS-ENCRYPTED-QUALIFICATION: Exercise actual approved encrypted container and applicable device workflows through the integrated route, including caller payload and namespace persistence, credential/duplicate/busy/failure controls, normal close/reopen and ordinary guest reboot. Existing manually assembled GELI512 controls are supporting evidence, not these product results.
      - XFS-PACKAGE-FRONTENDS: Qualify the resulting installed CLI, desktop/helper and external host-prerequisite relationship, with exact artifact provenance and affected packaging/install checks. Update the guarded-path documentation from actual results while preserving the finalized support score.
    - Complexity:
      - XFS-GUARDIAN — High: Existing primitives reduce implementation scope, but the candidate currently uses dummy workers and supplied native callbacks; owned exit, timeouts, final status failures and replayable retirement must work together in a real service.
      - XFS-CORE-CUSTODY — High: Durable session identity, privilege separation, provider lifetime and recovery must share one fail-closed authority across separately invoked product operations. The current record parser is not that integration.
      - XFS-ENCRYPTED-QUALIFICATION — High: It spans encryption, native mount identity, caller I/O, failure retention and shutdown across the actual product path; direct driver passes cannot substitute for it.
      - XFS-PACKAGE-FRONTENDS — Medium: Existing packaging and frontend infrastructure can be reused, but it must ship and validate a newly integrated lifecycle while keeping filesystem/FUSE facilities administrator-installed.

Evidence inspected

- Current source was fingerprinted at HEAD
  `7b3faa96c295e8c474d3f8ac44c37172ce818886`; the round's pre-documentation
  baseline is `25d480a92052551cc7b61a7ca9bef9417a4af684`. The installed
  `lurker-0.1.0` package reports source
  `d601bc5c4d2af95ecf24145829d7c282a8284791`. Relevant file hashes and dirty
  status are retained in the private `source-review.json`.
- `crates/lurker-core/src/bsd/freebsd/filesystems.rs:11` rejects XFS create;
  its mount dispatch rejects writable XFS and still names
  `/usr/local/bin/lklfuse`. Formatter scaffolding separately calls native
  `mkfs.xfs` after exact 512-byte provider checks. `bsd/freebsd/lkl.rs` contains
  private status-record/lease scaffolding; `bsd.rs::Session` has no guardian/LKL
  lease or live completion client. Neither the external builder nor the core
  incorporates `guardian-service.h`.
- History separates the implemented pieces: `b432db4` checked LKL halt;
  `c414c21` added status parsing; `dd367f2`, `837753d`, `0f96061`, `18f8487`,
  `68a1ea3`, `959232d` and `b27c02d` added native guardian primitives. The current
  service header and its eleven-case control source are untracked WIP, alongside
  dirty incremental stream changes in `guardian-platform.h`. `lfbs_begin`
  currently accepts only a non-root same-UID regular source, explicitly excludes
  character providers and leaves standalone finalization/ACK and external
  Session discovery unsupplied. The README expressly records no native
  compile/execution of that source batch; no service-named receipt was found in
  the inspected remote top-level/build-log buckets.
- Fresh SSH observation at `2026-11-27T18:59:32Z` found FreeBSD
  `15.1-RELEASE-p7`, GENERIC `bb03631fe3b7`, boot identity
  `1795775080.353206`. The installed external prerequisite
  `/usr/local/sbin/lklfuse-host-io` is root-owned mode 0555 with SHA-256
  `0535ad961bbbb06997586465288fdd47fc782b7a34f326b8e31116caecce93df`.
  The separate legacy `/usr/local/bin/lklfuse` hashes to
  `1a882fffe5f2b8bbc79e98d865b2e7b946f4642c75d7c2faebec1530f0ca9439`.
  Host FUSE2 is `/usr/local/lib/libfuse.so.2.9.9`, SHA-256
  `982c9bbb908166ab4d16acce148e65c549648e72f21586e8c9fc1d0345bec6ad`.
- Independently read the retained actual XFS driver logs and caller payload
  logs from these remote fixtures under `/srv/lurker-fresh-20261127/fixtures/`:
  `lkl-native-request-lklfuse-host-io-final12-1795755840/xfs/` and
  `lkl-native-request-geli512-lklfuse-host-io-final12-1795755906/xfs/`.
  Each records UID/EUID 1300 write, append and verify phases, matching final
  five-file hashes, three normal driver exits of zero and no remaining mount.
  Regular-file command logs 008/012/015 and GELI512 logs 012/016/019 contain
  the actual payload results. These are explicitly native external-driver
  diagnostics, not Lurker admission or package passes. The driver-log
  `reboot: Restarting system` line is embedded LKL shutdown, not a guest reboot.
- The remote original stock-driver failure
  `native-filesystems-1795725868/xfs/command-08.log`, read with scoped authorized
  root access, contains `OSError: [Errno 9] Bad file descriptor` during append
  and fsync. Shared final12 fault evidence records injected fsync EIO despite
  later successful fsync; its result retains driver exit 1/final error. Local
  final12 results, halt/constructor controls and source manifests remain under
  `target/goal-validation/native-fresh-20261127/hosts/freebsd/validation/lkl-driver-final12/`.
- Read actual remote primitive output: identity 29 checks, spawn-v3 41,
  IPC-v2 663, status-v1 570, public-v2 646 and endpoint-v2 75. These use regular
  files, sockets and dummy children. They do not qualify root transitions,
  GEOM guardian integration, LKL worker admission or encrypted product teardown.

Completed scope and eligibility

The native formatter, external driver payload/barrier/error/checked-halt
controls, status parser and guardian primitives are completed within their
recorded scope. No passing work was reopened. The eligible prerequisite remains
LKL revision `86dd3afb590eccc1903611bdaa8bac87757eb80d` with the seven official
Ports patches pinned at `46cf3d9696491c61d91ecd22db11c7f7c1e62c24`, captured
upstream defconfig and documented build adaptation. The builder pins source
archive SHA-256 `d63cccf64ab8938389b0054e3e68ee467100bfc98475b1864ab7dac542d51317`
and local host-I/O patch SHA-256
`4fd6e10bbd70b132c0c0742acd574eec458d2f16725406c65a4f738e32ec10f6`.
The existing reconciliation admits these inputs and userspace integration;
this assessment requires no invented kernel hook, ABI or filesystem repair.

Active/stopped state and limits

No matching LKL, guardian, Lurker, compiler or build process was observed.
The native mount table contained no test mount; authorized `mdconfig -lv`
returned no devices and `/var/run/lurker-bsd` was empty. The guardian service
is inactive source work, not a running job. Historical v5 failed recovery
artifacts remain preserved; they are not a current blocked process or a reboot
pass. No host state was changed and no tests, builds, capability probes or
cleanup ran during this assessment.

The investigation was bounded to relevant source/history and the named retained
local/remote evidence. It did not search every historical cache or claim that
an unlocated receipt proves a regression. Current source fingerprints include
dirty WIP and cannot be substituted for executed artifact identities. Private
SSH outputs and `assessment.json` are under
`target/goal-validation/pair-progress-20261128/freebsd/xfs/`.
