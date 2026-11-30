- openSUSE
  - APFS
    - Completion: **4/5**
    - Completion judgement: The original native product lifecycles are complete. A bounded APFS namespace and permission supplement still needs execution; these are minor engineering checks, so this is not documentation-only 5/5. No APFS product defect or further implementation requirement was established.
    - Filesystem support: **4/5**, copied unchanged from `LAST_STATUS_BEFORE_GOL_CRASH.md`.
    - Remaining works:
      - **APFS-NAMESPACE:** Complete the retained four scopes: a native mounted APFS sample, then gocryptfs, CryFS and Cryptomator plaintext on APFS backing. Use the existing mounted-namespace harness for file/directory rename, cross-parent move, unlink and rmdir, with caller identity, protected-data checks and normal product closes.
      - **APFS-PERMISSIONS:** Reconcile the existing caller/ownership evidence with an actual APFS caller/foreign-user sample. Demonstrate owner I/O and unrelated-user denial with independently traversable ancestors; record the directory engines' actual mount isolation and retain the existing ACL limitation. The representative Btrfs/ext4/exFAT permission batch does not supply this APFS observation.
    - Complexity:
      - **APFS-NAMESPACE — Low:** Reuse the already implemented identity-bound eleven-action harness and established APFS prerequisite. This is a small native qualification supplement; no formatter, crypto or kernel design is presently required.
      - **APFS-PERMISSIONS — Low:** Reuse the existing separate-UID/traversal-control method and reconcile exact route identities. Root ownership metadata alone cannot replace actual access attempts. No new permission defect is assumed.

Evidence was independently inspected on 2026-11-27 at 18:59 UTC
(2026-11-28 locally). Source inspected: `c3c8e926be1e3916569a7b6a246077234225c8d1`,
whose documentation round follows the supplied source baseline
`25d480a92052551cc7b61a7ca9bef9417a4af684`. This assessment ran no builds,
tests, capability probes, storage operations or host changes.

The actual APFS subset of `target/goal-validation/native-fresh-20261127/hosts/opensuse/cases/final-576-matrix.json`
and `device/final-device-576.json` contains twelve passing lifecycles under
`576505d554d798422840a06322dfa93b899365bc`: three disk methods and three directory
engines for containers/backing files, then the corresponding six device/backing
partition routes. All 84 recorded product operations exited zero without timeout;
all payload opens were genuinely read/write, appended/final five-file hashes
match, and every row records no remaining mount. The native APFS roots record
UID/GID 1300 and mode 0700. Cryptomator's plaintext root is 0755 with the recorded
owner-only FUSE mount; that metadata is not an independently executed foreign-user
APFS denial test.

Using this pair's own locked SSH commands, I read and hashed 24 actual native
create/final-close logs, two for every APFS lifecycle. Raw status lines show real
LUKS/LUKS1/VeraCrypt creation and mapper teardown, and all three directory engines'
creation/normal closes. Container fixture examples are
`/var/tmp/lurker-native-fresh-20261127-opensuse/final-containers-576/lurker-fs-cli-jpyd8fbn/`
and `backing-apfs-uejbbbhx/{gocryptfs,cryfs,cryptomator}/`; device examples are
`/var/tmp/lurker-native-fresh-20261127-opensuse/device-576/apfs-luks/`
and `directory-apfs/{gocryptfs,cryfs,cryptomator}/`. Directory logs were preserved
outside the now-closed mounted backing, rather than at their original plaintext
paths. Initial login-user permission/path failures were resolved with authorized
read-only root SSH and those retained paths; all 24 final observations succeeded.
Private observations and hashes are in
`target/goal-validation/pair-progress-20261128/opensuse/apfs/remote-root-evidence.json`.

The installed native APFS module matches the retained external-driver build:
source `6cf6de8ad6fa4cb634a700b5d0436d73ee01942c`, module SHA-256
`c6e8ddaf71a113e3d4517006ca6c489bcefa86133e60df60315ca4c45910f58f`,
matching `7.3.6-lp160.4.gf857b30-default` vermagic. Its ordinary upstream source is
https://github.com/linux-apfs/linux-apfs-rw . The experimental writable driver and
its `readwrite` option remain explicit prerequisites; no novel kernel repair or
new build is retained here. The older feature-control receipt on kernel 6.12
records successful chmod/chown and reflink, and `setfacl` returning Operation not
supported. Those are bounded historical native controls, not new 7.3 product
feature certification.

Current `linux_workflow.rs` SHA-256 is
`7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35`.
I inspected the original APFS integration (`1cbeff1`), the current explicit
native `mount -i -t apfs`/`readwrite` path and fresh-root initializer, and the
`e927e40` to baseline diff. The subsequent `4cdd3e6` additions concern NTFS;
they do not add an APFS namespace/permission pass. Ordinary unlock does not
initialize existing ownership. There is no dirty change to the inspected Linux
workflow, system adapter or shared namespace harness; unrelated WIP was preserved.
The harness is present at `scripts/test-mounted-namespace.py`, SHA-256
`9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6`.

I also inspected the latest actual namespace receipts through SSH:
`/var/lib/lurker-native-fresh-20261127-data/ntfs-root-candidate-1-20261127/namespace-ntfs-v1/`.
Their four eleven-action scopes are native NTFS and the three directory engines
on NTFS, with successful statuses. Their plan binds the NTFS backing image.
The separate positive permission receipts bind Btrfs, ext4 and exFAT; the folder
samples use ext4 backing. None executes the retained APFS supplement. A bounded
search of the known openSUSE evidence tree found no APFS namespace/foreign-user
receipt. This corroborates the explicitly retained work; it does not invalidate
the original APFS lifecycle results or reopen already finished pairs.

Fresh host state is Leap 16.1, kernel `7.3.6-lp160.4.gf857b30-default`, boot
`4f2b5d8f-8d91-4705-8dfb-b7776e3ba4ab`. Scoped process-name/mount observations
found no active Lurker/build/backend/namespace worker or APFS/encrypted fixture
mount. Root SSH found no `lurker*` mapper or `/run/lurker` JSON record. APFS was
not loaded. The utility disk/binds remain; the old scratch disk is absent.
Installed RPM remains `lurker-0.1.0.20261127.3.e927e40-1.x86_64`, with CLI
`37d8ce2814df48218719001f869fcde6b5eaebbac5aa4b80b555856f834df8ab` and
helper `2e4407f4fcc7fd3e156dc53b63187a0206d0793c65f4a5dd0435a56566a4eb68`.
The isolated NTFS candidate CLI is `6ee98ef6…9642`; its activity is terminal.
There is no active APFS work. The two supplements are retained/unstarted work,
not a currently running job.

Historical package/frontend and representative reboot records retain their
576/678/e927 identities and agreed scope. The inspected reboot/helper examples
use other filesystems; they are not relabeled as APFS-specific executions.
No current-HEAD full matrix or exhaustive filesystem audit is claimed, and no
additional reboot, broad matrix or support-score improvement is invented.
