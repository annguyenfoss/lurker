/* LGPL-3.0-or-later. Native DragonFly FFM platform and caller-only transport. */
package org.cryptomator.jfuse.dragonfly.amd64;

import java.lang.foreign.*;
import java.lang.invoke.MethodHandle;
import java.nio.file.*;

public final class DragonFlyNative {
    private DragonFlyNative() {}
    private static final Linker LINKER=Linker.nativeLinker();
    private static MethodHandle identity(String name) {
        return LINKER.downcallHandle(LINKER.defaultLookup().find(name).orElseThrow(),FunctionDescriptor.of(ValueLayout.JAVA_INT));
    }
    private static final MethodHandle UID=identity("getuid"),EUID=identity("geteuid"),GID=identity("getgid"),EGID=identity("getegid");
    private static int number(MethodHandle function) {
        try { return (int)function.invokeExact(); }
        catch(Throwable error) { throw new IllegalStateException("Native identity unavailable",error); }
    }
    public static int uid() { return number(UID); }
    public static int gid() { return number(GID); }
    public static void requireLoginUser() {
        if (!System.getProperty("os.name").equals("DragonFlyBSD") || !System.getProperty("os.arch").equals("amd64")
                || uid()!=1300 || uid()!=number(EUID) || gid()!=number(EGID))
            throw new UnsupportedOperationException("Native DragonFly caller1300 required");
    }
    public static Path trustedLibrary(String name) throws java.io.IOException {
        Path alias=Path.of(name),resolved=alias.toRealPath();
        for(Path path:new Path[]{alias,resolved}) for(Path p=path;p!=null;p=p.getParent()) {
            if ((int)Files.getAttribute(p,"unix:uid",LinkOption.NOFOLLOW_LINKS)!=0
                    || (!Files.isSymbolicLink(p) && ((int)Files.getAttribute(p,"unix:mode",LinkOption.NOFOLLOW_LINKS)&0022)!=0))
                throw new java.io.IOException("Untrusted native library ancestry");
        }
        if (!Files.isRegularFile(resolved)) throw new java.io.IOException("Native library absent");
        return resolved;
    }
    public static int fuseVersion() {
        requireLoginUser();
        return org.cryptomator.jfuse.dragonfly.amd64.extr.fuse3.fuse_h.fuse_version();
    }
    private static final class Bridge {
        static final MethodHandle CREATE,LOOP,DESTROY;
        static {
            requireLoginUser();
            try {
                System.load(trustedLibrary("/usr/local/libexec/lurker-dfly-pilot/cryptomator02/libdflyfuse.so").toString());
            } catch(java.io.IOException error) { throw new ExceptionInInitializerError(error); }
            var lookup=SymbolLookup.loaderLookup();
            CREATE=LINKER.downcallHandle(lookup.find("dfly_fuse_create").orElseThrow(),
                FunctionDescriptor.of(ValueLayout.ADDRESS,ValueLayout.ADDRESS,ValueLayout.ADDRESS,ValueLayout.JAVA_LONG,ValueLayout.ADDRESS));
            LOOP=LINKER.downcallHandle(lookup.find("dfly_fuse_loop").orElseThrow(),FunctionDescriptor.of(ValueLayout.JAVA_INT,ValueLayout.ADDRESS));
            DESTROY=LINKER.downcallHandle(lookup.find("dfly_fuse_destroy").orElseThrow(),FunctionDescriptor.of(ValueLayout.JAVA_INT,ValueLayout.ADDRESS));
        }
    }
    static MemorySegment create(MemorySegment args,MemorySegment ops,long size,MemorySegment data) {
        try { return (MemorySegment)Bridge.CREATE.invokeExact(args,ops,size,data); }
        catch(Throwable error) { throw new IllegalStateException("Native FUSE create uncertain; retain owners",error); }
    }
    static int loop(MemorySegment fuse) {
        try { return (int)Bridge.LOOP.invokeExact(fuse); }
        catch(Throwable error) { throw new IllegalStateException("Native FUSE loop uncertain; retain owners",error); }
    }
    static void dispose(MemorySegment fuse) throws java.io.IOException {
        int result;
        try { result=(int)Bridge.DESTROY.invokeExact(fuse); }
        catch(Throwable error) { throw new java.io.IOException("Native disposal uncertain; retain owners",error); }
        if(result!=0) throw new java.io.IOException("Native close proof unavailable; retain owners");
    }
}
