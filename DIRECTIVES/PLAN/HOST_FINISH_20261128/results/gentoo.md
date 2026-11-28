# Gentoo NTFS host finish — 2026-11-28

Branch: `host-finish-20261128-gentoo`. Handoff revision:
`c8148ab2010aad831da7984e3ccf965fa08d32ae`, verified to contain all eleven host
plans. All edits and dispatch use the dedicated Gentoo worktree; canonical WIP is
preserved. No agents were spawned. This checkpoint is incomplete until the
candidate and installed acceptance receipts below are closed.

## Already done

Earlier native container/device/backing payload and normal reboot work retains
its original 576/678/e927 artifact identities and scope in `GENTOO_RESULTS.md`.
The 36 non-NTFS namespace scopes remain closed under their original e927 identity.
The shared create-only fix `4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c`
is consumed unchanged. Current `linux_workflow.rs` SHA-256 is
`7b2e26feefbe0f6ad6b7d358e67e7336a49caa60b72a9e6ed4f4dfc3c661fe35`.
It initializes only newly formatted NTFS roots; ordinary open has no metadata
rewrite. openSUSE's first-four, old-open and namespace receipts were reviewed as
implementation references; they are not Gentoo passes.

## Work completed in this run

- Claimed Gentoo, reconciled processes, mounts, loop/mapped devices and runner
  state. No live previous controller or encrypted session was found. The host
  had rebooted to boot `ecef6d5c-1008-4ec7-ba4e-d91f64f4e0a2`, still running
  `7.3.6-gentoo-dist-bin`; no reboot was requested by this run.
- Verified domain UUID `e213747f-89c4-45d3-a430-6130c17ad73b`, work disk
  serial `lurker-build-gentoo`, ext4 UUID
  `0f324a9f-46f2-48d5-8194-67715bfac82e` and absence of consumers, then
  remounted its existing work directory under the runner host lock. Expanded
  that owned disk from 64 to 96 GiB and used normal online `resize2fs`, leaving
  about 34 GiB available. System disk and scratch disk were preserved.
- Inspected previous successful maintenance exits and current Portage world
  pretend: no package updates were pending against the current repository
  snapshot. Rustup Rust/Cargo 1.100.0 and the existing managed Python are reused.
  Initial RAM: 4,079,611,904 bytes, no swap; root: 2,308,288,512 bytes free.
  Build/package controllers keep the existing 2 GiB root/work safety floor.
- **NTFS-VERIFY baseline:** runner `20261128T072853Z-94a89d5e`, harness
  `33c5d01d072665d976d6e873eaa0ef3fd73e5781`, passed. The old installed
  e927 helper opened/closed an exclusive byte copy of the retained NTFS image
  twice. Root 1300:1300/0777, ACL, all five hashes and recorded file metadata
  remained unchanged. Original ciphertext and keyfile hashes remained unchanged.
  This intentionally records old insecure metadata; it is not a privacy pass.

## Candidate and task-to-case ledger

**NTFS-CANDIDATE:** frozen product source
`89b1215f16f57ae165c9a00cc47023ec196ece58` (verify against runner manifest),
runner `20261128T073131Z-f12e201f`. Native build/staging recipe reuses Gentoo's
Cargo and backend caches; package creation uses `scripts/build-linux-package.py`,
with version `0.1.20261128.1`. Workspace check passed; workspace test, release
build, packaging checks, native bundle, Portage upgrade and installed integrity
are pending at this checkpoint.

**NTFS-VERIFY:** prepared retained affected cases:

| Backend | Role/source | Frontend/caller | Profile |
| --- | --- | --- | --- |
| LUKS1 | native NTFS3 / file | installed CLI / UID 1300 | AES, binary keyfile |
| LUKS2 | native NTFS3 / file | installed CLI / UID 1300 | AES, binary keyfile |
| privileged VeraCrypt | native NTFS3 / file | installed CLI / UID 1300 | AES, binary keyfile |
| LUKS2 | native NTFS3 / file | installed strict desktop helper / UID 1300 | AES, binary keyfile |
| existing NTFS | disposable copy / file | installed helper / UID 1300 | preserve baseline root/ACL/file metadata/data |
| native NTFS3 | candidate LUKS2 file | installed helper / UID 1300 | frozen eleven-action namespace worker |
| gocryptfs, CryFS, Cryptomator | plaintext over native NTFS3 backing | installed helper / UID 1300 | normal fixed directory profiles, eleven actions each |

Each fresh file case requires native provider/mount proof, three normal mounts,
write/close/reopen/append/close/reopen/five-hash verification, private caller root,
owner access and real foreign list/read/write/create refusal with traversable
ancestors and zero foreign effective capabilities. The four namespace scopes
require protected hashes/metadata, normal worker exit 0, normal close/reopen and
absence of deleted names. The namespace harness is the unchanged
`0071bd80c7e9d45e37a163630836b78f6a0d8cf9` reference.

Exclusions are explicit: this bounded correction follows the retained first-four
file routes, not additional device cases/cipher permutations, userspace LKL,
a new GUI filesystem selector, reboot or fault campaigns. Previous device
results keep their historical identities. Strict helper requests and the actual
installed software-rendered desktop window cover the affected packaged frontend
path. No assigned operation needs the late deep-memory/kernel-debug stage.

## Evidence and remaining work

Canonical private evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/gentoo/`.
Preflight files retain the first failed serial-path lookup, successful retry,
storage growth and maintenance output. No failed fixture was deleted.

Remote work root:
`/srv/lurker-native-fresh-20261127-gentoo/host-finish-20261128/`.
Baseline receipt: `old-package-baseline/result.json`.
Build evidence: `build-89b1215f16f5/`.
Local runner manifests/results are under this dedicated worktree's
`target/remote-test/` using the two run IDs above.

Still remaining: finish the frozen build/package checks, deploy the exact native
bundle through trusted Portage paths, run installed acceptance, collect and audit
receipts/artifacts, account for final jobs/mounts/devices/configuration, then close
both task tags and release only this run's claim. No user decision is currently
required. Finalized filesystem-support assessment remains unchanged; no progress
score is assigned here.
