- macOS
  - UFS2
    - Completion: **FINISHED**
    - Completion judgement: The retained representative namespace and foreign-user assessment is complete for the selected native regular-file route. The UFS2 case passed deletion and normal close/reopen verification, and macFUSE blocked the foreign caller at mount admission. The Apple mapped-device synchronization restriction and unqualified metadata semantics are closed capability limits. No UFS2 implementation fault or retained engineering case was established by the later failures on other filesystems.
    - Filesystem support: **4/5**, unchanged from the finalized assessment.
    - Remaining works: None.
    - Complexity: None; no retained task.

Assessed source HEAD: `88af783848bb59c482a47b0c80fc17c87486e4d3`.
Fresh SSH observation: `2026-11-27T19:02:29.614959+00:00`, with a second
registry observation at `19:03:32.195934+00:00`.

Evidence roots below are repository-relative: `E` is
`target/goal-validation/native-fresh-20261127/hosts/macos/`; `P` is
`E/validation/proof6-closeout-1/collected/`. Private independent extraction and
full read-only SSH output are in
`target/goal-validation/pair-progress-20261128/macos/ufs2/`.

- `P/proof6-closeout-2/run-result.json`, case `inner-ufs2`, records successful
  create, two opens and two normal closes through the installed package CLI.
  Native session/source identities and UFS2 superblock magic were verified;
  both mounts were writable macFUSE mounts over VeraCrypt's regular-file view.
  Rename, unlink and rmdir completed; reopened deleted-name absence and both
  canary hashes passed. Individual CLI logs include
  `inner-ufs2-{0-create,2-unmount,4-unmount}.log`, also freshly read on Buran.
  The receipt SHA-256 is
  `8684674f48284709a14c63c2565df6592ac6f9ce26538feee82da9dac2ef75fe`,
  identical locally and remotely. Its aggregate failure occurred afterward,
  when the ext4 backing snapshot exceeded the harness result limit; that does
  not invalidate the completed UFS2 case.
- The same case used actual nobody RUID/EUID `4294967294`. Host public-read
  success, host 0600 denial and the readable outside-mount control establish a
  functioning foreign caller and searchable test ancestry. UFS2 denied public
  and private reads and the private-directory write at mounted-root admission.
  This establishes that boundary, not selective per-file DAC. The owner retained
  access and successfully removed the probes after reopening.
- `E/cases/lurker-fs-cli-l7c1izs8/result.json` records the packaged VeraCrypt/UFS2
  password/Auto workflow: nine successful CLI actions, write/append/verify/extra
  verify, all five final digests matching, and no remaining mount.
  `E/cases/renewed-directory-ufs2-ar42w_2h/receipt.json` contains the separate
  gocryptfs, CryFS and Cryptomator results on native UFS2 backing storage; each
  has four payload opens, matching final digests and successful normal closes.
  These are the frozen `025f558499695a9962ff9754ee9663c0ba7bc95e` results,
  not new tests of current HEAD. Both receipt hashes matched Buran's retained
  files during this assessment.
- The installed CLI hash remains
  `4054078be9a26388be0d5c7ccfadb9b4a3e610eefc691e40cfdbf95c4974dc54`;
  helper hash remains
  `8f3e15db8c8772e93fba8e2bc8dc9c05e2ac123ac8cce8238bae6cc253199204`.
  The root-owned host `fuse-ufs` hash remains
  `9f9eca261ea6de33bbbb25ca0e04b25b56462e5d9fbdee884cf47be04e410b94`,
  matching the package receipts and `E/build/fuse-ufs-host-provenance.json`.

Current `crates/lurker-core/src/macos.rs` and `macos/filesystems.rs` are
byte-identical to their frozen `025f558` versions and have no dirty changes.
The latter requires both UFS2 write/sync and directory protocol 1, initializes
the fresh filesystem through a private blank image, and mounts the authenticated
regular-file view with `rw,nodev,nosuid`. The Apple create guard admits only
ext4/NTFS/ZFS among these external routes. History independently inspected
includes `ebc718f` (writable creation), `5e2c01c` (complete enumeration),
`12a3f93` (AppleDouble publication repair) and `7984df0` (Apple device routes).
Later managed-folder work is FreeBSD-gated; native Darwin LKL work does not
replace this UFS2 route. The unrelated dirty encryption-directive edit concerns
FreeBSD GELI geometry.

The previous UFS2 publication failure is preserved at
`E/cases/final-directory-ufs2-ptv_g8kj/receipt.json`; it belongs to package
`3bfed46` and precedes the AppleDouble repair and the successful renewed package.
Supplementary malformed metadata experiments remain failed/limited evidence.
They do not supersede the later ordinary-workload results.

I also read the actual later failure receipts and their normal-close records:
attempt 3 is gocryptfs/ext4 ENOTEMPTY with AppleDouble companions; attempt 5 is
CryFS/exFAT EIO at initial directory preparation. Neither is a UFS2 execution or
an established cross-filesystem diagnosis. Attempt 6 completed Cryptomator/NTFS.
These results and the observed FSKit `noowners` behavior must keep their actual
scope. They neither grant UFS2 directory plaintext selective-permission proof nor
create an automatic task to raise its finalized support score.

The closed Apple restriction is supported by
`E/cases/native-apple-ufs2-fskit3/receipt.json` and `driver-0.log`: the native
mapped-device control returned EIO, with backing synchronization ENOTTY errors;
its native unmount and image detach completed. The regular-file route passed
separately. `native/macos/fuse-ufs.md` documents the experimental userspace
writer, refused cross-parent directory moves and unqualified xattr/ACL/crash
semantics. The feature receipt records ACL ENOTSUP and unknown replay behavior;
the old successful `cp -c` command is not proof of CoW. These are limitations,
not pending invented kernel work.

Buran is macOS 27.2.1 build 26B131 / Darwin 27.2.0 arm64. Boot time remains
`1795714904`, matching the retained round. Fresh process and mount inventories
showed no pair worker or mount; all three checked UFS2 source files had no
holders. The filesystem registry contains only its lock. The folder registry
has no active `session-*` directory; it retains the historical UFS2
`failed-session-53605-1795726481373353000` archive from an earlier CryFS
initialization attempt, alongside other preserved failures. It is not an active
job. No work is running or queued for this pair.

No tests, builds, backend probes, host changes, storage operations or cleanup
were performed. Buran was never rebooted; its extra close/reopen remains the
recorded substitute. No new UFS2 hardware, filesystem-specific desktop selector,
complete metadata certification or current-HEAD package qualification is claimed.
The bounded assessment closes this pair's retained work while preserving its
fixed 4/5 support and the scope of every historical result.
