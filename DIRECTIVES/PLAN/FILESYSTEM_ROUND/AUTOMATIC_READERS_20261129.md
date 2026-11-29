# Automatic native filesystem readers — 2026-11-29 UTC

Source change: `78fca34717947825f458d77414c668db6e06c6f6`.

Ordinary mount uses the selected host driver's capabilities: writable when
supported, otherwise read-only for the known reader-only filesystems. Crypto
attachment remains writable; inner-filesystem access is independently selected
and checked against the actual native mount flags. No access selector or extra
notice was added. Creation still requires a writable filesystem route, and an
arbitrary writable-mount failure never triggers a read-only fallback.

## Focused native checks

| Host | Filesystem | Existing facility | Result |
| --- | --- | --- | --- |
| FreeBSD 15.1-RELEASE-p7 | APFS | `fsapfsmount` on the verified VeraCrypt decrypted regular-file view | Passed |
| OpenBSD 8.0 | ext4 | Base `ext2fs`, compatible ext4 feature profile | Passed |
| OpenBSD 8.0 | XFS | `fsxfsmount` on the verified VeraCrypt decrypted regular-file view | Passed |
| OpenBSD 8.0 | APFS | `fsapfsmount` on the same existing view | Passed |

Each case used ordinary CLI mount without an access flag, verified the known
PDF/text payload hashes and native read-only state, and closed normally with
no remaining plaintext mount. These are VeraCrypt regular-file import checks,
not filesystem creation, physical-provider, GUI, reboot or package-install
qualification. Existing seed images were wrapped in disposable encrypted
fixtures because historical test passphrases were not retained.

OpenBSD XFS/APFS derive their byte offset from the native disklabel. The selected
`a` partition must reach the end of the verified auxiliary image because the
existing readers accept an offset but no independent length bound. Source
generation, backing vnode, partition geometry and reader ownership remain
checked. No custom filesystem, aligned-read adapter or plaintext copy was added.
FreeBSD GELI/APFS and OpenBSD CRYPTO/RAID1C XFS/APFS do not acquire a new image
view from this change. DragonFly XFS/APFS remain unavailable.

Both native CLI builds passed. Focused checks passed: two FreeBSD filesystem
tests, five OpenBSD filesystem tests and one publication regression test.
The last required repairing stale test imports after the earlier shared
publication extraction (`9bffa94`), without changing publication behavior.
The first XFS smoke mounted and closed correctly but its new `statvfs` observer
returned `ENOSYS`; libyal does not implement that callback. The corrected check
uses native mount flags. Its final XFS and APFS checks passed. The earlier
observer failure remains separate evidence.

## Retained identities and receipts

Local evidence: `target/goal-validation/automatic-readers-20261129/` contains
the build/test logs, source-input hashes, native summary and per-host receipt
archives. Product Rust inputs match the built overlay; final harness changes
are separately identified there. Tested CLI SHA-256 values:

- FreeBSD: `7d8be2629af11fef850e5d14e82ba46801c387ecc46f44a03d64fd5852998988`.
- OpenBSD: `86e2ad2303e9d8ba615aa8089a45b037220264f77658e4ab745370e8f96428a1`.

Remote final receipts:

- FreeBSD: `/srv/lurker-fresh-20261127/fixtures/automatic-reader-20261129/import-veracrypt-apfs-wcyiqhl0/result.json`.
- OpenBSD, below `/tmp/lurker-auto-ro-20261129/`: `import-ext4-g2rkdv7l/result.json`,
  `import-xfs-e40oykcp/result.json`, `import-apfs-5nb29_ls/result.json`.

The isolated administrator-owned test prefix was
`/usr/local/libexec/lurker-auto-readers-20261129` on each host. The installed
global CLI, desktop, encryption backend and host filesystem drivers were not
replaced. No broad matrix, crash, shutdown or desktop testing was repeated.
