- NetBSD
  - UFS1
    - Completion: **4/5**
    - Completion judgement: The installed CGD container/GPT and CryFS backing workflows work. A finite mounted deletion/absence supplement remains, followed by correction of stale evidence references. Because live engineering verification remains, this is not 5/5 or FINISHED.
    - Filesystem support: **4/5**, immutable finalized ceiling.
    - Remaining works:
      - **UFS1-NAMESPACE:** Run the UFS1 CGD and CryFS scopes of the frozen eleven-scope supplement: actual UID/EUID 1300 own-file unlink, own-directory rmdir, synchronization, normal close/reopen, persistent absence and unchanged protected hashes. The controller first requires all CGD/vnd mappings idle; the separately retained ZFS fixture currently prevents that precondition.
      - **UFS1-LEDGER:** Correct the UFS1 CGD source/binary/package/receipt references and CryFS engine reference in the applicability ledger to the actual installed8e evidence; consolidate the namespace outcome.
    - Complexity:
      - **UFS1-NAMESPACE — Low:** Two already working paths, a frozen controller and a small replacement UFS1 container. No deletion failure or product fix has been demonstrated. Scoped CryFS host prerequisites and the host's retained ZFS state require careful sequencing, not new UFS1 design.
      - **UFS1-LEDGER — Low:** Deterministic reference corrections and result consolidation; no product behavior change.

## Independent evidence

Observed directly over SSH as both `adjutant@netbsd-core-01` and the existing
root authorization on **2026-11-27 19:05 UTC**. The guest reports NetBSD 11.1
GENERIC amd64, kernel dated 2026-11-02, boot time 2026-11-27 08:44:31. The round
name is 20261128; the timestamp above is the actual guest observation.
Private raw observations and JSON are in
`target/goal-validation/pair-progress-20261128/netbsd/ufs1/`.

The independently read local
`target/goal-validation/native-fresh-20261127/hosts/netbsd/validation/final-installed8e-matrix.json`
contains passed UFS1 container and fresh-GUID GPT rows. Both identify native
`ffs (log, local)` and `dumpfs` **FFSv1**, not an inferred filesystem alias.
The GPT case records UUID `885b43fe-fa11-447e-bceb-57aa81a108de` and its mandatory
CGD recovery parameters. UID 1300 wrote the three downloaded PDFs and text;
normal closes/reopens, append/new-file and final hashes passed. UID 32767 was
denied list/read/mkdir/write. Native rename, hardlink and directory-fsync controls
passed. Extended ACL setting returned unsupported in the device case; basic
`getfacl` output is not an extended-ACL pass.

Fresh SSH independently re-read the actual UFS1 outer CLI transcripts and both
`/home/adjutant/.cache/lurker/native-fresh-20261127-netbsd/installed-8e09ac8-matrix/{container-ufs1,device-ufs1}/inner-evidence/result.json`
receipts. Each inner CryFS receipt reports `passed`, all seven create/mount/close
commands exit zero, and no remaining mount. Their write/append/final-verify hashes
match the common payload, including updated text and `second.txt`. Both identify
source `8e09ac8779bfd022bff05a8753d351db5611a552`, UID 1300 and CryFS engine
`e1b3f3c9663acdf3c933e0d40dbb352ccd279ac28b7b8cd135ee2413a8b5c7e8`.
The private files `ssh-ufs1-receipts.json` and `ssh-ufs1-inner-payloads.json` retain
these direct observations and exact remote paths.

The actual installed CLI/helper/desktop hashes freshly match:

- CLI: `29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7`
- Helper: `6b95679559a70cc9accab82adaa3db5c98e441a66331ac438e1f6fefd1f3d8f2`
- Desktop: `6b9832cd907889d8c51e6c6cf313ed5c7eb6b87d19d3b6d517aa69a6edda12d4`

The executed harnesses were inspected directly:
`build/final-installed-matrix.py` and `build/final-installed-device-matrix.py`
under the same host evidence root, pinned by `build/final-{container,device}-harness-inputs.json`.
Their native feature routine performs rename and hardlink but leaves those
entries in place. Its later `source.unlink()` removes the closed encrypted image
on the host filesystem, not a file inside the encrypted mounted UFS1 namespace.
Neither establishes the retained unlink/rmdir/absence proof. The frozen
`build/namespace-supplement/{frozen-plan.json,namespace-round.py}` explicitly
contains these two UFS1 scopes, and its first gate requires idle CGD/vnd units.
Fresh SSH found its proposed remote execution directory absent; no executed
ordinary deletion supplement was located in the bounded local/remote search.
This is a missing retained verification result, not an observed deletion failure.

The UFS1 CGD entry in `cases/applicability-final.json` says installed8e passed,
but its structured source/hash/package/receipt fields still name `dac5010`.
The CryFS UFS1 entry retains earlier engine hash `ebe56134...` while the actual
installed8e payload receipts identify `e1b3f3c...`. These are concrete ledger
corrections, not reasons to rerun completed lifecycles.

## Completed scope and source comparison

Native CGD creation uses fixed AES-XTS/Argon2id recovery parameters and
`newfs -I -O 1`; mounts use `mount_ffs` with `rw,log`. Current
`crates/lurker-core/src/bsd/netbsd.rs`, `netbsd/filesystems.rs` and
`netbsd/physical.rs` have no diff from installed source 8e09ac8. History records
the native filesystem route (`31c2853`) and GPT lifecycle (`a38fc83`). The
assessment began at source HEAD `c3c8e926be1e3916569a7b6a246077234225c8d1`;
concurrent documentation commits do not change the deployed identity.

Later shared folder/desktop/package changes are not represented as installed
8e qualification. The `c3dd43b` snapshot change and retained raw
`validation/netbsd-rename-metadata-probe.json` show the separate NetBSD negative
applicability control: UID 1300, 2,069,369 one-link observations, nine unlinked
held-inode observations, zero extra-link observations and writer exit zero.
That native control is not a product namespace-deletion pass. Dirty experimental
NetBSD LKL sources remain cut under the kernel-scope reconciliation; native
UFS1 needs none of that work.

Existing host-level installed helper/desktop and representative mounted-reboot
qualification remain closed in their recorded scope. This assessment adds no
new UFS1-specific frontend or reboot requirement. CryFS remains conditional on
administrator-provided ReFUSE/puffs prerequisites and scoped usermount/device
access; its settled shared-writable-mapping/SQLite WAL limitation remains visible
without changing the finalized 4/5 support ceiling.

## Active or stopped state and limits

No UFS1 test, build, backend or controller was running in the fresh process
observation. The unrelated retained ZFS pool
`lurker_1524-1795774893237520885-5` remains mounted ONLINE with zero reported
read/write/checksum errors on cgd0/vnd0. Its actual phase-A receipt is
`stopped-for-import-alias-review-preserved`; its controller PID 1533 is absent.
The corrected worker/controller and ordinary namespace directory are absent
remotely, and `/etc/rc.shutdown.final` is absent. Thus the namespace plan is
source-only and cannot presently pass its all-idle gate. Resolving that fixture
belongs to the ZFS assessment; no ZFS work is duplicated here.

The read-only inventory showed usermount policy zero, root free space 1,965,248
KiB and work-FFS free space 3,714,362 KiB. No mounts, policies, fixtures, services
or jobs were changed. No tests, builds, capability probes or reboots ran.
Successful UFS1 container ciphertext was deliberately removed after hashing in
the original run; its retained receipts were inspected without recreating it or
reading raw devices. The earlier `cca3c17` failed UFS1 CryFS receipt remains
historical; the directly inspected later 8e09ac8 container and GPT receipts
supply the successful continuation. Search limits and source/deployment
identities are retained in the private `assessment.json`.
