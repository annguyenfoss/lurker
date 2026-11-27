- Debian
  - HAMMER2
    - Completion: 4/5
    - Completion judgement: The retained task is a small live qualification supplement: four namespace scopes on the already-qualified 7.3 kernel/module cohort. It has not executed. No HAMMER2 product repair or new kernel implementation is established by the inspected evidence, but this is technical testing, so Completion cannot be 5/5 or FINISHED.
    - Filesystem support: 5/5 (finalized, unchanged).
    - Remaining works:
      - HAMMER2-NAMESPACE: Coordinate a window on the retained official 7.3.4 kernel with its matching external module; finish one native inner-filesystem scope and gocryptfs, CryFS and Cryptomator plaintext scopes on HAMMER2 backings. Record all eleven namespace actions, actual caller identity, protected payload hashes/metadata, worker exit and normal product close. Preserve the default 6.12 cohort used by the other conditional drivers.
    - Complexity:
      - HAMMER2-NAMESPACE — Moderate: The driver, boot kernel, product route and bounded namespace harness already exist. The work needs coordinated kernel selection and valid retained or freshly initialized folder fixtures, then four scoped runtime checks; it does not require developing a driver or repeating the completed matrix. Earlier file-backed folder fixtures were removed by their original harness, so their receipts alone are not reusable mounted storage.

Observed independently at 2026-11-27 18:57–18:58 UTC by SSH to
`adjutant@debian-core-01`. Assessed code baseline is
`25d480a92052551cc7b61a7ca9bef9417a4af684`; the observed checkout HEAD was
`c3c8e926be1e3916569a7b6a246077234225c8d1` (assessment scaffold only).
No tests, builds, probes that start work, reboots or host changes were performed.

Evidence and completed scope:

- Current guest: Debian 13.8, kernel `6.12.118+deb13-cloud-amd64`, boot
  `2d04b4f6-9e21-46e2-935d-70fb97b5457b`. Installed official alternate kernel is
  `7.3.4+deb13-cloud-amd64`, package `7.3.4-1~bpo13+1`; the only retained HAMMER2
  module is `/lib/modules/7.3.4+deb13-cloud-amd64/extra/hammer2.ko`, SHA-256
  `73ecf4e8f34870e3a6254256a0d6fd79a6c1b88ba64b8487df5190b4d18621ba`.
  Fresh static module metadata has matching 7.3.4 vermagic. GRUB `next_entry` is empty.
- Established external prerequisite: linux_hammer2 revision
  `09c130bf8bac021b0bb6a8ed9c9685a5bd9bbbd0` from
  https://github.com/jdmanring/linux_hammer2 . The retained source archive hashes to
  `a6364d373bf297d58d0dfc51fd1b85f676d7f68e60618f7c35ae286118e2cba4`.
  `DIRECTIVES/PLAN/NATIVE_FRESH_20261127/debian-build-drivers.py` and retained
  `build/drivers.json` record building this upstream source with
  `make -j1 KDIR=/lib/modules/7.3.4+deb13-cloud-amd64/build`, then installing
  the exact module above. This existing route records no locally invented kernel
  patch. Its build/install was inspected, not rerun.
- Under evidence root
  `target/goal-validation/native-fresh-20261127/hosts/debian/`, independently
  read `cases/containers-hammer2-{luks,luks1,veracrypt}-final-576505d.json`,
  the three `device/device-hammer2-*.json` and `device/folders-hammer2/result.json`.
  They record successful native read/write mounts, payload write/append/reopen
  verification and normal closes. Container and device final five-file hashes
  equal appended hashes; no owned mount/loop remains in those receipts.
  These are source `576505d554d798422840a06322dfa93b899365bc`, CLI SHA-256
  `6211f7e19af9920b2dd4c94c86c92cc3da230247db26bf97d835ad693f0d0a47`;
  they are not executions of current HEAD or the currently installed package.
- Independently read the three file-backed directory result members in
  `build/final-evidence-67894f6-metadata.tar.gz` under
  `storage/final-matrix/folders-7.3-576505d/backing-hammer2-2lri1scp/`.
  Each gocryptfs/CryFS/Cryptomator receipt is passed with that same 576 CLI.
  Sampled raw archive members include LUKS create/final-unmount and CryFS
  normal-unmount logs. The initial 6.12 LUKS create raw log instead refuses
  missing matching native HAMMER2 support before storage mutation; it is not
  a failed test on the later qualified 7.3 cohort.
- `validation/cold-hammer2-576505d-retry.json` records three passed Auto reopens
  after actual module unloading, verified five-file payloads and normal closes.
  Fresh remote reads of the LUKS open/close logs match archive SHA-256
  `59f024210215bf0e2205a58f57b453d73c72a38b103ca5aef3f0b2bba540d0c7`
  and `fdae57410e488f3951fbf3d882f18facfc94a48f41b4301bc5c9e4fedc15ea35`.
  Current source retains commit `62b91e6`'s explicit native `mount -i -t hammer2`
  selection and HAMMER2 magic detection in `linux_workflow.rs`. Its later
  difference from installed e927 is the separately scoped NTFS initialization
  change. Current unrelated BSD dirty work does not supply a HAMMER2 completion.
- The executed `run-namespace-4.py` excludes HAMMER2 from its plan and holds four
  scopes because 6.12 has no matching module. The metadata archive contains no
  HAMMER2 namespace members. Fresh remote reads of all five
  `/var/tmp/lurker-native-fresh-20261127-debian-storage/mounted-namespace-*/result.json`
  find no HAMMER2 case; the four ordinary controllers explicitly retain its hold.
  `build/mounted-namespace-0071bd8/completion-index.json` independently agrees:
  HAMMER2 required 4, passed 0, failed 0, held 4. Its committed probe is
  `scripts/test-mounted-namespace.py`, revision `0071bd8`, SHA-256
  `9d4d6cc09d8b87e5503c7a6129554470017821f0f76b6fd8a5fd289ebaef11a6`.
  Source inspection confirms mount/held-FD identity, UID, writable mount flags,
  protected-tree metadata and worker-zero-exit gates. Existing payload receipts
  do not substitute for these unexecuted namespace operations.

Actual state: No active HAMMER2 job, filesystem mount, loaded module, Lurker
mapper or fixture loop was observed. The old namespace controller statuses
include stopped/terminal and one stale child label `running`; fresh process and
mount observations do not support treating that label as active work. The
retained HAMMER2 container images remain mode 0600. Installed package remains
`0.1.0+fresh20261127.e927e40`; freshly read CLI/helper/desktop hashes match its
namespace input manifest. No source-HEAD or alternate-kernel qualification was
performed during this assessment.

Limits: This was bounded receipt, archive, code/history and host-state review,
not an exhaustive replay of every historical gate. Original frontend/reboot and
permission qualifications retain their recorded scope; this assessment does not
invent new passes or reopen them. In particular, owner metadata is not an
independently executed unrelated-user denial test. No HAMMER2 namespace failure
was observed because those scopes remain unexecuted. The initial read-only host
inventory tried a nonexistent `/usr/bin/lurker-helper`; the subsequent scoped
read used the manifest's `/usr/lib/lurker/bin/lurker-helper` successfully.

Private fresh observations and extracted raw-log samples are in
`target/goal-validation/pair-progress-20261128/debian/hammer2/`, including
`ssh-host-state.txt`, `ssh-receipts.txt`, `local-evidence.json` and `assessment.json`.
