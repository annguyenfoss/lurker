# gocryptfs metadata on ext4 backing storage

Status: deferred improvement. The current configured workflow is qualified;
full attribute preservation and automatic repair of affected existing vaults
are not claimed.

## Storage roles and the observed failure

This issue concerns an ext4 filesystem holding a gocryptfs encrypted directory.
The ext4 backing driver and the gocryptfs plaintext mount are separate layers:

```text
ext4 storage accessed through a macOS driver
    -> gocryptfs ciphertext directory
    -> local FUSE-T FSKit plaintext mount
    -> files used by the application
```

The default macFUSE ext4 backing configuration returned ENOTEMPTY when removing
nominally empty plaintext directories. Ciphertext enumeration showed an
AppleDouble companion beside `gocryptfs.diriv`. The pinned gocryptfs Rmdir code
rejects a directory containing more than its expected IV file; its limited
`.DS_Store` handling does not establish a general AppleDouble repair procedure.

A fresh backing mounted with the documented `noapplexattr` option passed all
15 namespace/syscall operations, normal close/reopen, protected-byte hashes and
deleted-name absence. This includes the latest installed package's closing run
`20261128T163746Z-029af34e`.

Pristine upstream independently reproduced the default failure using native
macFUSE plaintext, including when opening the exact ciphertext previously
created through the CLI's FSKit mount. Both routes passed on the fresh configured
backing. The upstream transport difference remains explicit: this was not an
unmodified-upstream FSKit comparison.

## Source findings and their limits

The pinned fuse-ext2 source assigns `NULL` to its set, list and remove attribute
callbacks. Its get callback alone is not a complete attribute implementation.
macFUSE documents an AppleDouble fallback when native attributes are unsupported.
Together these facts support a driver/metadata explanation for the observed
extra entries. The exact original macOS sidecar-creation call was not traced.

`noapplexattr` denies `com.apple.*` attributes on the backing mount. It does not
change gocryptfs's encryption format, erase existing sidecars, or demonstrate
lossless Finder/resource-fork behavior. The option applies to the backing mount;
it is not equivalent to disabling every attribute on the plaintext vault.

Changing only gocryptfs's plaintext transport is not the primary proposed fix:
the pristine native macFUSE route also reproduced the default-backing failure.
Ext4's on-disk ability to store attributes is distinct from a particular driver's
ability to expose them correctly on macOS.

## Existing implementation references

- `native/macos/fuse-ext2-macfuse.md` records the working mount configuration.
- `native/macos/fuse-ext2-macfuse-xattr.patch` adapts the get callback ABI; it
  does not implement a complete attribute subsystem.
- `native/macos/lklfuse-darwin.patch` already contains native attribute wrappers
  and Linux `user.` namespace mapping, with ext4 in its filesystem whitelist.
  This source availability does not itself qualify a new backing route.
- `scripts/remote-test/macos-namespace-boundary.py` supplies the 15-operation
  workload, exact native mount observations and actual driver/engine waits.
- `scripts/remote-test/macos-native-policy-boundaries.py` audits the latest
  packaged CLI and direct-engine controls against the frozen manifest.
- `scripts/remote-test/macos-pristine-gocryptfs-control.py` and the corresponding
  audit retain the upstream attribution boundary.

## Bounded alternatives

| Alternative | Practical benefit | Qualification needed |
| --- | --- | --- |
| Keep current `noapplexattr` backing configuration | Already passes the recorded ordinary namespace and data lifecycle | Keep its metadata limits visible; do not call it an existing-vault repair |
| Evaluate existing LKL ext4 support or an established external native-attribute driver | Potentially store metadata without new backing sidecars | Actual macOS mount, complete attribute semantics, inter-OS names, permissions and ordinary teardown |
| Evaluate upstream fuse2fs | Established e2fsprogs implementation with attribute callbacks and macFUSE compatibility work | Correct Darwin build and namespace behavior; its documented journal limitations must be acceptable before adoption |
| Migrate readable plaintext into a fresh qualified vault | Uses the existing engine and ordinary copying rather than a new ciphertext repair algorithm | Original preserved, complete file enumeration, required metadata, verified destination and normal reopens |

Prefer one candidate evaluation at a time. Check the exact released version or
published established compatibility patch first. A buildable driver or its
README feature list is not installed-product qualification. Do not switch all
filesystem adapters merely to explore this one metadata boundary.

fuse2fs's reviewed source warns that it does not use the journal for ordinary
writes. Its ability to replay an existing journal is a different capability.
Do not exchange a metadata inconvenience for an unacknowledged durability loss.
Recheck this behavior in the actual future candidate instead of assuming a
development branch or a newer name has solved it.

## Cross-platform attribute names

gocryptfs stores encrypted attributes under `user.gocryptfs.` names, and its
Darwin code passes those names to native attribute calls. The examined LKL
backing mapping adds a Linux `user.` prefix to a macOS name. Composition could
therefore store `user.user.gocryptfs...`, while native Linux gocryptfs expects
`user.gocryptfs...`.

This is a source-derived compatibility risk to test, not a recorded failure of
the current qualified backing. Do not promote a candidate based only on Finder
metadata or ordinary file hashes. Test the logical plaintext attribute and its
actual ciphertext-storage name in both creation directions. Do not invent a
Lurker-only encrypted attribute format to hide a mismatch.

## Proposed investigation

1. Freeze the CLI, gocryptfs, driver and FUSE identities. Keep the current working
   configuration as a positive control and the default failure as a preserved
   negative control. Use disposable copies, not an existing user vault.
2. Probe the candidate backing directly: get/set/list/remove, create-only and
   replace-only behavior, binary/empty values, and missing-attribute errors.
   Confirm native storage rather than assuming that a successful set avoided
   sidecars. Record unsupported sizes without silently truncating values.
3. Run the existing product namespace workload. Verify directory deletion on
   its first ordinary attempt and absence after reopening. Compare direct
   pinned upstream where a new external failure needs attribution.
4. Add a small representative plaintext metadata sample through gocryptfs.
   Inspect actual backing attributes and sidecars before and after close.
5. Run the same encrypted vault through the two-OS procedure in
   [cross-platform qualification](CROSS_PLATFORM_QUALIFICATION.md). Verify both
   original data and required attribute values after each transfer.
6. Choose a candidate only when its benefit, privacy, metadata boundary and
   normal teardown are demonstrated. A narrow missing-prerequisite diagnostic
   may be appropriate; a generic filesystem health or repair framework is not.

## Existing vault disposition

Never remove every `._*` entry or hide them with `noappledouble` to manufacture a
pass. Preserve original ciphertext, configuration and metadata. Switching mount
options or drivers does not migrate metadata already stored as sidecars.

For a future migration, copy from a readable plaintext view into a fresh vault
and account for unreadable entries or required metadata explicitly. Preserve the
original until the new vault passes complete comparison and normal reopens on
both systems. A successful copy command alone is insufficient.

An OS-supplied metadata merge tool would require its own demonstrated semantics
on copies and a backing driver capable of holding the attributes. Such a tool
is not approved here as an automatic ciphertext repair. Prefer ordinary verified
migration unless a proven upstream repair procedure exists.

## Acceptance and stop conditions

Acceptance requires real local mount identities, all assigned namespace checks,
normal worker/backing exits, data and deletion verification, and an explicit
metadata result after a two-OS round trip. Preserve default failures and report
the candidate's journal, ownership and unsupported-attribute boundaries.

Stop a candidate that needs new filesystem internals, an invented metadata
translation format, speculative deletion of encrypted storage, or a new FUSE
transport. Do not select deterministic filenames, plaintext filenames or weaker
crypto settings merely to avoid the problematic IV companion.

## Primary sources

Pinned fuse-ext2 callback table and get implementation:

https://github.com/alperakcan/fuse-ext2/blob/ae35afb9ab08d87c66c1e021df792b3a7c4308b0/fuse-ext2/fuse-ext2.c

https://raw.githubusercontent.com/alperakcan/fuse-ext2/ae35afb9ab08d87c66c1e021df792b3a7c4308b0/fuse-ext2/op_getxattr.c

macFUSE mount options:

https://github.com/macfuse/macfuse/wiki/Mount-Options

Pinned gocryptfs directory and attribute behavior:

https://raw.githubusercontent.com/rfjakob/gocryptfs/756cd453d7afe69fd2a00a7592fd2d9869a6f756/internal/fusefrontend/node_dir_ops.go

https://raw.githubusercontent.com/rfjakob/gocryptfs/756cd453d7afe69fd2a00a7592fd2d9869a6f756/internal/fusefrontend/node_xattr.go

https://raw.githubusercontent.com/rfjakob/gocryptfs/756cd453d7afe69fd2a00a7592fd2d9869a6f756/internal/fusefrontend/node_xattr_darwin.go

Existing external native-attribute design:

https://raw.githubusercontent.com/HuanchuanTech/xlinuxfs/v1.0.4/docs/filesystem-capabilities.md

Upstream fuse2fs implementation and published compatibility change:

https://raw.githubusercontent.com/tytso/e2fsprogs/master/misc/fuse2fs.c

https://kernel.googlesource.com/pub/scm/fs/ext2/e2fsprogs.git/%2B/087388d17d09bfadd3daff3cea60d07000ef56b6

The master URL is a discovery reference, not a frozen candidate pin. Record the
actual revision and patch provenance before a future build.
