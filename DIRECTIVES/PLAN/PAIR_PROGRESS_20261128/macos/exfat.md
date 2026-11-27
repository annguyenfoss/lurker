- macOS
  - exFAT
    - Completion: **4/5**
    - Completion judgement: One bounded CryFS namespace failure still needs technical attribution and disposition. The existing Create + Read/Write and payload persistence receipts remain valid; this is not a new filesystem integration or a documentation-only closeout.
    - Filesystem support: **4/5**, fixed and unchanged.
    - Remaining works:
      - **CRYFS-EXFAT-EIO:** Attribute the first plaintext directory-preparation EIO using an equivalent unmodified-upstream CryFS control on the recorded native backing/transport. Determine whether ordinary Lurker/backend integration needs correction or whether a precisely bounded limitation applies, then finish the affected namespace/normal-close/reopen check within that disposition. Do not rerun the completed matrix or remove arbitrary AppleDouble metadata.
    - Complexity:
      - **CRYFS-EXFAT-EIO — Moderate:** The failing workload is small and its fixtures survive, but the CryFS plaintext FUSE-T/FSKit transport and the separate macFUSE exFAT ciphertext backing are different layers. The current receipt does not identify the exact failing syscall or establish upstream cause; a cleanup pass cannot supply that missing diagnosis.

Evidence reviewed independently on 2026-11-28 local time; SSH observations were
2026-11-27 19:01:54–19:03:20 UTC. Source review began at
`7b3faa96c295e8c474d3f8ac44c37172ce818886`; the assigned starting revision was
`25d480a92052551cc7b61a7ca9bef9417a4af684`. Product receipts retain their original
candidate `025f558499695a9962ff9754ee9663c0ba7bc95e`, rather than claiming a new
current-HEAD run.

The retained product scope is Apple and VeraCrypt exFAT inner filesystems,
gocryptfs/Cryptomator on Apple's exFAT FSKit backing, and CryFS on the separately
installed native Free exFAT/macFUSE backing. Native APFS encryption is APFS-only;
the BSD-native encryption methods do not apply. The exFAT route does not depend
on the experimental LKL work or its cut kernel changes.

The local evidence root below is
`target/goal-validation/native-fresh-20261127/hosts/macos/`; its remote counterpart
is `/private/tmp/lurker-native-fresh-20261127-macos/`.

- Inspected the actual `cases/lurker-fs-cli-wa2nd1zz/result.json` (Apple),
  `cases/lurker-fs-cli-pkrcrau2/result.json` (VeraCrypt),
  `cases/renewed-directory-exfat-cof3jtqw/receipt.json` (gocryptfs/Cryptomator), and
  `cases/renewed-directory-exfat-knjkmbc_/receipt.json` (CryFS). All five cells
  contain nine successful CLI actions, four payload opens, matching final
  append/verify/extra-verify digests, and no remaining mount. Fresh SSH reads
  confirmed all four receipt hashes match the local copies.
- Read `validation/renewed-package-evidence/result.json` (280 checks), the
  VeraCrypt desktop callback receipt, and
  `device/renewed-desktop-vc-partition-jajwceo_/receipt.json` (exFAT virtual data
  partition through the desktop/helper). These remain scoped package/frontend
  evidence, not proof that the later CryFS namespace attempt passed.
- `validation/proof6-closeout-1/collected/proof6-closeout-2/run-result.json`
  contains a completed `inner-exfat` case: five successful CLI actions, actual
  rename/unlink/rmdir, two opens, normal closes, reopened deleted-name absence
  and canary hashes. The later aggregate snapshot result-size failure does not
  invalidate that completed case. Its remote SHA-256 is
  `8684674f48284709a14c63c2565df6592ac6f9ce26538feee82da9dac2ef75fe`.
- Attempt 5's `run-result.json`, `run-controller.log`, executed `controller.py`
  and `cryfs-eio-normal-close.json` show successful CryFS create/mount and
  successful backing namespace/root-access observations, followed by EIO at
  the **first plaintext directory-preparation boundary**. The worker retains
  only the error representation; `mkdir` and `chmod` share one source line.
  The later existing 0755 directory does not prove which call returned EIO.
  No subsequent plaintext payload files, namespace completion or reopen pass
  are recorded. Remote result SHA-256 is
  `4399ef9cab1c317009b43536ec0b901fbaaa95dd2d39bbdc736b8481ca0de9dc`.
  Normal CLI close and backing unmount succeeded, the driver terminated, and
  614 old ciphertext files plus the original backing image were unchanged.
- Attempt 3's ENOTEMPTY is gocryptfs on **ext4**; attempt 6's completed
  Cryptomator namespace case is on **NTFS**. They neither fail nor finish the
  exFAT CryFS sample. Their remote result hashes also match the local archives.
- Inspected current `macos.rs`, `folder.rs`, `build-folder-backends.py`, both
  macOS CryFS/exFAT publication patches, and history including `175ea1c`,
  `383c47b`, `12a3f93`, `025f558`, and later shared-folder commits. The macOS
  adapter and macOS publication patches are unchanged from the candidate;
  later shared changes do not supply a demonstrated correction for this EIO.
  Backend stderr is discarded by the folder launcher, so the retained driver
  trace alone cannot establish the engine's cause.

The finalized support limitation remains visible: native exFAT does not provide
Unix per-file ownership/mode semantics, and the selected inner mount was
observed `noowners`. Actual foreign-user access under searchable ancestry is a
capability observation, not a new instruction to obtain 5/5. Private macFUSE
backing masks denied the foreign user at the mounted root; this does not prove
selective per-file enforcement. Apple's FSKit exFAT publication restriction for
CryFS and the alternate driver's documented collision-errno limitation remain
bounded existing limitations. The **new plaintext EIO is not explained merely
by those backing-filesystem limitations** and has no located equivalent upstream
control in the inspected closeout evidence.

Fresh SSH inspection found macOS 27.2.1 build 26B131, Darwin 27.2.0 arm64, and
unchanged boot time `{ sec = 1795714904, usec = 184508 }`. The installed CLI still
hashes to `4054078be9a26388be0d5c7ccfadb9b4a3e610eefc691e40cfdbf95c4974dc54`;
the root-owned native exFAT driver still hashes to
`c11f6960a81e52c37e43d6655d2339796d24cf783e1383385a8700e3fa599a73`.
No matching proof6/round worker, mount or pair session was found. Scoped `lsof`
checks found no holders for the retained exFAT original, failed CryFS clone or
inner sample. Attempt 5's embedded `status: running` is stale historical state,
not an active job. In progress: **None**; the retained task is unstarted.

This assessment ran no tests, builds, capability launches or host changes.
Buran was not rebooted; its additional close/reopen evidence remains the
authorized persistence scope. Searches and raw-log review were bounded to the
identified receipts, harnesses, source and relevant history; no exhaustive
upstream attribution or new hardware qualification is claimed. Private hashes,
source pointers and fresh observations are retained in
`target/goal-validation/pair-progress-20261128/macos/exfat/`.
