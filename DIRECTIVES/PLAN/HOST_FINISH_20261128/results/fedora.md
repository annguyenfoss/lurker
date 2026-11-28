# Fedora host finish — execution checkpoint

Branch: `host-finish-20261128-fedora`. Handoff and initial product source:
`c8148ab2010aad831da7984e3ccf965fa08d32ae` (all ten host plans verified present).
Canonical unrelated WIP is preserved; all editing and dispatch uses the dedicated
Fedora worktree. No agents were spawned.

## Task-to-case ledger

| Tag | Required case and admission gate | Current result |
| --- | --- | --- |
| UFS2-UNLINK-CAUSE | Existing host FUSE-UFS source/pins; disposable raw 512 MiB 32768/4096 UFS2, unchanged namespace probe as UID 1300; syscall trace and foreground daemon wait/log | Pending ordinary reproduction |
| UFS2-ROUTE-RESOLUTION | Compare equivalent unmodified pinned upstream; confirmed userspace remedy with provenance, or evidenced limitation requiring scope agreement | Pending cause |
| UFS2-NAMESPACE-REQUALIFICATION | Native VeraCrypt inner plus gocryptfs/CryFS/Cryptomator backing, protected data and normal close; input-affected lifecycle/package gates | Held behind remedy |
| NTFS-CANDIDATE | Native Fedora RPM from frozen source; AES binary-keyfile LUKS1/LUKS2/privileged VeraCrypt CLI file creates and LUKS2 helper file create; UID 1300 private-root persistence and actual unrelated-user denials; independent old-root preservation | Pending build and runtime |
| NTFS-NAMESPACE | LUKS2/NTFS inner plus gocryptfs/CryFS/Cryptomator on NTFS3; eleven actions each, worker exit zero, protected bytes, normal close and reopen | Pending candidate |

These retained NTFS permission/namespace cases cover file containers. Historical
physical-device, other cipher, password/frontend and reboot receipts retain their
original artifacts; they do not establish execution of the new NTFS candidate.
No new cipher permutations or physical-device campaign is added.

## Observed preflight

SSH `adjutant@fedora-core-01` works; `sudo -n` succeeds. Kernel remains
`7.3.4-300.fc45.x86_64`; current boot is `f1a15c68-1685-4409-bfad-ffcf46c3c48f`.
No vault mounts, loop devices, mappings, relevant compiler/backend processes or
runner lock were found in the initial bounded inventory. The retained ext4 disk
serial `lrkf-fedora-store` and its round bind remain mounted. Failed originals
are preserved. RAM is 4,088,737,792 bytes with 4,088,393,728 bytes zram swap;
root has about 19.8 GB free, fixture storage about 10.2 GB. `/tmp` is a separate
2 GB tmpfs and will hold runner source/logs, not images or Cargo products.
Use one Cargo worker and the inspected warm cache; serialize host jobs.

The installed FUSE-UFS driver still hashes to
`237e0467fa4da053c721dd171b71243aee4c7e056a9b66054d6e4ed938c70f30`;
formatter SHA256 is `34ceb4eb7d6c91d74f3e345c63bb718c51b20a89184daabd0664cdc33b894bc3`.
No existing daemon coredump/journal entry establishes the historical exit cause.
The allocator assertion remains a hypothesis until actual daemon evidence.
Source review confirms `linux_workflow.rs` is identical to commit `4cdd3e6`.
The openSUSE reference is a base-plus-overlay reference, not a Fedora pass.

`dnf check-upgrade --refresh` found pending updates, including kernel 7.3.6;
maintenance is required before candidate freeze while preserving the qualified
7.3.4 module cohort. No maintenance has yet been applied in this checkpoint.

Private evidence:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/fedora/`.
Initial partial preflight stopped at absent `/srv/build`; the subsequent complete
bounded inventory and maintenance query are retained beside it. This was an
observation correction, with no fixture mutation or test result.

## Remaining and custody

All five tags remain open. Only ordinary logs/source review, supported syscall
tracing and disposable reproduction are scheduled now. No deep-memory inspection
or kernel injection/debugging is currently needed or scheduled. Original failed
UFS2 fixture hashes/protected-after state remain historical and unproven as
documented in `NATIVE_FRESH_20261127/FEDORA_NAMESPACE.md`.

## Subsequent execution milestone

The current Fedora plan's independent repair authority was consumed from
`661ef6ccbd20f85629e6fbf6dd486ff66528ede3` as `834d6ba`. There is no peer
approval/ownership dependency. No deep-memory inspection or kernel debugging
was needed for the causal evidence below.

Maintenance run `20261128T072552Z-b8d6c95b` passed. All 21 offered package
updates were applied, retaining both installed old kernels and setting 7.3.4
as the default to preserve the qualified external-module cohort. New kernel
7.3.6 is installed but not boot-qualified; `needs-restarting` reports that its
utilization needs a reboot. Current runtime qualification remains explicitly
on 7.3.4. No fixture/storage migration or security-policy change was made.

Installed-driver reproduction `20261128T072751Z-50e19858` captures the exact
failing `unlinkat(5, "child.bin", 0) = -1 EIO` before parent fsync. The actual
foreground FUSE-UFS process panics in `rufs/src/ufs/balloc.rs:125` and exits
101; the distinct namespace worker exits 1. Trace records fragment address
4176, release size 32768, block size 32768 and fragment size 4096. The old
assertion computes 1+8 <= 8 for a valid aligned full block. This confirms
the mixed-unit assertion cause in a new equivalent disposable layout; it
does not reconstruct the missing original daemon exit retrospectively.
The daemon automatically unmounted its owned endpoint; failed image and logs
remain retained, with no forced cleanup or original-fixture mutation.

Unmodified public upstream pin `ee5c4a447da98220a11edb69a225d51379afc4fb`
was rebuilt and compared in `20261128T125332Z-527e9c34`. The actual control
binary SHA256 is `49741d1b11fc49337d24ea508563f0bdab655903d248732d51c47f8a53cb47fc`;
it reproduces the same assertion/EIO and actual daemon exit 101. Two prior
comparison attempts (`20261128T073210Z-eafb50c2`,
`20261128T125159Z-181f24b8`) are **invalid upstream comparisons**: Cargo built
upstream into the runner target, while Make copied the retained patched
driver from a different target. Their raw receipts remain preserved. Explicit
`CARGO_TARGET_DIR` now binds the compiled and copied binary. Merely unchanged
source manifests did not establish executable provenance for those attempts.

The ready userspace correction was reviewed and consumed from Ubuntu commits
`b8e449b79fe76e3cf5c1b17f27f545bcd894c910`,
`02715713e1ec4b0aee894fcc6f8247d313e84b6c`, and
`100405a34c1632bcb7e313a513b169db18c34537` as
`e737d04`, `79fb5a8`, and `91a9de6`. It changes only the fragment-offset bound,
retaining the invariant and bitmap/counter logic. Public upstream inputs,
the three retained prerequisites, correction and BSD license are tracked in
`native/linux-ufs2/`. Fedora's native build/control/install remains required;
another distro's receipts are not Fedora acceptance.

Frozen Fedora product source `7417abca0266c2e7fd84a4bf48d5fa223b9fb775`
passes workspace build, check and tests in `20261128T072927Z-5625b883`:
199 passed, zero failed, 15 ignored. Packaging initially rejected the old
crypto envelope and old Cryptomator helper inventory. The corrected package
reuses the exact native crypto payload under a newly verified source envelope,
and the identified Debian e71 Cryptomator SDK whose Java sources are identical
to the frozen product. Gocryptfs/CryFS identities remain unchanged. No donor
Rust package or source overlay is consumed. Repackaging passes in
`20261128T125332Z-527e9c34` with no Rust rebuild:

- RPM SHA256: `ef30c5c848166140ce91b3ac18153dda95395f4293fd1ce0083ebe047f1c6fce`.
- Staging archive SHA256: `cf5b80999a0d6ac323f697564e10870000c146dcb6f707bebe43f7e8fdeb21fc`.
- Backend source/export identities: remote `package-v2/result.json` and its
  exact per-file binary manifests; collected private receipts archive.

Initial installed run `20261128T125719Z-924b88cb` stopped before extraction
because Fedora rejects the unsigned development RPM (`digests SIGNATURES NOT
OK`). This policy failure is retained. The established scope remains actual
RPM extraction plus verified administrator-controlled prefix, not a system
RPM installation/signature-policy pass. No `--nosignature`, policy exception,
signature fabrication or global package replacement is used. The corrected
controller records policy observations separately and verifies the exact
archive plus every extracted/installed payload manifest entry. Installed
runtime continuation: `20261128T125803Z-d2f1a9d9`.
