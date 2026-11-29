# Native guardian service control

Purpose: exercise a long-lived user-only guardian with a pre-thread spawned dummy
worker. `guardian-service.h` uses the unchanged protocol/runtime from `1f7a42d`.
It contains no LKL, FUSE, mount, encryption-provider or device operation and is not
wired into Lurker. No installation or product admission follows from this work.

The production inheritance boundary is worker channel FD 3 and exact source OFD
4. Guardian status stays CLOEXEC and exclusive to the guardian. Inputs are first
duplicated above the fixed range; Darwin `POSIX_SPAWN_CLOEXEC_DEFAULT` then retains
only explicit 0–4 actions. stdin is `/dev/null`; stdout/stderr retain owned logs.
Workers immediately mark 3/4 CLOEXEC before any possible helper execution. The
source is an owned, private, single-link writable regular file with an exclusive
claim. The candidate executable is held, hashed and checked around spawn. This
prototype's self check admits a protected login-user-owned candidate; trusted
administrator-owned installation policy remains a separate review gate.

Spawn returns READY only after checked temporary-FD closes and executable
recheck. A post-spawn failure returns RETAINED with the actual owned child and
channel, requiring the caller to preserve custody and reap. No uncertain close is
retried. The guardian alone persists progress/status and performs final barriers.
Worker messages are drained through EOF before normal owned-child wait, so queued
final progress survives child exit. Public streams bind native peer UID/PID/birth
and the complete session; native callbacks retain signal/backend policy.

Each service step is bounded. Startup, partial worker frames and post-CLOSE
completion have explicit deadlines. Retryable native busy does not start a close
timeout. A partial public frame times out only that connection. Lost replies do
not poison released-clean state; fresh requests can retry. Errors remain live and
retain custody. The library performs no forced worker cleanup or error retirement.

Native command (login user, new owned 0700 fixtures with short socket paths):

```
clang -std=c11 -Wall -Wextra -Werror -O2 -I native/lkl -I native/macos native/macos/tests/guardian-service-control.c -o /private/owned/service-control
/private/owned/service-control /private/owned/new-fixtures
```

Evidence root: `target/goal-validation/native-fresh-20261127/hosts/macos/validation/guardian-service-1/`.
The retained controller records exact inputs, commands, compiler, binary and log
hashes for each attempt; raw logs remain separate.

| Attempt | Command/log reference | Result |
| --- | --- | --- |
| 1 | `retained/guardian-service-1/attempt-1/compile.log` | Strict compile failed: missing `sys/random.h` declaration for `getentropy`; no service ran. |
| 2 | `retained/guardian-service-1/attempt-2/control.log` | 446 checks, nine cases passed; setup temporary-close handling then strengthened before freeze. |
| 3 | `retained/guardian-service-1/attempt-3/control.log` | 477 checks, ten cases passed; native system-library linkage only. |

Final cases: normal and busy retry completed with actual worker exit 0; three
lost-reply send errors retried cleanly; partial public input was refused without
poisoning the session. Startup hang, partial worker hang/EOF and completion hang
remained failures after the dummy later exited 0. A test controller forged a
valid-looking clean status and injected refusal of later error persistence; actual
worker exit 1 still produced a live error. Injected post-spawn source-duplicate
close EIO retained the owned child/source and refused completion. Actual original
source FD 3 and guardian status FD 4 exercised the dup2 alias boundary; workers
verified no inherited status FD 5 or non-CLOEXEC sentinel 100.

All owned children were reaped. Four cases used normal completion. Six fault
fixtures used explicitly labeled recovery after the dummy became terminal;
recovery is not a normal-close or durability pass. Only private 4 KiB regular
files and sockets were touched. No signals, reboot, USB writes or host changes
were needed. Mount identity values were control inputs, not native mount proof.
Remaining gates are production supervisor/driver integration, component/install
trust, actual native identity callbacks, provider lifecycle and core capability
fencing; platform signal policies must stay distinct.

Coordinator review: `root-service-control-audit.json` independently verifies all
126 reference hashes/sizes and archive members, full gzip CRC, the final native
receipt/log, committed service/common-runtime bytes and terminal process inventory.
It confirms 477 assertion executions, four normal completions and six retained
failures with separate fixture recovery. It adds no storage or admission claim.

## First real-worker composition (build/refusal checks only)

`lkl-guardian-launch.h` composes the existing service/runtime with an owned
regular source, guardian-exclusive status, spawn-self worker3/4 and source/session
BIND. `lkl-guardian-native.h` shares the real getfsstat identity/absence callbacks.
The external adapter's private `--worker-v2 POINT TYPE` validates that inheritance
before setup; it accepts no source/status pathname and cannot fall back after an
invalid BIND. Its observer/final drain now provide checked READY/ERROR/DRAINED,
including permanent I/O, credential, signal, IPC and cleanup failures. Shared
codec/runtime/service transitions are unchanged. No public guardian entry or
capability, core dispatch, provider or installed route is added.

Native gate evidence: `build/guardian-driver-integration-1/`. Eleven pure input
controls, real candidate compile/link, strict header syntax and version/invalid/
missing-FD refusals passed against released library `393adeda…7314cd`. No valid
worker BIND, LKL initialization or FUSE/storage/mount operation ran. Source review
caught repeated header staging before dispatch; it now occurs once after patch
application. First native dispatch passed the eleven tests, then stopped before
compilation because its envelope omitted unchanged provenance patch files. The
corrected envelope passed; all earlier source envelopes/logs remain separate.

At that initial composition, final standalone service exit/RETIRE acknowledgement
remained unresolved and RETIRED stayed live/replayable. The opt-in candidate
below adds an explicit terminal policy; its common wire/runtime are unchanged.
Partial launch resources remain explicitly owned, and a known launch/status error
withholds BIND before writable setup. Production startup/drain deadlines,
administrator-owned execution, actual mounted callbacks, provider lifecycle and
Create ownership still require qualification. Input consistency checks do not
establish administrator trust or product admission.

## Opt-in terminal retirement candidate

The Darwin service now has an explicit `terminal_retire` policy, disabled for
legacy callers. It preserves the common protocol-2 wire and runtime. Only after
live RELEASED_CLEAN and caller-confirmed outer-storage detach may RETIRE finish
the service: verify the actual owned worker exit0/channel EOF, persist retirement,
check source custody is closed, close the status/channel/executable references,
unlink only the captured socket, sync its held directory and check all closes.
Then send the bound RETIRED reply and exit with the checked metadata outcome.
A close error or missing terminal reply is not successful retirement.

`lgs_terminal_exchange` registers Darwin's existing EVFILT_PROC
NOTE_EXIT/NOTE_EXITSTATUS on the authenticated PID/birth **before** RETIRE. It
requires the nonce-bound reply and actual native exit0, rather than a vanished
process or persisted record. The SDK documents exit-status observation for a
child or a process the caller may signal; the older manpage mentions children
only. A separate sibling-caller control tests the exact host's nonchild behavior.
This is native userspace API integration, with no common codec, kernel, ABI or
shutdown-hook changes. New controls also inject an error from an actually closed
status descriptor, which must withhold successful retirement. Native run
`20261128T074615Z-8c4de1b8` passed 570 assertions across thirteen dummy-worker
cases, including both caller relationships and final-status-close EIO. Six
cases completed normally; six original storage/IPC faults retained custody and
used their labeled fixture recovery; the additional terminal metadata-close
failure withheld successful retirement after storage had already been released.
All actual service children were reaped. These controls do not establish a
mounted or encrypted product route. The regular-file real-library pilot and
core/provider/install qualification remain separate gates.

## Public regular-file service and core integration

The standalone driver accepts
`--guardian-v2 SOURCE POINT xfs|btrfs NEW_PRIVATE_SESSION`; only a freshly
formatted, caller-owned initialization may add `--initialize-new-root`.
`--guardian-rpc-v2 PRIVATE_SESSION query|close|retire` is the public login-user
caller. It pins the running driver's component hash, verifies the held status
inode, current boot and live peer/birth/nonces, and emits one strict 512-byte v2
reply. RETIRE additionally requires the checked native exit event described
above. A status file, stored PID, disappeared process or DRAINED message never
authorizes outer crypto detach. `--lurker-capabilities` advertises these precise
userspace protocols without initializing LKL.

The separately installed prerequisite directory is
`/usr/local/libexec/lurker-filesystems/native-guardian-v2`, containing
`lklfuse-macfuse`, `mkfs.xfs`, `mkntfs` and `ntfs2btrfs`. It may be an
administrator-controlled link to a versioned protected prefix. Every resolved
component and ancestor must be root-owned without group/other write access.
Drivers and formatters always execute as the login user. Never sudo an input
artifact; use the trusted native install tool to copy reviewed bytes first.
macFUSE and filesystem tools remain external prerequisites, outside the app/DMG.

Core records distinct `NativeGuardianXfs`/`NativeGuardianBtrfs` session kinds,
so a legacy helper rejects them before its old close path. The desktop requires
integer `macos_native_guardian_protocol=1` before sending Auto/VC requests or
credentials. New Create uses the native formatter on a private blank image,
copies only fresh metadata into the authenticated regular-file view, then
initializes the new root to the caller UID/GID and 0700 through the real worker.
Ordinary open preserves metadata. XFS uses the documented compatible mkfs7.3
feature selection; Btrfs uses the pinned native mkntfs/ntfs2btrfs fresh conversion
and preserves its read-only metadata image. No VM or network transport is selected.

The core journal binds encrypted source, decrypted regular-file geometry/inode,
status inode, component hash, guardian/worker PID and birth, boot, underlay and
actual native FSID. Normal close first unmounts through the native OS, then
requires a fresh authenticated clean reply with actual owned worker exit0 and
all drain/flush/custody checks. Only then may VeraCrypt close. A further live
RETIRE exchange proves service exit0 before the journal is removed. A failed or
uncertain phase preserves the provider/session; a recovery call must obtain live
authority again. The recorded versioned driver path remains authoritative for
closing existing sessions after a prerequisite upgrade.

Current route scope is writable regular-file VeraCrypt containers only. Apple,
mapped/character, physical-device and read-only requests do not silently fall
back. Minimum encrypted-file sizes are 513MiB XFS and 2049MiB Btrfs including
headers. Existing legacy sessions retain their old close implementation; new
sessions never launch the legacy VM/SSHFS route. Native mounted, actual encrypted
provider and development-product controls are recorded with exact identities in
the host report. Final package results must be read there separately; these
integration details do not relabel historical primitive controls as product proof.

### Deferred Btrfs minimum-size question — 2026-11-30

- The creation admission threshold increased from 384 to 2049 MiB. The old
  384 MiB value was a generic acceptance threshold, not a demonstrated working
  native Btrfs minimum.
- Lurker's Darwin converter patch (`e83ccaf`) imposed a 2 GiB input floor before
  native filesystem creation was qualified. Core integration (`179bd25`) then
  required 2049 MiB to include encryption-header allowance.
- Subsequent native qualification used a 2 GiB fixture. No upstream necessity
  or smaller-size failure establishing that floor was identified in the audit.
- Smaller-size recovery remains unproved; the qualified read/write route works.

Disposition: recorded only, at the user's request. Leave the current limit and
implementation unchanged; this note does not request further testing or make
lowering the limit an active task.
