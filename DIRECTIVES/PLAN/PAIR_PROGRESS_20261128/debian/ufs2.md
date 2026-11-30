- Debian
  - UFS2
    - Completion: **3/5**
    - Completion judgement: Substantial diagnosis and affected-route qualification remain. Debian has a retained ordinary deletion-action failure and lost FUSE daemon; neither a confirmed cause nor a corrective candidate is established. Earlier successful payload lifecycles and resource cleanup do not resolve this failure.
    - Filesystem support: **3/5**, the immutable finalized score.
    - Remaining works:
      - **UFS2-UNLINK-DIAGNOSIS:** Establish the failing operation and actual daemon exit/cause using a separately authorized bounded investigation; resolve it through an eligible userspace correction or a precise demonstrated limitation. Preserve the original failed fixture.
      - **UFS2-REQUALIFICATION:** Following that resolution, complete the failed native namespace scope and three quarantined directory-engine scopes on Debian, verifying protected data and normal close/reopen. Recheck the affected product routes against identified prerequisite/candidate bytes; do not infer clearance from other distributions.
    - Complexity:
      - **UFS2-UNLINK-DIAGNOSIS — High:** The original daemon exit/backtrace is absent, and the recorded action groups unlink, directory fsync and an absence check. Source inspection supplies plausible allocator and metadata-failure paths, not a proven crash site or remedy.
      - **UFS2-REQUALIFICATION — Medium:** Existing exact-mount/UID namespace and payload harnesses can be reused, but four held scopes depend on a resolved provider failure and successful persistence/close checks.

Assessment observed **2026-11-27 18:57–19:01 UTC** (2026-11-28 locally).
Inspected source baseline: `c3c8e926be1e3916569a7b6a246077234225c8d1`;
the product baseline before this documentation round was
`25d480a92052551cc7b61a7ca9bef9417a4af684`.

## Independent evidence

Private observation root:
`target/goal-validation/pair-progress-20261128/debian/ufs2/`.
`ssh-observation.stdout`, `ssh-receipts.json`, `ssh-source.json`,
`ssh-final-processes.json` and `local-evidence-review.json` preserve fresh read-only observations and selected
raw/source identities. Each SSH command used the exclusive Debian assessment lock.

- SSH to `adjutant@debian-core-01` observed Debian 13.8, kernel
  `6.12.118+deb13-cloud-amd64`, boot
  `2d04b4f6-9e21-46e2-935d-70fb97b5457b`, installed package
  `0.1.0+fresh20261127.e927e40`. The installed CLI SHA-256 is
  `26c653bb9381bc25e079bc0c6b87dc24caf8bba6cbc90b71f5dd9025b3d96dfa`;
  host `/usr/local/bin/fuse-ufs` remains
  `afcb489fdd1e441d418883c71d5abfe45d89d1f9548a1b2fe94479375641c30d`,
  exactly the failed cohort's provider. Helper/desktop hashes also match the
  retained namespace packet.
- The actual remote failure packet is under
  `/var/tmp/lurker-native-fresh-20261127-debian-storage/mounted-namespace-0071bd8-3/inner-ufs2-luks/`.
  Its `namespace.json` SHA-256
  `a7d8b0294f5bc7afe99528e9b46591c9b8167bda0249d191e1c78cc6264fe061`
  matches the local raw copy under
  `target/goal-validation/native-fresh-20261127/hosts/debian/build/mounted-namespace-0071bd8/mounted-namespace-0071bd8-3/inner-ufs2-luks/`.
  UID/EUID 1300 passed seven actions, including file/directory rename and
  cross-parent file move. The eighth, `unlink-child.bin`, records
  `OSError(5, 'Input/output error')` on verified writable `fuse.ufs`, mount 218,
  source `/dev/mapper/lurker_vault.img_2dfe59f7d5e8`. The namespace worker's exit
  1/native wait 256 is captured; it is **not the filesystem daemon's exit**.
- I read the executed `test-mounted-namespace.py` and raw `namespace.log`,
  `00-mount.log`, `01-unmount.log`, `normal-close-readonly-review.json`,
  `normal-cleanup.json` and `source-normal-close.json`. The deletion action calls
  `os.unlink`, `os.fsync(child)` and an absence check without separate substep
  receipts. Its EIO therefore cannot independently identify the failing syscall.
  Cleanup records the driver absent and disconnected mount retained, then exact
  normal native unmount succeeds; source-addressed normal product close releases
  the remaining mapper/loop. Mountpoint-addressed close refusals are preserved.
  No successful postfailure protected-payload verification is established.
- Remote `driver-build/ufs2-pagination-provenance.json` and the retained built
  source identify upstream `ee5c4a447da98220a11edb69a225d51379afc4fb` plus the
  no-replace, backing-barrier and pagination patches. I inspected those patches
  and the actual `dir.rs` → `inode_free` → `blk_free` path. Remote `balloc.rs`
  hash is `917fc29e0abb2c761e90877978c06e65b1f6c46671bee13f95a4f3a084e89c53`;
  `ialloc.rs` is
  `ff4d0790469fd1a5ebc18fe78019f08c4a6fa3678f4d1758297ddbd91a7d0161`.
  The block-release assertion mixes a fragment-number operand with byte-size
  arithmetic; rename bumps the link count before unlinking its old name.
  These facts support the existing hypothesis, but no captured failing assertion
  selects it over other metadata/bitmap failures. Neither allocator file is
  modified by the three Linux patches. This is an existing userspace driver,
  not a proposed embedded-kernel port or kernel repair.
- Current `linux_workflow.rs` still formats UFS2 at 32768/4096 geometry with
  `makefs-freebsd`, initializes its new root through trusted host `fuse-ufs`,
  and uses that driver for ordinary UFS2 mounts. The diff from deployed
  `e927e40bb235815343302677531d48f1afa4f939` changes NTFS root initialization,
  not the UFS2 route. Relevant history includes pagination commit `9e27dcc`,
  Debian failure documentation `9ef1a66` and source-only diagnosis `c566e3b`;
  no unlink correction was found. The inspected dirty WIP concerns other routes
  and supplies no Debian UFS2 correction.

## Completed scope and current state

Independently read earlier `67894f6` raw result records: three encrypted-file
inner routes, three disposable-device inner routes, and three directory engines
on each native file/device backing, **12 successful UFS2 payload lifecycles**.
Each has five final hashes equal to its appended hashes. Their narrower workload
does not include this later deletion failure. The prior pagination controls
separately show 25/512 old enumeration versus 512 then 513 corrected entries.
Earlier package/frontend receipts remain historical coverage; the reviewed final
helper/reboot cases use Btrfs and do not establish UFS2-specific clearance.

Fresh observation found **no active pair job**, named filesystem/backend process,
`fuse.ufs` mount, failed mapper or round-owned loop backing. Old namespace
controllers are terminal/stopped; further UFS2 qualification is quarantined, not
running. The failed 512 MiB ciphertext clone remains caller-owned mode 0400 at
the remote failure directory's `failed-ciphertext-snapshot.img`. Its historical
preservation hash is
`3fdd8bb48892d51cba4b39c1aac8653bebc5062fca1d3196e3fc9ce1f1cad474`;
this assessment refreshed its metadata, not its contents.

## Limits

No tests, builds, capability-launch probes, mounts, host changes or cleanup were
performed. No credentials or raw image contents were opened. The daemon's exit,
panic/backtrace and postfailure plaintext integrity remain unproven. This was a
bounded review of named evidence and source, not a new upstream search. Arch and
Gentoo's different passing layouts cannot clear Debian; openSUSE has no new
independent reproduction established here. The fixed support score remains 3/5;
the unresolved failure and held engineering checks determine Completion 3/5.
