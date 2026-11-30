# UFS2 ordinary-unlink source diagnosis

Source-only review; no native reproduction, build, mount, repair or driver change
has run for this investigation. Original failed images, private factors and
credential files were not opened. The eight completed Fedora filesystem groups
and all failed-state custody remain unchanged.

Fedora's retained `0071bd8` namespace receipt passes seven ordinary actions,
including directory rename and cross-parent file move, then `unlink-child.bin`
returns EIO. The FUSE-UFS daemon was subsequently absent; its actual exit status
and backtrace were not captured. Debian reports the same sequence on a native
UFS2/LUKS2 mount. Ubuntu reports the same failure family; exact source/layout
comparison remains pending. These observations do not establish the panic site.

## Leading source path

The exact upstream pin is `ee5c4a447da98220a11edb69a225d51379afc4fb`:

- `fuse-ufs/src/fuse3.rs:249`: unlink dispatches into `Ufs::unlink`.
- `rufs/src/ufs/dir.rs:499`: directory removal precedes `inode_free`.
- `rufs/src/ufs/ialloc.rs:177`: final-link removal clears the inode, updates its
  allocation bitmap, then releases direct blocks at lines 224–230.
- `rufs/src/ufs/balloc.rs:125`: the block-release boundary assertion mixes a
  fragment-index address with byte block/fragment sizes. Allocation at lines
  174 onward returns fragment indices. For a full block, the fragment count
  already equals the fragments per block; the extra incorrectly computed
  offset can reject a valid ordinary release depending on allocation position.
- `dir.rs:541–547`: rename increments the inode link count before removing its
  original name. That removal therefore normally avoids final block release;
  passing rename does not prove the later last-link deletion path.

This is the leading hypothesis, not a confirmed crash diagnosis. Alternative
assertions in directory compaction (`dir.rs:446`), cylinder-group/inode bitmap
checks (`ialloc.rs:198–208`) and block bitmap checks remain possible. The
namespace payload is 32,794 bytes, so its deletion includes a whole-block
release at the observed 32,768-byte block geometry. No raw allocation addresses
were read or inferred from failed images.

The established FreeBSD `ffs_blkfree` reference uses a fragment offset within a
block plus the number of freed fragments. Its `fragnum` macro operates modulo
fragments per block. This corroborates the unit discrepancy; no kernel code is
being changed:

https://raw.githubusercontent.com/freebsd/freebsd-src/1bd6f83d4d49a87f27dbfe50f9717a182e9f1f47/sys/ufs/ffs/ffs_alloc.c

https://raw.githubusercontent.com/freebsd/freebsd-src/1bd6f83d4d49a87f27dbfe50f9717a182e9f1f47/sys/ufs/ffs/fs.h

## Existing inputs and cross-host comparison

The official source archive SHA-256 is
`b8b75a51a12f05090388f5aeff1f11b53f0482ab8299edfee7ccac40d4923243`.
The three existing Linux host patches are NOREPLACE `c9d71d6a…`, BARRIER
`292718ae…` and READDIR `e5749cfe…`. None changes `balloc.rs` or `ialloc.rs`.
Debian's published built-source manifest matches the reconstructed upstream
bytes for those two files:

- `balloc.rs`: `917fc29e0abb2c761e90877978c06e65b1f6c46671bee13f95a4f3a084e89c53`.
- `ialloc.rs`: `ff4d0790469fd1a5ebc18fe78019f08c4a6fa3678f4d1758297ddbd91a7d0161`.

Fedora's retained driver hash is
`237e0467fa4da053c721dd171b71243aee4c7e056a9b66054d6e4ed938c70f30`;
Debian's is `afcb489fdd1e441d418883c71d5abfe45d89d1f9548a1b2fe94479375641c30d`.
Different native binary hashes are not a source divergence by themselves.
Debian's formatter used UFS2, little-endian, block size 32768, fragment size 4096;
its 512 MiB LUKS2 image exposed 520093696 bytes after the 16 MiB crypto offset.

Arch's four safe UFS2 namespace receipts pass all eleven actions as UID/EUID 1300,
using `fuse.ufs`. Each protects one sentinel, whereas Fedora's failed gocryptfs
scope retained its older full downloaded-payload backing. This is an observed
layout difference, not proof of causation. Gentoo's four safe receipts also pass
all eleven actions: its native scope protects five entries and each
directory-engine scope protects one sentinel. Exact driver source/formatter
comparisons await owner provenance pointers. No fresh host queries were requested. Only explicitly selected namespace JSON members were
read from Arch's archive; credential and raw-image members were not opened.

Public upstream review checked main, the latest 30 commits and the first 100
all-state issue/PR records. Main remains the exact pin. PR85's older fragment
mapping correction is already present and changes inode mapping, not this
release assertion. PR120's merged damaged-media/read-path checks are also
already represented by the pin. Open PR118 is a broad allocator/softupdates
proposal, not a selected or validated remedy. No matching ready-made fix was
identified in this bounded search:

https://github.com/realchonk/fuse-ufs

https://github.com/realchonk/fuse-ufs/pull/85

https://github.com/realchonk/fuse-ufs/pull/120

https://github.com/realchonk/fuse-ufs/pull/118

The existing macOS-only raw-pointer-block patch addresses encoded indirect
pointer initialization. It is separate from the three Linux patches and is not
assumed to explain this small-file deletion. Nothing was applied.

## Proposed bounded next step — review required

Private source/evidence root:
`target/goal-validation/native-fresh-20261127/hosts/fedora/build/ufs2-namespace-diagnosis/`.
`fresh-normal-operation-plan-v1.json`, SHA-256
`430a43b7333b12bbb378f498b9821bfd7fbee393d2df9f659e8b6a2b5bfc9230`,
contains the exact proposed commands, identities, resource limits and retention
rules. It proposes two new raw 512 MiB UFS2 images with the same 32768/4096 geometry:
near-empty, then 32 MiB deterministic public data in 128 direct-block-sized files.
Use the unchanged driver foreground with backtrace logging, actual PID/birth
and native wait result, and the unchanged namespace probe as login UID 1300.
Record exact source-file and native mount identities; require 4 GiB initial free
space and a continuous 2 GiB floor. No existing failed image, crypto or credentials
are involved. First failure/unknown stops admissions and retains everything;
normal exact unmount is conditional on reviewed known-terminal/healthy state.
No force, signal, repair, original-driver restart or speculative assertion
removal is included. Actual failure evidence must precede a userspace fix.

`safe-operation-comparison-v2.json`, SHA-256
`f95f05cedfbc0f8accb02e2e1c7a971d50b51d350f9729b53bbe1b8bd4c3b49c`,
adds the four Gentoo receipts to the preserved original comparison; both
record only selected safe receipt metadata and hashes. Source preparation
retained the original archive; a strict symlink check initially rejected its two
README links, a second attempt found the empty destination already present,
and extraction then selected 59 regular/directory members while skipping those
links. No tests were run; source reads, manifest comparisons and public-source
research are the only completed operations in this investigation.
