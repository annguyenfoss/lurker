# Unfinished goal: fresh native filesystem and encryption qualification

Recorded from the user's request on 2026-11-27. **Status: UNFINISHED.**
This note preserves the requested goal for later execution. Recording it does
not start host updates, delegation, builds or tests, and does not assert that
any of the tasks below have been completed.

Existing execution material is in
`DIRECTIVES/PLAN/NATIVE_FRESH_20261127/BRIEF.md`, `HOSTS.md` and the associated
reports. Reconcile those checkpoints and any live jobs before resuming. For
this goal, assess and test all OS/filesystem pairs from scratch: prior work
and old results do not substitute for fresh qualification. Preserve historical
evidence and unrelated work rather than deleting them.

## Eligible filesystem solutions

- Free and open-source tools, drivers and software.
- Freeware, including closed-source freeware.
- Available open-source versions of products with paid store builds: ignore
  the paid App Store or other store build, and build the source for testing
  when its quality and necessity justify doing so.
- OS-provided facilities, whether open or closed source.
- Solutions must be well maintained, or demonstrably stable and mature when
  releases are infrequent. Filesystem management must use native host facilities.

Paid-only software and payment-requiring trials are ineligible, including a
trial that becomes paid after three days. MicroVMs, VMs, WSL, NFS and other
network-filesystem mounts are ineligible filesystem compatibility workarounds.
The KVM guests are test hosts; this does not authorize nesting a compatibility
VM inside a target OS to provide its filesystem support.

## Hosts, access and authorized preparation

- Windows is ignored for this round.
- macOS: the physical MacBook Pro Buran, `ssh adjutant@buran`, with passwordless
  sudo.
- Linux: all six available KVM distributions: Arch Linux, Debian, Ubuntu,
  Fedora, openSUSE and Gentoo. SSH as `adjutant` using the tracked host inventory.
- BSD: FreeBSD, NetBSD, OpenBSD and DragonFly BSD KVM guests; SSH as `adjutant`
  using the tracked inventory. Linux/BSD sudo credentials were supplied in the
  request; keep passwords out of tracked documentation and test logs.
- These eleven hosts are available for development, builds and testing.
  Update OS, kernel, drivers and software packages to the latest appropriate
  versions, recording actual versions and anything still pending. Install
  missing eligible tools/drivers/software.
- Beta builds may be tested when needed to assess filesystem features or
  usability. Host configuration, optimization, kernel hooks and extensions may
  be adjusted as needed within the project's established-code boundary.
- Customized kernel builds on the ten VMs come last, after all other work has
  been completed, assessed and reported. Follow the kernel integration boundary
  in `DIRECTIVES/LLM/DEVELOPMENT.md`; this is not authorization to invent kernel
  behavior. Preserve the existing operational rule never to reboot Buran.

## Encryption and filesystem coverage

Cover every OS/filesystem pair and every applicable requested encryption method:
LUKS1, LUKS2, Apple Encrypted Disk Image (`hdiutil`), APFS Encrypted (`diskutil`),
GELI, PEFS, softraid CRYPTO, softraid RAID1C, CGD, VeraCrypt, gocryptfs, CryFS and
Cryptomator. Cover the six Linux distributions, four BSDs and macOS separately.
Enumerate the filesystem matrix explicitly before dispatch; record why any
combination is unavailable or not applicable rather than silently dropping it.
For directory encryption, distinguish the backing filesystem from an inner
filesystem in a block container.

Test file containers first, then device/partition cases. The request contains
an unfinished line, “Then test”; no extra test stage is inferred from that line.
The explicit device cases below remain required.

## Lurker design and user workflow

- Lurker wraps OS-provided encryption facilities. Bundle independent eligible
  encryption engines such as VeraCrypt privately so users need not download
  each engine separately. OS/kernel-coupled encryption facilities remain host
  prerequisites wrapped by Lurker.
- Do not bundle filesystem tools or drivers. Install FUSE on the host where
  needed, including FUSE-T or macFUSE on macOS. Prefer FUSE-T on macOS and
  unprivileged operation where applicable; elevation is acceptable when needed.
- Lurker handles encryption and detects the filesystem capabilities the host
  actually provides. Wrap the same native formatting, mounting and dismounting
  mechanisms the OS would use for ordinary partitions. Custom integration logic
  may be added where necessary, while retaining that native-capability model.
- Ideally, an opened encrypted container or partition appears to the OS as a
  disk or virtual disk; filesystem operations then use the host's facilities.
- Required workflow: create/encrypt a file container or real partition; open/
  decrypt it; format using host tools; mount read/write; use it; dismount it;
  reopen it with intact data.
- Mounted filesystems should provide the host's ACL, permission and ownership
  capabilities, plus journaling or CoW when the filesystem/driver supports them.
- Missing create, format, mount or write capability is a limitation. Do not
  invent read-only, no-mount or no-format product features to disguise it.
  OS/driver limitations should be reported as such; Lurker need not implement
  missing filesystem capabilities itself.

## Fixtures and evidence

- Download example PDFs such as the Bitcoin, Ethereum and Transformer papers;
  retain their identities and hashes for write/read/persistence checks.
- Test both containers and real-device routes. Attach a small new qcow2 scratch
  disk to each VM through virsh/virt-manager and treat it as the device fixture.
  Verify disk identity before destructive operations; existing disks are not
  automatically disposable.
- Buran has an authorized Toshiba 128 GB USB drive. Verify its current identity;
  multiple test partitions are permitted. USB bandwidth is limited: sample a
  few representative physical-device cases instead of the entire matrix.
- Keep cases, downloaded payloads and detailed logs in a clear, human-reviewable
  directory tree excluded from Git. The existing round uses
  `target/goal-validation/native-fresh-20261127/`, with payloads, per-host
  inventory/update/build/case/device/validation/log directories and checkpoints.
  Use a distinct run subdirectory for new receipts; preserve existing evidence.
- Record failures and limitations as well as passes. Briefly check journaling,
  CoW, ACL, permissions and ownership where relevant: a quick yes/no observation
  is sufficient; use unknown/not applicable honestly rather than guessing.
  Do not expand this into deep filesystem feature certification.

## Delegation and resource discipline when execution resumes

Prepare a concise, sufficient plan/context/handoff for each host before spawning
agents. Assign at least one subagent per build host: eleven owners total.
Up to four agents per host are permitted only when concurrency helps and resource
conflict risk is low; coordinate shared host operations and file ownership.
Keep token use low: pass focused host-specific context, retain detailed evidence
in files, and exchange concise milestones rather than large repeated contexts,
logs or transcripts. Reconcile existing handoffs before creating new ones.

## Remaining task sequence

1. **Documentation:** Assess and reconcile these requirements into the relevant
   DIRECTIVES for design, use cases, development, builds, testing, rules and
   resources. Prepare the OS/host plans, contexts and detailed agent handoffs.
   This saved note alone does not complete that reconciliation.
2. **Preparation:** Delegate according to those handoffs; update all hosts and
   install missing eligible prerequisites. Record completed and pending updates.
3. **Testing and fixes:** Run all applicable OS/filesystem/encryption cases,
   containers before devices. Collect findings in one initial sweep, continuing
   independent cases after failures. Then update Lurker where needed, batch
   compatible fixes and rebuild/retest. Builds are costly: cover as many relevant
   cases/features per artifact as practical without postponing atomic commits.
4. **Final validation:** Validate every required case and result once more
   against the final identified candidate; reconcile missing/failed/blocked
   cases and evidence without treating them as passes.
5. **Report:** Update the final report with actual results, native limitations,
   prerequisites, changes, evidence locations and remaining work.

Commit each ready atomic documentation change, note, feature, fix or tracked
test case promptly, with its directly required checks and supporting changes.
Review the diff and stage only owned changes. Keep raw test evidence uncommitted.
Do not hold all commits until the end of the goal.
