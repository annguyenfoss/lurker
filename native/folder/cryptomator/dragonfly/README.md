# Native DragonFly Cryptomator provider work

Product admission and mounted Cryptomator behavior remain unqualified.

The memory-only ABI gate derives its schema/generator/control pattern from the
committed FreeBSD implementation. It compiles every consumed offset, field width,
alignment, constant and callback signature against genuine DragonFly headers.
Generated Linux or FreeBSD layouts are never imported. The native C profile says
DragonFly; the Java control requires the actual JDK OS name `DragonFlyBSD`.

DragonFly has no `stat.st_birthtim`, `statfs.f_owner` or `MNT_BYFSID` interface.
Those fields and interfaces are absent from this schema. Normal mount/unmount
authority will remain in the native broker, with no Java pathname fallback,
forced unmount binding or synthetic loop exit. No native mount operation occurs
in this gate. The current control covers the ordinary jFUSE fields and all thirty
registered operation signatures, including the native sixteen-bit `mode_t`.

The separately installed FUSE3 package originally lacked its documented custom
I/O feature. The same upstream 3.18.3 source, without patches, builds with
`enable-custom-io=true`. Its public custom-I/O socket controls accept the native
INIT unique zero and emit the required 64-byte reply. Raw EOF returns `-EIO`;
mapping endpoint end to `ENODEV` returns zero even without a mount. Thus loop zero
cannot supply close authority. The external package is separate from the private
Lurker runtime and retains an original-package rollback archive.

The directory-sync candidate registers FSYNCDIR and holds a native read channel
to the directory returned by CryptoFS 2.8's public `getCiphertextPath` API. It
calls `FileChannel.force(true)` on that held directory, including after a logical
rename, and reports invalid handles or actual I/O failures. The encrypted format
and CryptoFS jar remain unchanged. Build-time native controls exercise real
CryptoFS mapping/rename, directory force, invalid/released handles and retention
of live handles. Mounted lifecycle and backing persistence remain separate gates.

API source: https://github.com/cryptomator/cryptofs/blob/2.8.0/src/main/java/org/cryptomator/cryptofs/CryptoFileSystem.java
Implementation: https://github.com/cryptomator/cryptofs/blob/2.8.0/src/main/java/org/cryptomator/cryptofs/CryptoFileSystemImpl.java

The private native mount profile uses libFUSE's documented `umask=077` to mask
group/other permission bits in the served attributes. It preserves stored vault
metadata and owner permission bits. This is required because the privileged
native mount broker must admit the login user's requests, while ordinary
CryptoFS directory attributes may otherwise allow unrelated users to traverse.
No test harness chmod of an existing vault or mounted root supplies this policy.
