- NetBSD
  - ext4
    - Completion: **4/5**
    - Completion judgement: Two small mounted deletion/absence scopes remain, plus a finite correction to stale evidence identities. Installed CGD and CryFS payload qualification already passed. An unexecuted storage supplement prevents documentation-only 5/5.
    - Filesystem support: **4/5**, immutable finalized score.
    - Remaining works:
      - `NETBSD-EXT4-DELETE`: Execute the retained ext4 portion of the namespace supplement: actual UID/EUID 1300 file unlink and directory removal on CGD ext4 and CryFS plaintext backed by ext4; synchronize, close normally, reopen, verify absence and protected hashes. Its all-maps-idle precondition currently fails because the separately owned CGD/ZFS review fixture remains mounted.
      - `NETBSD-EXT4-LEDGER`: Replace stale ext4 CGD source/package/receipt identities and the old CryFS engine identity in the applicability ledger with the actual installed8e receipts; add the eventual deletion receipts without relabelling historical results.
    - Complexity:
      - `NETBSD-EXT4-DELETE`: **Low technical complexity**. The bounded controller and identity checks already exist; a minimal replacement container is required because the successful ext4 image was removed. Coordinate the ZFS fixture's normal resolution with its owner before release. No ext4 implementation or kernel work is indicated by the inspected evidence.
      - `NETBSD-EXT4-LEDGER`: **Low**. Correct known fields and pointers against retained receipts, then reconcile the two supplemental outcomes.

Independent observation: `2026-11-27T19:00:44.781629+00:00` through the inventory
destination `root@netbsd-core-01`, using the required exclusive SSH lock. The
reporting round is 2026-11-28 local time. Private observation and receipt extracts:
`target/goal-validation/pair-progress-20261128/netbsd/ext4/{ssh-observation,ssh-receipts}.json`.

Evidence and completed scope:

- Code/history review used round source HEAD `c3c8e926be1e3916569a7b6a246077234225c8d1`
  and the preceding code/scope baseline `25d480a92052551cc7b61a7ca9bef9417a4af684`.
  `crates/lurker-core/src/bsd/netbsd/filesystems.rs`, `netbsd_access.rs`,
  `folder/netbsd.rs`, `native/netbsd/fuse-access.patch` and its prerequisite builder
  retain their installed8e inputs. The formatter disables unsupported modern ext4
  features; mount uses `fuse-ext2 -o rw+,default_permissions` and requires trusted
  native access contracts. Commit `8e09ac8` added those checks. Shared folder
  snapshot code subsequently changed in `c3dd43bf`; the retained NetBSD native
  rename probe recorded 10,000 renames, nine zero-link observations and no extra
  links, with explicit prior approval to continue installed8e qualification.
  Current dirty LKL syscall-bounds/build changes belong to preserved cut work;
  they supply neither an ext4 prerequisite nor an actionable remaining task.
- Raw local `hosts/netbsd/validation/final-installed8e-matrix.json` and the actual
  remote `installed-8e09ac8-matrix/result.json` match SHA-256
  `ff902b827aa3d0618dca21c26b912a77cf2082aef963f1d753a3b4815398546f`.
  Both ext4 rows passed: CGD container and fresh-GUID GPT partition
  `778d3178-fb2c-440c-bb4f-c9c8fe29e925`, with native ext4 superblocks and actual
  `fuse-ext2` process identity. Actual UID 1300 wrote, appended and verified all
  five final payload digests; UID 32767 was denied listing/read/mkdir/write.
  Normal close returned zero and left no ext4 mount. Overall matrix `partial`
  concerns other rows and does not describe the ext4 outcomes.
- Independently read remote ext4 CryFS inner receipts have raw hashes
  `750af2ea56e11c918b67e7327f1e6b5345d0b315667da1252e67137742264138`
  (container) and
  `1b1bb53b7f198c5233fa0eb32f983511193f607807966973ab2ead7448345d99`
  (GPT). Both identify installed source `8e09ac8779bfd022bff05a8753d351db5611a552`,
  actual writer UID 1300, matching append/final hashes, seven zero-exit CLI
  operations, unrelated-user denial and `mount_remaining=false`. Remote create,
  mount, inner and normal-close logs were read separately; exact paths and hashes
  are retained in the private observation.
- The installed CLI/helper/desktop/CryFS hashes freshly match their install
  manifest: respectively `29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7`,
  `6b95679559a70cc9accab82adaa3db5c98e441a66331ac438e1f6fefd1f3d8f2`,
  `6b9832cd907889d8c51e6c6cf313ed5c7eb6b87d19d3b6d517aa69a6edda12d4`
  and `e1b3f3c9663acdf3c933e0d40dbb352ccd279ac28b7b8cd135ee2413a8b5c7e8`.
  All three external native library hashes also match their installed-provider
  receipts. Package archive
  `hosts/netbsd/validation/package8e-receipts.tgz` contains successful workspace
  check and 131 passed/zero failed/five ignored test logs. The real GUI callback
  log records UID 1300, the installed helper and one passed callback. These are
  representative frontend proofs, not ext4-specific GUI namespace coverage.
- The actual remote `reboot-installed8e/result.json` retains the ext4 mounted
  reboot and matching pre/post five hashes as UID 1300. Its hash differs from
  the earlier local copy solely because three successful container rows later
  gained closed-image hashes/removal fields; ext4's recorded closed-image hash
  is `437e48d0be6684feb1dc168c71927dabdb3485c6e194b5e4598b53f8598b64e7`.

Why the supplement remains:

The executed `build/final-installed-matrix.py` and device variant create a
feature directory, hardlink and rename a file, then sync the directory. They do
not unlink that mounted file or remove its directory. Their later
`source.unlink()` removes a closed encrypted host image; it is not mounted ext4
deletion proof. The retained controller
`build/namespace-supplement/namespace-round.py`, SHA-256
`3aae85f7729af29944366f573433f84e396f5d9efabd9c4ce65012c2f5110c49`,
explicitly supplies only the missing operations. Its frozen plan retains six CGD
and five CryFS scopes; ext4 accounts for two. Fresh SSH confirmed the proposed
remote controller directory, controller, result and public namespace root are all
absent. This is an explicitly retained unstarted case, not an invented task from
an incomplete historical search.

The actual ledger `hosts/netbsd/cases/applicability-final.json` says installed8e
passed in its ext4 reason but still attaches `dac5010`, CLI `9020aa50...`, package
`7bcafe3a...` and older receipt paths to CGD. Its CryFS entry still identifies
engine `ebe56134...` rather than the final `e1b3f3c...`. These are concrete finite
reporting corrections, separate from the remaining live-storage proof.

Active/stopped state and limits:

Fresh host observation shows NetBSD 11.1 GENERIC amd64, boot
`Fri Nov 27 08:44:31 2026`, no matching build/controller/CryFS/fuse-ext2 process,
and no ext4 mount. The separate stopped ZFS fixture remains mounted at
`/tmp/lurker-zfs-cgd-sd-20261127` over CGD0/vnd0; its phase-A receipt still says
`stopped-for-import-alias-review-preserved`. It blocks the supplement's idle gate
but is not a running ext4 job. No host state was changed during this assessment.

The finalized support ceiling remains unchanged: restricted fuse-ext2 ext4
profile, separately installed corrected native libraries, explicit administrator
usermount/device grants for CryFS, unsupported ReFUSE SQLite WAL/shared mappings,
and unsupported named-user ACL setters in the tested profile. Ordinary persistence
and representative reboot are qualified at installed8e; current HEAD was
inspected, not rebuilt or requalified. This bounded review did not search every
historical cache or claim exhaustive filesystem-feature coverage. Cut experimental
LKL/kernel work stays excluded. No tests or builds were run.
