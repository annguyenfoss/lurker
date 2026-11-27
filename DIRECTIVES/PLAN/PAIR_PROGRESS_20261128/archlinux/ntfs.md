- Arch Linux
  - NTFS
    - Completion: **4/5**
    - Completion judgement: The shared fresh-root correction is implemented and has separately identified openSUSE qualification, but Arch still installs the older e927 package. Its affected candidate checks and four explicitly retained namespace scopes have not executed. This is bounded deployment/qualification work, not a missing filesystem implementation or merely report consolidation.
    - Filesystem support: **4/5**, immutable finalized assessment.
    - Remaining works:
      - **NTFS-CANDIDATE:** Package/deploy the existing fresh-create correction through the trusted Arch product paths; record exact CLI/helper/package identities and run the affected native fresh-create/private-root checks, caller/foreign access checks and ordinary-open metadata-preservation check. Keep unchanged earlier coverage under its original identity.
      - **NTFS-NAMESPACE:** Complete the four retained scopes on the corrected native NTFS backing: one disk route plus gocryptfs, CryFS and Cryptomator; retain actual caller identity, all namespace actions, successful worker exit and normal product close. Consolidate these receipts and final retained-work state.
    - Complexity:
      - **NTFS-CANDIDATE — Moderate:** The code and demonstrated procedure already exist. Native packaging/trusted installation and exact-artifact privacy/compatibility checks require care across the affected entry points; no new encryption engine or kernel change is indicated.
      - **NTFS-NAMESPACE — Low:** Four bounded applications of the existing qualified harness and established lifecycle, with preservation of fixtures and protected data.

Read-only observation: **2026-11-27 18:57:30–19:00:20 UTC**. Starting source HEAD
was `c3c8e926be1e3916569a7b6a246077234225c8d1` (the round README commit;
handoff product/directive baseline `25d480a`). No builds, engineering tests,
mount changes, deployment or cleanup were performed for this assessment.

## Independent evidence

- Inspected `4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c` and current
  `crates/lurker-core/src/linux_workflow.rs`. Fresh formatting alone invokes
  native NTFS root initialization; its held-directory path verifies the mount,
  owner and mode 0700, synchronizes, and unmounts normally. Ordinary open does
  not call that formatting branch. The current file and committed correction
  both hash to `7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35`.
  The e927-to-current workflow diff contains this 26-line correction; the
  relevant workflow/system/profile source files have no dirty changes.
- Fresh SSH to `adjutant@archlinux-core-01` read the actual package manifest:
  source `e927e40bb235815343302677531d48f1afa4f939`, package
  `lurker 0.1.0.native20261127.e927e40-1`. Actual installed hashes are CLI
  `0a3b3548dc0e53e9b124904ffebbb83261d07baa15b7c1592640ad968b812d88`,
  helper `6ac51400425b37e9f7072aea0cd6e538817e585626ea10a1ea29245d6141b696`,
  desktop `237da25ead1e56ba23ccb01a3f4f81752c8fee0236edbbbf0a9c7cfedc0c3cd7`.
  Bounded named-prefix/build/workspace inspection found no Arch correction
  candidate receipt or deployment. This is not a whole-host absence proof.
- Independently inspected twelve NTFS lifecycle bodies from
  `target/goal-validation/native-fresh-20261127/hosts/archlinux/`:
  `cases/final-576505d/matrix.json` (six file/backing cells),
  `device/inner-576505d-canonical.json` (three device-inner cells), and
  `device/folders-576505d-remainder.json` (three device-backing engines).
  Every lifecycle has seven successful non-timeout operations, four initial
  hashes, five matching append/final hashes, unchanged PDFs, changed text and
  an absent final mount. Their source is `576505d554d798422840a06322dfa93b899365bc`;
  product CLI hash is
  `59f439699ebeea1c375f578a31cd8c0859610ece536f803bc200309f08a1be6c`.
- The six disk-inner NTFS cases actually record caller UID/GID 1300 and root
  mode **0777**, despite NTFS3 private mount masks. This is historical Arch
  product metadata, not an inferred failure from another host. Fresh scoped
  privileged reads of remote
  `cases/final-576505d/lurker-fs-cli-jhdmq5v_/result.json`, `00-create.log`
  and `06-unmount.log` independently confirm genuine NTFS3 create, ordinary
  close and the recorded metadata/hash outcomes. No foreign-user operation is
  present in that receipt; it does not establish an Arch foreign-access
  reproduction or corrected privacy pass.
- Read the executed baseline harness body at `576505d:scripts/test-filesystem-cli.py`;
  its hash matches the receipts' frozen-body hash
  `336d75d8dcc7c18b599bf8311feb022a8adc0eabf46a5ab2578a8c858d43221d`.
  It checks actual inner/backing mount identities and normal reopens but does
  not execute the separate rename/unlink/rmdir or foreign-denial supplement.
- Freshly read remote
  `/srv/build/lurker-ufs1-archlinux/workspace/namespace-supplement/result.json`,
  hash `70cf7935a99e275d5babe363a80b7ab0088e2bd5d642c46ac1bf223979b10370`.
  It is terminal, `completed-with-NTFS-held-for-coordinator`, lists nine other
  filesystems and no NTFS case, and records 9 native plus 27 directory passes.
  Its helper/harness hashes match the retained source identities. The local
  `build/mounted-namespace/completion-evidence-index.json` explicitly retains
  four NTFS sessions. The hold itself is coordination history; the unexecuted
  scopes and undeployed correction are the actual remaining work.
- Separately read openSUSE's raw `first4-result.json`, `old-open-result.json`,
  `final-audit.json` and `source-equivalence-4cdd3e6.json` under
  `hosts/opensuse/build/ntfs-root-candidate-1/`. They retain base `e71db1b` plus
  overlay `4e9d1aa3704ca341e7c92e002b9bbaa04cce3ed8156bd80a7a6777c6f2e59f6e`;
  the corrected file matches current source exactly. Four first product cases
  passed; the old insecure image's metadata stayed unchanged on ordinary open.
  The later candidate audit records the component/namespace closeout. These
  support reuse of the existing correction, not Arch installed-artifact passes.

## Completed scope and actual state

Create + Read/Write, downloaded payload persistence, normal close/reopen and
append are established in the twelve original native NTFS cells. The separate
native feature receipt `validation/features-final576/features-ntfs.json` records
persistent chmod/chown/ACLs, hardlink and no-replace rename observations;
reflink is unsupported in that sample. Those settled observations do not change
the finalized 4/5 support score.

The host runs Arch kernel `7.3.6-arch1-1`, boot ID
`3972b223-3a7d-4450-ab19-ebad63e75b5b`; installed NTFS tools are
`ntfs-3g 2026.9.28-1`. Fresh all-UID process metadata plus scoped command-name
inspection found no active Lurker/backend/build/namespace job, owned mapper,
loop or encrypted product mount. The ext4 work volume `/dev/vdb` remains mounted
at `/srv/build/lurker-ufs1-archlinux`; it is retained workspace, not a running
NTFS qualification. No job was stopped or started.

## Limits and private evidence

The old receipt metadata is not an executed foreign-denial check. No corrected
Arch product, all-filesystem GUI, current-HEAD build, NTFS-specific reboot or
power-loss result is claimed. The inspected `validation/helper-reboot678/result.json`
uses other filesystems and cannot supply an NTFS reboot pass; that search limit
does not create a new standalone reboot task. Earlier finished work remains
closed. Historical overwritten physical-folder console logs and lost early
synthetic factors remain missing; structured lifecycle receipts survive.

Initial login-user reads could not traverse one root-owned baseline fixture;
bounded authorized read-only privileged reads then recovered its result and
named logs without changing permissions. Two guessed namespace directory names
were absent; the actual retained path above was located and read. Searches were
bounded to the assigned host's named evidence/build/workspace roots and named
administrator prefixes, not entire caches or disks.

Private outputs:
`target/goal-validation/pair-progress-20261128/archlinux/ntfs/assessment.json`,
`primary-receipt-audit.json`, `source-identities.json`, `remote-state.txt`,
`remote-primary-receipts.txt`, `remote-protected-primary.txt`, and
`remote-final-state-and-controls.txt` under the same directory.
