- openSUSE
  - UFS2
    - Completion: **4/5**
    - Completion judgement: Basic integration and recorded lifecycle qualification are complete. Shared-driver applicability review and a small held namespace/permission supplement remain technical work; this is not documentation-only 5/5. No openSUSE ordinary-unlink failure has been established.
    - Filesystem support: **4/5**, copied unchanged from the finalized pre-crash assessment.
    - Remaining works:
      - **UFS2-APPLICABILITY:** Resolve whether the shared ordinary-unlink/daemon-loss finding applies to the retained openSUSE driver/layouts before releasing the hold. A source hypothesis is not a captured crash cause.
      - **UFS2-NAMESPACE:** Once that hold is resolved, finish the retained native UFS2 and three UFS2-backed directory-engine namespace scopes, including actual unlink/rmdir, normal worker exit and normal product close evidence.
      - **UFS2-PERMISSIONS:** Finish the prepared, unstarted LUKS1/UFS2 representative caller/foreign-user sample and consolidate its precise scope.
    - Complexity:
      - **UFS2-APPLICABILITY — Moderate:** The allocator source matches the implicated cohort, but observed failures elsewhere vary by layout and lack captured daemon exit/backtrace. Matching source does not establish an openSUSE failure or its cause.
      - **UFS2-NAMESPACE — Low, conditional:** The eleven-action harness and provenance exist; four bounded scopes remain after the hold. A newly discovered defect would need separate diagnosis.
      - **UFS2-PERMISSIONS — Low, conditional:** One existing representative plan/controller remains. It needs actual owner/foreign calls with traversable ancestors, rather than a root-mode inference.

Independent read-only SSH observations were collected on 2026-11-27 at
18:59–19:00 UTC (2026-11-28 Asia/Saigon). Assessed product baseline:
`25d480a92052551cc7b61a7ca9bef9417a4af684`. Concurrent report-only commits
changed checkout HEAD; its captured identity is in the private assessment.
No tests, builds, probes launching work or host changes ran.

The actual `cases/final-678-ufs2-matrix.json` and
`device/final-device-678-ufs2.json` contain twelve passing lifecycles: six
container/backing and six device/partition-backing cases across LUKS2, LUKS1,
VeraCrypt, gocryptfs, CryFS and Cryptomator. Each has seven successful product
operations, initial payload hashes, five matching append/final hashes and no
remaining final mount. Separate superblock/driver records identify UFS VERSION=2
and the host FUSE provider. These are genuine Create + Read/Write/reopen results
under source `67894f68525c55d5cbb48c743e1a98a308bd970f`, CLI
`0cd3eefd…9629a`; they do not exercise ordinary mounted deletion.

Fresh SSH reads of the retained container LUKS2 and device LUKS2 create/last-close
logs show actual formatting, mapper close and successful normal unmount, rather
than merely a summary label. The driver pagination control records 512 names,
then 513 with the new name visible, normal unmount and driver exit 0. The older
barrier retry controls retain their narrower scope; neither supplies last-link
unlink qualification.

The local permission checkpoint explicitly names `luks1-ufs2` as unstarted.
Its exact `plan-ufs2-v2.json` specifies one new 0.125 GiB representative. Fresh
SSH reading of the original native controller result finds six completed
other-filesystem samples followed by the NTFS failure, with no UFS2 row. Thus
the held UFS2 sample is not a failed openSUSE experiment. The later NTFS-only
namespace follow-up does not clear this pair.

Current core source uses administrator-controlled `fuse-ufs` for UFS2 creation
and open, keeps the 32768/4096 formatter geometry and refuses an unqualified
writable native-kernel fallback. Comparing its source with executed 678/e927
shows only the later NTFS-specific initialization changes. The three retained
NOREPLACE/BARRIER/READDIR patches contain no allocator repair; commit `9e27dcc`
addresses pagination, not deletion. Relevant source/patch paths have no dirty
changes. Unrelated BSD and documentation WIP was preserved.

Freshly read native source under
`/var/lib/lurker-native-fresh-20261127-data/fuse-ufs-readdir-retry/source/`
shows unlink calling `dir_unlink` then `inode_free`, which releases final-link
direct blocks through `blk_free`. `balloc.rs:125` still contains the mixed-unit
boundary expression discussed in the source hypothesis. Native file hashes are
`917fc29e…89c53` for `balloc.rs` and `ff4d0790…d0161` for `ialloc.rs`.
This independently confirms the retained source path; no daemon panic site or
openSUSE runtime failure was captured. Arch/Gentoo passing layouts and the
Debian/Fedora/Ubuntu failures remain separate observations. No speculative
kernel repair or cut LKL work is retained as an action for this pair.

The live host remains Leap 16.1, kernel `7.3.6-lp160.4.gf857b30-default`, boot
`4f2b5d8f-8d91-4705-8dfb-b7776e3ba4ab`. Installed RPM is
`lurker-0.1.0.20261127.3.e927e40-1.x86_64`; verification exits 0. Host
`/usr/local/bin/fuse-ufs` is root-owned 0755, SHA-256
`6ca60980b0963fe6f73b17098ba197f9fd77548e855d53fe571017812c9a0e63`,
matching the historical UFS2 follow-up cohort. Scoped process inventory finds
no Lurker/backend/build worker, no Lurker mapper, and no UFS2/encrypted fixture
mount. Remaining utility ext4/bind mounts are storage for retained evidence.
**Active work: None; supplemental qualification remains held.**

Evidence is retained privately in
`target/goal-validation/pair-progress-20261128/opensuse/ufs2/`: exact SSH scripts
and outputs, `local-receipt-review.json`, `source-history-review.json` and
`assessment.json` with full hashes/pointers. The bounded inspection covered the
named receipts, source files and selected raw logs, not every historical archive.
General frontend/reboot receipts were not relabeled as pair-specific UFS2
coverage or current-HEAD execution. The immutable support ceiling is preserved;
missing supplemental observations do not authorize reopening other FINISHED
pairs or repeating completed matrices.
