# Linux UFS2 userspace prerequisite correction

This patch applies to the external BSD-2-Clause fuse-ufs/rufs userspace driver.
It changes no kernel, embedded kernel, ABI, filesystem format or encryption
profile. Filesystem drivers remain external host prerequisites and are not
bundled in the Lurker package. `LICENSE.fuse-ufs` preserves the upstream BSD
notice for the separately retained driver artifact.

Upstream: https://github.com/realchonk/fuse-ufs

Base upstream pin: `ee5c4a447da98220a11edb69a225d51379afc4fb`.
The Ubuntu retained prerequisite source is
`51f0f3cc5c1c68b2b1e93d23cfdd6e0d720c841f`, with the already reviewed
NOREPLACE, file/directory barriers and readdir continuation patches. The
retained-prerequisites.patch is the exact seven-file source diff from the public
upstream pin to that local prerequisite pin; it makes the build reproducible
without fetching an unpublished commit. The correction applies to either source because `rufs/src/ufs/balloc.rs` is identical
(SHA256 `917fc29e0abb2c761e90877978c06e65b1f6c46671bee13f95a4f3a084e89c53`).

`blk_alloc_full` and inode block pointers count fragments. `blk_free`'s old
boundary assertion takes `bno % bsize / fsize`, mixing that fragment number with
a block size in bytes. With 32768-byte blocks and 4096-byte fragments, an aligned
full block at fragment4176 is valid: offset0 plus8 fragments fits. The old
expression instead computes1+8 and panics during unlink. At smaller fragment
numbers the same unlink can pass, explaining why a minimal empty layout is not
an adequate reproduction. The correction converts bytes to fragments before
modulo. It retains the bound and does not alter bitmap/counter writes.

Reproducible source build, using existing Rust and FUSE3 development prerequisites:

```sh
git checkout ee5c4a447da98220a11edb69a225d51379afc4fb
patch --batch --fuzz=0 -p1 < /path/to/lurker/native/linux-ufs2/retained-prerequisites.patch
patch --batch --fuzz=0 -p1 < /path/to/lurker/native/linux-ufs2/fragment-boundary.patch
cargo check -p rufs -p fuse-ufs --no-default-features -F Linux --locked --offline
cargo test -p rufs --lib --locked --offline
cargo build --release -p fuse-ufs --no-default-features -F Linux --locked --offline
```

The host-specific controller `scripts/host-finish-20261128/ubuntu/ufs2-repair.py`
records exact source/archive/patch/binary hashes, builds remotely with one worker,
and checks its source inventory. It first tests an administrator-installed
candidate executable on disposable storage. Only after that gate passes may it
replace the external `/usr/local/bin/fuse-ufs`, with an identified old-driver
backup and no active mounts/processes. Never elevate a user-writable build path.
The installed Lurker CLI/helper remain the exact qualified Ubuntu native package.

The scope of the correction is the shared userspace allocator bound. Integration
on other hosts requires their own prerequisite build/pins and native validation;
Ubuntu receipts do not qualify other distributions. See the Ubuntu finish report
for diagnostic attempts, actual daemon exits, installed namespace/payload results
and retained failed originals. This patch is a Lurker-maintained userspace
prerequisite correction, not an upstream release or a kernel repair.
