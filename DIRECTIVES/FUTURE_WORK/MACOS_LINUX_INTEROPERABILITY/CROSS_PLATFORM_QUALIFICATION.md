# Qualify the same encrypted storage on macOS and Linux

Status: proposed future qualification. The completed macOS CLI assignment remains
closed. Passing workflows separately on macOS and Linux do not by themselves
prove that the same artifact can move between the two with all required data,
ownership, metadata and filesystem features intact.

## Scope and user outcome

First qualify the existing shared formats discussed in this review:

| Encrypted format and storage | Initial scope | Later extension |
| --- | --- | --- |
| gocryptfs vault on ext4 backing | Current qualified backing configuration, followed by one candidate native-attribute driver if useful | Existing-vault migration only with a separately verified procedure |
| VeraCrypt file container with Btrfs | Existing single-provider native routes and recorded create profiles | Identified GPT partition after the physical-route work passes |
| VeraCrypt file container with XFS | Existing single-provider native routes and recorded create profiles | Same separate partition qualification |

Both creation directions matter. Mac-created storage opened on Linux tests a
different boundary from Linux-created storage opened on Mac. This proposal does
not assign a campaign for every backend/filesystem combination or another OS.

## Basic procedure

1. Record exact products, engine/driver/tool versions, privileges and caller
   UID/EUID/GID on both assigned hosts. Keep source kind, encryption method,
   filesystem role and filesystem features explicit.
2. Create the first disposable artifact through the actual packaged CLI on OS A.
   Write/sync the pinned payload and run the existing namespace workload. Close
   normally and confirm there is no active consumer before moving ciphertext.
3. Transfer the closed encrypted artifact or use the same explicitly assigned
   media on OS B. For copied files, record a complete transfer/hash check before
   opening; do not mount two writable copies as though they were one shared
   filesystem. A checksum after legitimate later writes is expected to change.
4. Open with OS B's actual CLI as its real login user. Verify the initial data,
   exercise namespace operations, append to the payload and create the fifth
   file. Close normally.
5. Return the resulting closed artifact to OS A. Verify all five expected hashes,
   metadata in scope and deleted-name absence after ordinary reopening. Close
   and perform the additional normal reopen required on Buran.
6. Repeat with OS B as the creator. Preserve negative and partial cases under
   their original identities; a manual repair or privilege workaround is not a
   normal cross-platform pass.

Use `scripts/test-filesystem-cli.py`, `test-mounted-payload.py`,
`test-mounted-namespace.py` and the relevant existing Mac controllers. Small
parameter extensions are preferable to a new orchestration service or another
general-purpose test framework.

## Numeric ownership

The same account name on two systems need not have the same numeric UID/GID.
For example, a Mac caller may be UID 501 and a Linux caller UID 1000. Lurker
initializes private roots on create and preserves stored metadata on ordinary
open. Its native Mac LKL adapter applies real request credentials to Linux
permission checks. A successful decryption can therefore coexist with a denied
directory traversal.

Test a deliberately different-UID case, including actual access and unrelated-user
denial. Do not solve it in the harness by recursively chowning the filesystem,
making a root world-accessible, or performing all data operations as host root.
The pass must use the ownership policy that the product actually supports.

Evaluate established mechanisms only where needed: deliberate common group/ACL
arrangements, compatible numeric identities for advanced setups, or supported
Linux ID-mapped mounts. An ID-mapped mount changes ownership interpretation for
that mount rather than rewriting all stored ownership. Its availability depends
on the selected filesystem, kernel and mount path; do not assume the same
operation exists on macOS or the unprivileged Linux userspace route.

An advanced manual recipe can establish a bounded capability without proving
an effortless default user flow. If ordinary-user portability needs product
integration, document the specific change separately. Do not add silent owner
rewriting or an invented identity virtualization layer.

## Attributes and other metadata

For gocryptfs, verify representative supported attributes through the plaintext
mount, then examine the actual names stored on the ciphertext backing. Exercise
read, replace and removal on the other OS. Include empty and binary values and
record unsupported sizes without corruption or silent truncation.

The backing driver's macOS-to-Linux `user.` namespace mapping must not make
gocryptfs's `user.gocryptfs.` storage names inaccessible from native Linux.
Attribute preservation through the Mac driver alone is insufficient.

Keep Finder/resource-fork metadata, encrypted user attributes, POSIX ACLs and
ordinary file data as separate claims. A driver may preserve one and not another.
Do not demand exhaustive metadata certification: select the small cases needed
to validate the proposed driver benefit and the product's actual promises.

See [gocryptfs metadata](GOCRYPTFS_EXT4_METADATA.md) for candidate selection and
existing-vault preservation. Do not run automatic ciphertext cleanup to make
enumeration or directory deletion pass.

## Filesystem feature compatibility

The reviewed Linux `system.rs::linux_format_args` uses the installed formatter's
defaults for Btrfs/XFS. The Mac guardian formatter uses explicit settings for
its qualified native implementation. Record the actual resulting feature sets;
a shared filesystem name alone does not establish compatibility.

Check both Linux-created defaults and the Mac-created profile against the exact
other-side driver. Record Btrfs checksum/compression and block geometry where
relevant, including Lurker's existing Linux zstd mount policy. Check XFS feature
bits against the Mac library's supported set. A later Linux write can exercise
features that a fresh Mac-only sample did not cover.

Where a compatibility profile is needed, prefer documented existing formatter
options supported by both sides. Keep the established create profiles until a
specific change is reviewed. A create-default or cipher change must follow
`DIRECTIVES/LLM/ENCRYPTION.md` and update its required code/docs together.

Do not downgrade existing filesystems, remove feature flags by hand or modify
kernel code to force an unsupported volume open. An older-driver limitation
should be reported or addressed through an eligible established update.

## Acceptance record

For each matrix row, retain:

- Product and harness commits, package/CLI/engine/driver hashes, toolchain and
  host/prerequisite identities on both systems.
- The exact originating encrypted artifact and its transfer/physical identities.
- Creation direction, real caller IDs, privilege route and native RW mount
  identities. Host-native and userspace Linux results stay distinct.
- Pinned payload values before/after append, namespace operation results and
  deleted-name absence after returning to the first OS.
- The required metadata/ownership results, filesystem features and any narrowly
  supported configuration or ordinary external prerequisite.
- Normal close/drain/worker exit results, recovery cases affected by actual
  changes, and final owned-resource inventories on both hosts.

A mount-only or root-only observation does not qualify ordinary user Create
plus Read/Write. A completed failed probe can settle a bounded limitation, but
cannot be recorded as a successful product workflow. Keep any accepted advanced
recipe distinct from automatic mainstream behavior.

## Work boundaries

Resolve [flush forwarding](VERACRYPT_MACOS_FLUSH.md) before making stronger
durability claims. No power cuts or Buran reboot/shutdown are proposed. No live
writable network sharing is proposed: the same closed encrypted storage is used
sequentially. Desktop interaction remains excluded.

Coordinate explicit ownership of both assigned hosts and disposable fixtures
before starting. Existing historical USB partitions are not an assigned test
target. A future physical phase needs its own exact media inventory and scope.

## Primary sources

Linux ID-mapping semantics and the maintained mount interface:

https://www.kernel.org/doc/html/latest/filesystems/idmappings.html

https://kernel.googlesource.com/pub/scm/utils/util-linux/util-linux.git/%2B/b2180371ceb80bb09e2e583419177ebb2864c978/sys-utils/mount.8.adoc

Btrfs feature/version and creation compatibility:

https://btrfs.readthedocs.io/en/latest/Feature-by-version.html

https://btrfs.readthedocs.io/en/latest/mkfs.btrfs.html

Pinned gocryptfs encrypted-attribute implementation:

https://raw.githubusercontent.com/rfjakob/gocryptfs/756cd453d7afe69fd2a00a7592fd2d9869a6f756/internal/fusefrontend/node_xattr.go

Existing external driver's metadata mapping and limits:

https://raw.githubusercontent.com/HuanchuanTech/xlinuxfs/v1.0.4/docs/filesystem-capabilities.md
